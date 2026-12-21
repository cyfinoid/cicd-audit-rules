# allow-unsafe-pr-checkout

**Rule id:** `cicd-audit-rules.pwn-request.allow-unsafe-pr-checkout` · **Severity:** error

allow-unsafe-pr-checkout: true explicitly disables actions/checkout's fork-checkout protections, re-opening the classic pwn request vector (fork code runs with repository secrets and a write token). If fork code must be checked out, run it in an unprivileged pull_request workflow or a locked-down runner environment with no secrets.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/allow-unsafe-pr-checkout.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/allow-unsafe-pr-checkout.test.yaml)

