# sendgrid-key

**Rule id:** `cicd-audit-rules.secrets.sendgrid-key` · **Severity:** error

String that looks like a SendGrid API key (SG.xxx.yyy) is committed in this workflow. Rotate it and move it to secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/sendgrid-key.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/sendgrid-key.test.yaml)

