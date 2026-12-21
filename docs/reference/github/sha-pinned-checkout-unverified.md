# sha-pinned-checkout-unverified

**Rule id:** `cicd-audit-rules.pwn-request.sha-pinned-checkout-unverified` · **Severity:** warning

This workflow is triggered by an untrusted-capable event and checks out code with a SHA-pinned actions/checkout. Because GitHub's fork-checkout protections live inside the action itself, a SHA predating the July 2026 backport (v2.8.0, v3.7.0, v4.4.0, v5.1.0, v6.1.0, v7.0.0) runs legacy code with no safety checks - SHA pinning can silently bypass platform defenses. Resolve the SHA to its release tag and confirm it is at or above the backported minimum.

| Field | Value |
| --- | --- |
| Confidence | LOW |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/sha-pinned-checkout-unverified.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/sha-pinned-checkout-unverified.test.yaml)

