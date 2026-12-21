# slack-webhook

**Rule id:** `cicd-audit-rules.secrets.slack-webhook` · **Severity:** error

A Slack incoming-webhook URL is committed in this workflow; anyone with it can post as your integration. Move it to secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/slack-webhook.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/slack-webhook.test.yaml)

