# persist-credentials-unset

**Rule id:** `cicd-audit-rules.privilege.persist-credentials-unset` · **Severity:** warning

actions/checkout persists the GITHUB_TOKEN in .git/config by default, leaving a write token on disk for every later step. Any injected or downloaded code in a subsequent step can read it and push to the repository. Add with: { persist-credentials: false } unless the workflow really pushes with the checkout's token.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/persist-credentials-unset.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/persist-credentials-unset.test.yaml)

