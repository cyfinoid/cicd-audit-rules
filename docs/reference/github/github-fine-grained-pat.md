# github-fine-grained-pat

**Rule id:** `cicd-audit-rules.secrets.github-fine-grained-pat` · **Severity:** error

String that looks like a GitHub fine-grained personal access token (github_pat_...) is committed in this workflow. Revoke it and move the value to repository secrets (${{ secrets.* }}).

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/github-fine-grained-pat.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/github-fine-grained-pat.test.yaml)

