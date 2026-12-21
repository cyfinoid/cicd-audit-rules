# artifact-download-in-workflow-run

**Rule id:** `cicd-audit-rules.poisoning.artifact-download-in-workflow-run` · **Severity:** warning

A workflow_run workflow downloads artifacts. Artifacts produced by the triggering run may come from an unprivileged pull_request run of fork code, and unlike the Actions cache there is no platform protection marking them tainted. If any step executes, deploys or publishes downloaded artifact content, this is an artifact poisoning chain - rebuild from reviewed sources instead.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/artifact-download-in-workflow-run.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/artifact-download-in-workflow-run.test.yaml)

