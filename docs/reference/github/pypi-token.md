# pypi-token

**Rule id:** `cicd-audit-rules.secrets.pypi-token` · **Severity:** error

String that looks like a PyPI upload token (pypi-...) is committed in this workflow. Revoke it and reference it via ${{ secrets.PYPI_TOKEN }}.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets, pypi |
| Category | security |

## References

- [https://docs.pypi.org/trusted-publishers/](https://docs.pypi.org/trusted-publishers/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/pypi-token.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/pypi-token.test.yaml)

