# private-key-block

**Rule id:** `cicd-audit-rules.secrets.private-key-block` · **Severity:** error

A private key block (-----BEGIN ... PRIVATE KEY-----) is committed in this workflow. Private keys must never live in version control or workflow files: revoke/replace the key and mount it at run time from secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/private-key-block.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/private-key-block.test.yaml)

