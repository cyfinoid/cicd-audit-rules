# google-api-key

**Rule id:** `cicd-audit-rules.secrets.google-api-key` · **Severity:** error

String that looks like a Google API key (AIza...) is committed in this workflow. Restrict or rotate the key in Google Cloud console and move it to secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/google-api-key.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/google-api-key.test.yaml)

