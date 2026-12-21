# slack-token

**Rule id:** `cicd-audit-rules.secrets.slack-token` · **Severity:** error

String that looks like a Slack token (xoxb-/xoxp-/xoxa-...) is committed in this workflow. Revoke it in the Slack app settings and pass it via ${{ secrets.* }}.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/slack-token.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/slack-token.test.yaml)

