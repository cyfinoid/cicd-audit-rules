# custom-checkout-command

**Rule id:** `cicd-audit-rules.pwn-request.custom-checkout-command` · **Severity:** error

A run step fetches code (git clone/fetch, gh pr checkout, gh repo clone) using untrusted event context. actions/checkout's fork protections are implemented inside the action itself - direct CLI invocations bypass them entirely, so a privileged trigger can end up executing fork code with repository secrets and a write token. Check out the base ref instead, or move execution to an unprivileged context.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/custom-checkout-command.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/custom-checkout-command.test.yaml)

