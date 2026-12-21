# anthropic-key

**Rule id:** `cicd-audit-rules.secrets.anthropic-key` · **Severity:** error

String that looks like an Anthropic API key (sk-ant-...) is committed in this workflow. Rotate it and move it to secrets context (${{ secrets.* }}).

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/anthropic-key.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/anthropic-key.test.yaml)

