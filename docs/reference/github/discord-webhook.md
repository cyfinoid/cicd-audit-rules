# discord-webhook

**Rule id:** `cicd-audit-rules.secrets.discord-webhook` · **Severity:** error

A Discord webhook URL is committed in this workflow; anyone with it can post to the channel. Move it to secrets context (${{ secrets.* }}).

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/discord-webhook.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/discord-webhook.test.yaml)

