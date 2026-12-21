# artifact-download-from-event-run

**Rule id:** `cicd-audit-rules.poisoning.artifact-download-from-event-run` · **Severity:** error

This workflow downloads artifacts from the run that triggered it via run-id/name taken from the workflow_run event. In the classic artifact poisoning chain an unprivileged pull_request workflow uploads attacker-built artifacts, then this privileged workflow_run workflow fetches and typically executes them with repository secrets in scope. Treat downloaded artifacts as untrusted data: never execute or deploy them, and prefer rebuilding from reviewed sources.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/artifact-download-from-event-run.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/artifact-download-from-event-run.test.yaml)

