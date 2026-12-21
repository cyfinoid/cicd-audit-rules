# write-all

**Rule id:** `cicd-audit-rules.privilege.write-all` · **Severity:** error

permissions: write-all grants every token in this workflow full write access to the repository, packages and more. Combined with any injection or untrusted-checkout bug this is instant compromise. Grant only the scopes the workflow needs (contents: read is a sane default) at the top level, and add tighter per-job blocks.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/write-all.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/write-all.test.yaml)

