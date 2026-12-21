# openai-key

**Rule id:** `cicd-audit-rules.secrets.openai-key` · **Severity:** error

String that looks like an OpenAI API key is committed in this workflow. Rotate it and move it to secrets context (${{ secrets.* }}).

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/openai-key.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/openai-key.test.yaml)

