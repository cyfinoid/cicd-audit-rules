# Jenkins rules (4)

Severity: **ERROR** findings fail the audit by default; WARNING/INFO are review signals.

| Check | Severity | What it detects |
| --- | --- | --- |
| [`curl-pipe-shell`](curl-pipe-shell.md) | error | A step downloads content and pipes it straight into a shell (curl/wget ... |
| [`hardcoded-credential-patterns`](hardcoded-credential-patterns.md) | error | A string that looks like a live credential (GitHub/AWS/GitLab/Slack/Stripe/API tokens, JWTs, private key blocks, credentials embedded in URLs) appears in the Jenkinsfile. |
| [`obfuscated-execution`](obfuscated-execution.md) | error | A step decodes base64 content and pipes it into a shell or evaluates it (echo ... |
| [`parameter-injection`](parameter-injection.md) | error | A sh/bat step interpolates a Jenkins parameter or change/branch variable (params.*, env.BRANCH_NAME, env.CHANGE_*) into the command string. |

_Generated from the rule files - do not edit by hand._
