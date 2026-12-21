# jwt

**Rule id:** `cicd-audit-rules.secrets.jwt` · **Severity:** error

A JSON Web Token is committed in this workflow. JWTs carry live credentials or session state; anyone with read access can replay it. Remove it and generate tokens at run time (e.g. OIDC, actions/github-script) instead of committing them.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/jwt.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/jwt.test.yaml)

