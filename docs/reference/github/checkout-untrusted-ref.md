# checkout-untrusted-ref

**Rule id:** `cicd-audit-rules.pwn-request.checkout-untrusted-ref` · **Severity:** error

A step checks out a ref derived from untrusted event data (PR head ref/sha, workflow_run head, refs/pull/*). If this runs in a privileged trigger (pull_request_target, workflow_run, issue_comment, repository_dispatch) the checked-out code executes with repository secrets and a write token: a pwn request. Pin to the base ref or a reviewed SHA instead, and never execute checked-out fork code.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)
- [https://securitylab.github.com/research/github-actions-preventing-pwn-requests/](https://securitylab.github.com/research/github-actions-preventing-pwn-requests/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/checkout-untrusted-ref.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/checkout-untrusted-ref.test.yaml)

