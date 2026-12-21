# merge-ref-checkout

**Rule id:** `cicd-audit-rules.pwn-request.merge-ref-checkout` · **Severity:** warning

refs/pull/N/merge is a mutable ref: code can change between approval and execution, so an attacker can push a malicious commit after a maintainer has reviewed or commented. Check out the exact reviewed head SHA and abort if the pull request was updated after approval.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/merge-ref-checkout.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/merge-ref-checkout.test.yaml)

