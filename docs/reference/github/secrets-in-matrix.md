# secrets-in-matrix

**Rule id:** `cicd-audit-rules.privilege.secrets-in-matrix` · **Severity:** error

A secret is interpolated into a job's matrix values. Matrix instantiations are rendered into the workflow run UI, logs and API responses, so the secret value is exposed well beyond the runner - including to users who only have read access to Actions history. Generate matrix combinations from a neutral list and resolve secrets inside steps via env vars.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/secrets-in-matrix.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/secrets-in-matrix.test.yaml)

