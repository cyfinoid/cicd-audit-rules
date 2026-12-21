# missing-permissions

**Rule id:** `cicd-audit-rules.privilege.missing-permissions` · **Severity:** warning

No top-level permissions: block - the GITHUB_TOKEN defaults to the repository's default (often read/write on older repos). Declare the least privilege the workflow needs, e.g. permissions: { contents: read } at the top level and narrower per-job scopes where required.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/missing-permissions.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/missing-permissions.test.yaml)

