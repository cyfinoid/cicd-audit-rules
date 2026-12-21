# GitHub Actions rules (49)

Severity: **ERROR** findings fail the audit by default; WARNING/INFO are review signals.

| Check | Severity | What it detects |
| --- | --- | --- |
| [`allow-unsafe-pr-checkout`](allow-unsafe-pr-checkout.md) | error | allow-unsafe-pr-checkout: true explicitly disables actions/checkout's fork-checkout protections, re-opening the classic pwn request vector (fork code runs with repository secrets and a write token). |
| [`anthropic-key`](anthropic-key.md) | error | String that looks like an Anthropic API key (sk-ant-...) is committed in this workflow. |
| [`artifact-download-from-event-run`](artifact-download-from-event-run.md) | error | This workflow downloads artifacts from the run that triggered it via run-id/name taken from the workflow_run event. |
| [`aws-access-key`](aws-access-key.md) | error | String that looks like an AWS access key ID (AKIA/ASIA/...) is committed in this workflow. |
| [`checkout-untrusted-ref`](checkout-untrusted-ref.md) | error | A step checks out a ref derived from untrusted event data (PR head ref/sha, workflow_run head, refs/pull/*). |
| [`credentials-in-url`](credentials-in-url.md) | error | Credentials are embedded in a URL (scheme://user:password@host). |
| [`custom-checkout-command`](custom-checkout-command.md) | error | A run step fetches code (git clone/fetch, gh pr checkout, gh repo clone) using untrusted event context. |
| [`discord-webhook`](discord-webhook.md) | error | A Discord webhook URL is committed in this workflow; anyone with it can post to the channel. |
| [`env-indirect-untrusted`](env-indirect-untrusted.md) | error | Untrusted event data is passed through a step environment variable and the same step's script either interpolates it back via ${{ env.* }} (re-opening the injection channel the env var was supposed... |
| [`genv-write-untrusted`](genv-write-untrusted.md) | error | Untrusted event data is written to $GITHUB_ENV or $GITHUB_OUTPUT. |
| [`github-fine-grained-pat`](github-fine-grained-pat.md) | error | String that looks like a GitHub fine-grained personal access token (github_pat_...) is committed in this workflow. |
| [`github-pat`](github-pat.md) | error | String that looks like a GitHub personal access token (ghp_/gho_/ghu_/ghs_/ghr_) is committed in this workflow. |
| [`gitlab-pat`](gitlab-pat.md) | error | String that looks like a GitLab personal access token (glpat-...) is committed in this workflow. |
| [`gitlab-pipeline-trigger-token`](gitlab-pipeline-trigger-token.md) | error | String that looks like a GitLab pipeline trigger token (glptt-...) is committed in this workflow. |
| [`gitlab-runner-token`](gitlab-runner-token.md) | error | String that looks like a GitLab runner authentication token (glrt-...) is committed in this workflow. |
| [`google-api-key`](google-api-key.md) | error | String that looks like a Google API key (AIza...) is committed in this workflow. |
| [`jwt`](jwt.md) | error | A JSON Web Token is committed in this workflow. |
| [`npm-token`](npm-token.md) | error | String that looks like an npm publish token (npm_...) is committed in this workflow - it can publish malicious versions under your package name. |
| [`obfuscated-execution`](obfuscated-execution.md) | error | A run step decodes base64 content and pipes it into a shell or evals it. |
| [`openai-key`](openai-key.md) | error | String that looks like an OpenAI API key is committed in this workflow. |
| [`private-key-block`](private-key-block.md) | error | A private key block (-----BEGIN ... |
| [`pypi-token`](pypi-token.md) | error | String that looks like a PyPI upload token (pypi-...) is committed in this workflow. |
| [`secrets-in-matrix`](secrets-in-matrix.md) | error | A secret is interpolated into a job's matrix values. |
| [`secrets-tojson`](secrets-tojson.md) | error | toJSON(secrets) serializes every secret available to the workflow into one string. |
| [`sendgrid-key`](sendgrid-key.md) | error | String that looks like a SendGrid API key (SG.xxx.yyy) is committed in this workflow. |
| [`slack-token`](slack-token.md) | error | String that looks like a Slack token (xoxb-/xoxp-/xoxa-...) is committed in this workflow. |
| [`slack-webhook`](slack-webhook.md) | error | A Slack incoming-webhook URL is committed in this workflow; anyone with it can post as your integration. |
| [`stripe-live-key`](stripe-live-key.md) | error | String that looks like a Stripe live secret key (sk_live_/rk_live_...) is committed in this workflow. |
| [`untrusted-context-in-run`](untrusted-context-in-run.md) | error | Untrusted event data is interpolated directly into a run script with ${{ }}. |
| [`write-all`](write-all.md) | error | permissions: write-all grants every token in this workflow full write access to the repository, packages and more. |
| [`artifact-download-in-workflow-run`](artifact-download-in-workflow-run.md) | warning | A workflow_run workflow downloads artifacts. |
| [`artifact-secret-material`](artifact-secret-material.md) | warning | This upload-artifact step collects files that typically contain secrets (dotfiles like .env, credentials such as .npmrc/.netrc, key material like *.pem/*.key, or .ssh/.aws/.kube state). |
| [`composite-inputs-in-run`](composite-inputs-in-run.md) | warning | A composite action interpolates its own inputs into a run script. |
| [`docker-mutable-image`](docker-mutable-image.md) | warning | This job container or service image is referenced by a mutable tag (or no tag, which implies latest): whoever controls the registry can change the code this workflow executes without any repo change. |
| [`event-head-context-in-env`](event-head-context-in-env.md) | warning | Pull request head or workflow_run head context is passed to a step through an environment variable. |
| [`hardcoded-credentials`](hardcoded-credentials.md) | warning | A credential-shaped input (password, token, API key, ...) is set to a literal value instead of a secrets expression. |
| [`merge-ref-checkout`](merge-ref-checkout.md) | warning | refs/pull/N/merge is a mutable ref: code can change between approval and execution, so an attacker can push a malicious commit after a maintainer has reviewed or commented. |
| [`missing-permissions`](missing-permissions.md) | warning | No top-level permissions: block - the GITHUB_TOKEN defaults to the repository's default (often read/write on older repos). |
| [`outdated-checkout-version`](outdated-checkout-version.md) | warning | This actions/checkout version predates the July 2026 fork-checkout protections (backported in v2.8.0, v3.7.0, v4.4.0, v5.1.0, v6.1.0, v7.0.0). |
| [`persist-credentials-unset`](persist-credentials-unset.md) | warning | actions/checkout persists the GITHUB_TOKEN in .git/config by default, leaving a write token on disk for every later step. |
| [`secrets-in-run`](secrets-in-run.md) | warning | A secret is interpolated directly into a run script with ${{ secrets.* }}. |
| [`security-gate-continue-on-error`](security-gate-continue-on-error.md) | warning | continue-on-error: true on a security/audit step means vulnerabilities, exposed secrets or license violations found by the scan will not fail the build - the gate exists but silently passes. |
| [`self-hosted-runner`](self-hosted-runner.md) | warning | This workflow targets self-hosted runners. |
| [`sha-pinned-checkout-unverified`](sha-pinned-checkout-unverified.md) | warning | This workflow is triggered by an untrusted-capable event and checks out code with a SHA-pinned actions/checkout. |
| [`spoofable-actor-gate`](spoofable-actor-gate.md) | warning | Authorization logic based on github.actor, github.triggering_actor, author_association or substring checks over comment/issue bodies is spoofable or untrustworthy: author_association does not refle... |
| [`unpinned-package-installs`](unpinned-package-installs.md) | warning | A run step installs packages by name (npm install / yarn add / pip install <pkg>) in a workflow that untrusted-capable events can reach. |
| [`untrusted-context-in-action-input`](untrusted-context-in-action-input.md) | warning | Untrusted event data is passed to an action through its inputs. |
| [`untrusted-inputs-in-run`](untrusted-inputs-in-run.md) | warning | A workflow interpolates its workflow_dispatch / workflow_call inputs directly into a run script. |
| [`artifact-long-retention`](artifact-long-retention.md) | info | Artifacts are kept for more than 90 days. |

_Generated from the rule files - do not edit by hand._
