# gitlab-pat

**Rule id:** `cicd-audit-rules.secrets.gitlab-pat` · **Severity:** error

String that looks like a GitLab personal access token (glpat-...) is committed in this workflow. Revoke it and move the value to secrets context (${{ secrets.* }}).

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/gitlab-pat.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/gitlab-pat.test.yaml)

