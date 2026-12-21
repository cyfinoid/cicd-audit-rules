# GitLab CI rules (38)

Severity: **ERROR** findings fail the audit by default; WARNING/INFO are review signals.

| Check | Severity | What it detects |
| --- | --- | --- |
| [`curl-pipe-shell`](curl-pipe-shell.md) | error | A script downloads content and pipes it straight into a shell (curl/wget ... |
| [`debug-trace-enabled`](debug-trace-enabled.md) | error | CI_DEBUG_TRACE (or CI_DEBUG_SERVICES) is enabled in the configuration. |
| [`deploy-from-any-ref`](deploy-from-any-ref.md) | error | A deploy/release job is not limited to the default branch, tags or protected refs (no rules/only/except restricting it). |
| [`docker-socket-exposed`](docker-socket-exposed.md) | error | The job reaches the runner host's Docker daemon (DOCKER_HOST pointing at unix:///var/run/docker.sock or direct socket use). |
| [`hardcoded-cloud-credentials`](hardcoded-cloud-credentials.md) | error | A literal cloud credential (AWS secret access key, Azure client secret...) is written into the pipeline's variables. |
| [`insecure-remote-include`](insecure-remote-include.md) | error | The pipeline includes configuration fetched over plain HTTP. |
| [`obfuscated-execution`](obfuscated-execution.md) | error | A script decodes encoded content (base64 -d, xxd -r) and pipes it into a shell, or evaluates decoded output. |
| [`secret-in-matrix`](secret-in-matrix.md) | error | A parallel:matrix entry carries a credential-shaped value (a literal token or a variable named TOKEN/PASSWORD/SECRET). |
| [`sensitive-files-in-artifacts`](sensitive-files-in-artifacts.md) | error | A job lists credential files in artifacts:paths: .env files, private keys/certificates, kubeconfigs, Docker or npm credentials, or .ssh state. |
| [`unpinned-component`](unpinned-component.md) | error | A CI/CD component is included at a moving ref (~latest, main, master, dev): the component author's next push changes what runs in your pipeline. |
| [`untrusted-variable-eval`](untrusted-variable-eval.md) | error | A script evaluates attacker-controllable predefined variables (commit message, branch name, merge request title) with eval, sh -c, python -c or node -e. |
| [`variable-include-ref`](variable-include-ref.md) | error | An include takes its ref from a variable or pipeline input. |
| [`allow-failure-on-critical`](allow-failure-on-critical.md) | warning | A deploy/release/security job sets allow_failure: true, so the pipeline passes green even when the deployment or scan fails. |
| [`broad-artifact-paths`](broad-artifact-paths.md) | warning | A job uploads the whole workspace (., ./, $CI_PROJECT_DIR) or all untracked files as artifacts. |
| [`deploy-downloads-all-artifacts`](deploy-downloads-all-artifacts.md) | warning | A deploy/release job sets neither needs nor dependencies, so it downloads the artifacts of every earlier job - including artifacts produced by merge-request pipelines. |
| [`deploy-without-resource-group`](deploy-without-resource-group.md) | warning | A deploy/release job sets no resource_group, so concurrent pipelines can deploy to the same environment simultaneously and interleave partially applied changes. |
| [`deploy-without-runner-tags`](deploy-without-runner-tags.md) | warning | A deploy/release job sets no runner tags, so it runs on any runner that accepts untagged jobs - including shared or untrusted runners outside your control. |
| [`docker-in-docker-service`](docker-in-docker-service.md) | warning | The job runs the docker:dind service. |
| [`error-suppressed-in-critical`](error-suppressed-in-critical.md) | warning | A deploy/release/security job suppresses command failures (|| true, || exit 0, || :, set +e). |
| [`extra-index-url`](extra-index-url.md) | warning | pip is configured with an extra index (--extra-index-url or PIP_EXTRA_INDEX_URL). |
| [`forwarded-pipeline-variables`](forwarded-pipeline-variables.md) | warning | A trigger job sets forward:pipeline_variables: true, forwarding every variable of the upstream pipeline into the child pipeline. |
| [`image-pull-policy-if-not-present`](image-pull-policy-if-not-present.md) | warning | An image (or service) sets pull_policy: if_not_present (or never). |
| [`image-without-digest-deploy`](image-without-digest-deploy.md) | warning | A deploy/release/publish job runs its image pinned by tag but not by digest: the tag can be re-pushed with different content between review and deployment. |
| [`input-interpolation-in-script`](input-interpolation-in-script.md) | warning | A job interpolates a pipeline input into its script with $[[ inputs.name ]]. |
| [`insecure-image`](insecure-image.md) | warning | The job image is referenced without a tag (implies latest) or with :latest: whoever controls the registry can change the code this job executes without any repo change. |
| [`long-lived-cloud-credentials`](long-lived-cloud-credentials.md) | warning | The job authenticates to a cloud with static credentials (AWS access keys, Azure client secrets, Google service-account files). |
| [`personal-access-token-in-ci`](personal-access-token-in-ci.md) | warning | The job authenticates with a personal access token (PRIVATE-TOKEN header, glpat- token or a PAT-named variable). |
| [`registry-password-on-command-line`](registry-password-on-command-line.md) | warning | A script logs into a container registry with the password on the command line (docker/podman/buildah/skopeo login -p). |
| [`remote-include`](remote-include.md) | warning | The pipeline includes configuration from a remote URL. |
| [`secret-printed-to-log`](secret-printed-to-log.md) | warning | A script echoes a credential-valued variable (CI_JOB_TOKEN, registry password, anything named TOKEN/PASSWORD/SECRET/KEY) or dumps the whole environment. |
| [`short-sha-include`](short-sha-include.md) | warning | An include:project ref is an abbreviated commit SHA. |
| [`unpinned-package-installs`](unpinned-package-installs.md) | warning | A script installs packages by name without an exact version (npm install <pkg>, pip install <pkg>). |
| [`unpinned-project-include`](unpinned-project-include.md) | warning | At least one include:project entry has no ref, so it follows the other project's default branch: their next push changes your pipeline. |
| [`unpinned-repository-clone`](unpinned-repository-clone.md) | warning | A script clones another repository or checks out a ref from a variable, so the cloned code is whatever that ref serves at run time. |
| [`unprotected-cache`](unprotected-cache.md) | warning | A job sets cache:unprotect: true, so caches written by unprotected branches (including merge requests from forks) can be restored by protected-branch jobs - and vice versa: merge-request code gets ... |
| [`untrusted-variable-in-script`](untrusted-variable-in-script.md) | warning | A script uses a predefined GitLab variable that an outsider controls (commit message/title/branch, merge request title/description/labels). |
| [`full-git-history`](full-git-history.md) | info | The pipeline fetches the full repository history (GIT_DEPTH: 0). |
| [`long-artifact-expiry`](long-artifact-expiry.md) | info | Artifacts are kept for more than 90 days (or forever). |

_Generated from the rule files - do not edit by hand._
