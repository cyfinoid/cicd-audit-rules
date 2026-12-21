# npm-token

**Rule id:** `cicd-audit-rules.secrets.npm-token` · **Severity:** error

String that looks like an npm publish token (npm_...) is committed in this workflow - it can publish malicious versions under your package name. Revoke it and reference it via ${{ secrets.NODE_AUTH_TOKEN }}.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets, npm |
| Category | security |

## References

- [https://docs.npmjs.com/about-access-tokens](https://docs.npmjs.com/about-access-tokens)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/npm-token.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/npm-token.test.yaml)

