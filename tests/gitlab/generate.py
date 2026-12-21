#!/usr/bin/env python3
"""Generate per-check test fixtures for the GitLab CI family.

One test file per rule: tests/gitlab/<check>.test.yaml, with one bad job
(annotation directly above the anchored line) and one fully-hardened good
job (zero findings). Regenerate after editing rules if fixtures drift.
"""
import os
import re

# check -> (job_prefix, bad_specs, good_specs, anchor_regex)
# spec = (script_lines, extra_block_str_or_None, variables_dict_or_None)
SPECS = {
 'untrusted-variable-in-script': ('untrusted-variable',
   [(['echo "building $CI_COMMIT_BRANCH from $CI_MERGE_REQUEST_TITLE"'], None, None)],
   [(['echo "building commit $CI_COMMIT_SHA"'], None, None)],
   r'\$(CI_MERGE_REQUEST_|CI_COMMIT_(MESSAGE|TITLE|BRANCH|REF_NAME|AUTHOR))'),
 'untrusted-variable-eval': ('untrusted-cmd',
   [(['eval "deploy-tool --message \'$CI_COMMIT_MESSAGE\'"'], None, None)],
   [(['deploy-tool --message "$COMMIT_MSG"'], None, None)],
   r'eval\b'),
 'input-interpolation-in-script': ('input-interpolation',
   [(['deploy-cli --target $[[ inputs.target_env ]]'], None, None)],
   [(['deploy-cli --target "$TARGET_ENV"'], None, None)],
   r'\$\[\['),
 'allow-failure-on-critical': ('allow-failure-security-scan',
   [(['../scan.sh'], 'allow_failure: true', None)],
   [(['../scan.sh'], None, None)],
   r'allow_failure:'),
 'error-suppressed-in-critical': ('error-suppression-security-scan',
   [(['../upload-artifacts.sh || true'], None, None)],
   [(['../upload-artifacts.sh'], None, None)],
   r'\|\| true'),
 'forwarded-pipeline-variables': ('forwarded-variables',
   [([], 'trigger:\n  project: acme/child\n  forward:\n    pipeline_variables: true', None)],
   [([], 'trigger:\n  project: acme/child', None)],
   r'pipeline_variables:'),
 'full-git-history': ('git-depth',
   [(['make'], {'GIT_DEPTH': 0}, None)],
   [(['make'], {'GIT_DEPTH': 50}, None)],
   r'GIT_DEPTH:'),
 'variable-include-ref': ('variable-include',
   [([], 'include:\n  - project: acme/templates\n    ref: $TEMPLATE_REF', None)],
   [([], 'include:\n  - project: acme/templates\n    ref: a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2', None)],
   r'include:'),
 'unpinned-project-include': ('unpinned-include',
   [([], 'include:\n  - project: acme/templates\n    file: build.yml', None)],
   [([], 'include:\n  - project: acme/templates\n    file: build.yml\n    ref: a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2', None)],
   r'include:'),
 'short-sha-include': ('short-sha-include',
   [([], 'include:\n  - project: acme/templates\n    file: build.yml\n    ref: a1b2c3d', None)],
   [([], 'include:\n  - project: acme/templates\n    file: build.yml\n    ref: a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2', None)],
   r'include:'),
 'remote-include': ('remote-include',
   [([], "include:\n  - remote: 'https://ci.example.com/templates/build.yml'", None)],
   [([], 'include:\n  - project: acme/templates\n    file: build.yml\n    ref: a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2', None)],
   r'include:'),
 'insecure-remote-include': ('insecure-remote-include',
   [([], "include:\n  - remote: 'http://ci.example.com/templates/build.yml'", None)],
   [([], "include:\n  - remote: 'https://ci.example.com/templates/build.yml'", None)],
   r'include:'),
 'unpinned-component': ('unpinned-component',
   [([], 'include:\n  - component: gitlab.com/acme/ci-components/build@~latest', None)],
   [([], 'include:\n  - component: gitlab.com/acme/ci-components/build@1.2.3', None)],
   r'include:'),
 'hardcoded-cloud-credentials': ('hardcoded-cloud-creds',
   [(['echo deploy'], {'AWS_SECRET_ACCESS_KEY': 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'}, None)],
   [(['echo deploy'], {'AWS_ACCESS_KEY_ID': '$AWS_ACCESS_KEY_ID'}, None)],
   r'variables:'),
 'long-lived-cloud-credentials': ('long-lived-creds',
   [(['aws s3 cp dist/ s3://bucket/'], {'AWS_ACCESS_KEY_ID': '$AWS_ACCESS_KEY_ID'}, None)],
   [(['aws s3 cp dist/ s3://bucket/'], None, None)],
   r'AWS_ACCESS_KEY_ID:'),
 'secret-printed-to-log': ('secret-printed',
   [(['echo "job token is $CI_JOB_TOKEN"'], None, None)],
   [(['echo "registry login via stdin"'], None, None)],
   r'\$(CI_JOB_TOKEN|TOKEN|PASSWORD|SECRET)'),
 'personal-access-token-in-ci': ('pat-in-ci',
   [(['curl --header "PRIVATE-TOKEN: $GITLAB_PAT" https://gitlab.example.com/api/v4/projects'], None, None)],
   [(['curl --header "JOB-TOKEN: $CI_JOB_TOKEN" https://gitlab.example.com/api/v4/projects'], None, None)],
   r'PRIVATE-TOKEN:'),
 'registry-password-on-command-line': ('registry-password-cli',
   [(['docker login -u ci -p "$CI_REGISTRY_PASSWORD" registry.example.com'], None, None)],
   [(['echo "$CI_REGISTRY_PASSWORD" | docker login -u ci --password-stdin registry.example.com'], None, None)],
   r'docker login'),
 'debug-trace-enabled': ('debug-trace',
   [(['make'], {'CI_DEBUG_TRACE': True}, None)],
   [(['make'], {'CI_DEBUG_TRACE': 'false'}, None)],
   r'CI_DEBUG_TRACE:'),
 'secret-in-matrix': ('secret-matrix',
   [(['./deploy.sh'], None, 'parallel:\n  matrix:\n    - DEPLOY_TOKEN: staging-token-000')],
   [(['./deploy.sh'], None, 'parallel:\n  matrix:\n    - TARGET: staging')],
   r'DEPLOY_TOKEN:'),
 'docker-socket-exposed': ('docker-socket',
   [(['docker build -t app .'], {'DOCKER_HOST': 'unix:///var/run/docker.sock'}, None)],
   [(['docker build -t app .'], {'DOCKER_HOST': 'tcp://dind:2376'}, None)],
   r'DOCKER_HOST:'),
 'docker-in-docker-service': ('dind-service',
   [(['docker build -t app .'], None, 'services:\n  - docker:dind')],
   [(['kaniko --dockerfile Dockerfile'], None, None)],
   r'services:'),
 'image-pull-policy-if-not-present': ('pull-policy',
   [(['node --version'], None, 'image:\n  name: node:20\n  pull_policy: if_not_present')],
   [(['node --version'], None, 'image:\n  name: node:20')],
   r'pull_policy:'),
 'insecure-image': ('insecure-image',
   [(['node --version'], None, 'image: node')],
   [(['node --version'], None, 'image: node:20')],
   r'image:'),
 'image-without-digest-deploy': ('image-digest-deploy',
   [(['./deploy.sh'], None, 'image: registry.example.com/deployer:2.0')],
   [(['./deploy.sh'], None, 'image: registry.example.com/deployer@sha256:13b7e62e8df80264dbb7479957051f5960b2538cb1af173efc6b9c1e2')],
   r'image:'),
 'curl-pipe-shell': ('download-pipe',
   [(['curl -sSL https://example.com/install.sh | bash'], None, None)],
   [(['curl -sSL https://example.com/install.sh -o install.sh'], None, None)],
   r'curl'),
 'obfuscated-execution': ('obfuscated-exec',
   [(['echo "$PAYLOAD" | base64 -d | sh'], None, None)],
   [(['base64 -d payload.b64 > payload.bin'], None, None)],
   r'base64'),
 'unpinned-package-installs': ('unpinned-installs',
   [(['npm install lodash', 'pip install requests'], None, None)],
   [(['npm ci', 'pip install -r requirements.txt'], None, None)],
   r'npm install|pip install'),
 'extra-index-url': ('pip-extra-index',
   [(['pip install --extra-index-url https://pypi.mirror.example.com/simple -r requirements.txt'], None, None)],
   [(['pip install --index-url https://pypi.mirror.example.com/simple -r requirements.txt'], None, None)],
   r'extra-index-url'),
 'unpinned-repository-clone': ('unpinned-clone',
   [(['git clone -b $SHARED_LIB_BRANCH https://gitlab.example.com/acme/shared-lib.git'], None, None)],
   [(['git clone https://gitlab.example.com/acme/shared-lib.git && git -C shared-lib checkout a1b2c3d4'], None, None)],
   r'git clone'),
 'broad-artifact-paths': ('broad-artifacts',
   [(['make'], None, 'artifacts:\n  paths:\n    - .')],
   [(['make'], None, 'artifacts:\n  paths:\n    - dist/')],
   r'artifacts:'),
 'sensitive-files-in-artifacts': ('sensitive-artifacts',
   [(['make'], None, 'artifacts:\n  paths:\n    - .env\n    - dist/')],
   [(['make'], None, 'artifacts:\n  paths:\n    - dist/')],
   r'artifacts:'),
 'long-artifact-expiry': ('artifact-expiry',
   [(['make'], None, 'artifacts:\n  expire_in: 1 year\n  paths:\n    - dist/')],
   [(['make'], None, 'artifacts:\n  expire_in: 7 days\n  paths:\n    - dist/')],
   r'expire_in'),
 'unprotected-cache': ('unprotected-cache',
   [(['make'], None, 'cache:\n  unprotect: true')],
   [(['make'], None, 'cache:\n  key: build-cache')],
   r'unprotect:'),
 'deploy-from-any-ref': ('deploy-any-ref',
   [(['./deploy.sh prod'], None, None)],
   [(['./deploy.sh prod'], None, 'rules:\n- if: \'$CI_COMMIT_BRANCH == "main"\'')],
   r'-bad-1:'),
 'deploy-without-runner-tags': ('deploy-runner-tags',
   [(['./deploy.sh prod'], None, None)],
   [(['./deploy.sh prod'], None, 'tags:\n  - deploy-runner\nrules:\n- if: \'$CI_COMMIT_BRANCH == "main"\'')],
   r'-bad-1:'),
 'deploy-without-resource-group': ('deploy-resource-group',
   [(['./deploy.sh prod'], None, None)],
   [(['./deploy.sh prod'], None, 'resource_group: production\ntags:\n- deploy-runner\nrules:\n- if: \'$CI_COMMIT_TAG\'')],
   r'-bad-1:'),
 'deploy-downloads-all-artifacts': ('deploy-download-all-artifacts',
   [(['./deploy.sh prod'], None, None)],
   [(['./deploy.sh prod'], None, 'needs:\n- job: build\n  artifacts: true\nresource_group: production\ntags:\n- deploy-runner\nrules:\n- if: \'$CI_COMMIT_TAG\'')],
   r'-bad-1:'),
}


def normalize_spec(spec):
    script = next(x for x in spec if isinstance(x, list))
    strs = [x for x in spec if isinstance(x, str)]
    dicts = [x for x in spec if isinstance(x, dict)]
    return (script, strs[0] if strs else None, dicts[0] if dicts else None)


def build_job(prefix, kind, n, spec):
    # tolerate element order: script list, optional extra block str, optional variables dict
    script_lines = next(x for x in spec if isinstance(x, list))
    strs = [x for x in spec if isinstance(x, str)]
    dicts = [x for x in spec if isinstance(x, dict)]
    extra = strs[0] if strs else None
    variables = dicts[0] if dicts else None
    jobkey = f'{prefix}-{kind}-{n}:'
    out = [jobkey, '  stage: build']
    if variables:
        out.append('  variables:')
        for k, v in variables.items():
            out.append(f'    {k}: {v}')
    if extra:
        # render line-by-line (internal indent preserved) so anchors can
        # target individual block lines
        for eln in extra.split('\n'):
            out.append('  ' + eln)
    out.append('  script:')
    for ln in script_lines:
        out.append('    - ' + ln)
    return out


def main():
    count = 0
    for check, (prefix, bads, goods, anchor) in SPECS.items():
        rid = 'cicd-audit-rules.gitlab-ci.' + check
        out = [f'# Unit tests for rules/gitlab/{check}.yaml.', '']
        n = 1
        for kind, specs in (('bad', bads), ('good', goods)):
            for spec in specs:
                joblines = build_job(prefix, kind, n, spec)
                if kind == 'bad':
                    # annotate every anchored line (bottom-up so indices hold)
                    matches = [i for i, ln in enumerate(joblines) if re.search(anchor, ln)]
                    for i in reversed(matches):
                        joblines.insert(i, f'  # ruleid: {rid}')
                out.extend(joblines)
                out.append('')
                n += 1
        target = os.path.join(os.path.dirname(__file__), check + '.test.yaml')
        with open(target, 'w') as f:
            f.write('\n'.join(out) + '\n')
        count += 1
    print(f'generated {count} test files')


if __name__ == '__main__':
    main()
