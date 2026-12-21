# github-pat

**Rule id:** `cicd-audit-rules.secrets.github-pat` · **Severity:** error

String that looks like a GitHub personal access token (ghp_/gho_/ghu_/ghs_/ghr_) is committed in this workflow. Anyone with read access to the repository, its forks or its Actions logs can retrieve it and act as the token owner. Remove it from the file, revoke the token, and reference it via ${{ secrets.* }} instead.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets |
| Category | security |

## References

- [https://docs.github.com/en/code-security/secret-scanning](https://docs.github.com/en/code-security/secret-scanning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/github-pat.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/github-pat.test.yaml)

