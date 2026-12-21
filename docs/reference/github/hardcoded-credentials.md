# hardcoded-credentials

**Rule id:** `cicd-audit-rules.privilege.hardcoded-credentials` · **Severity:** warning

A credential-shaped input (password, token, API key, ...) is set to a literal value instead of a secrets expression. Hardcoded credentials live in workflow history and every fork of the repository, and they survive rotation of the person who committed them. Move the value to a repository/environment secret and reference it with ${{ secrets.* }}.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/hardcoded-credentials.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/hardcoded-credentials.test.yaml)

