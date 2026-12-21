# secrets-in-run

**Rule id:** `cicd-audit-rules.privilege.secrets-in-run` · **Severity:** warning

A secret is interpolated directly into a run script with ${{ secrets.* }}. GitHub masks known secret values in logs, but the substitution happens before the shell runs, so the value lands in the script file, process arguments and command history - any bug in that script (or any tool it calls with verbose output) can leak it. Pass secrets through step env: variables and reference the quoted variable instead.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/secrets-in-run.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/secrets-in-run.test.yaml)

