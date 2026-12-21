# outdated-checkout-version

**Rule id:** `cicd-audit-rules.pwn-request.outdated-checkout-version` · **Severity:** warning

This actions/checkout version predates the July 2026 fork-checkout protections (backported in v2.8.0, v3.7.0, v4.4.0, v5.1.0, v6.1.0, v7.0.0). Old releases fetch fork code without the platform's safety checks when a workflow is triggered by pull_request_target or workflow_run. Update to a patched release (or the latest mutable major).

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/outdated-checkout-version.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/outdated-checkout-version.test.yaml)

