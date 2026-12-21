# secrets-tojson

**Rule id:** `cicd-audit-rules.privilege.secrets-tojson` · **Severity:** error

toJSON(secrets) serializes every secret available to the workflow into one string. Interpolated into a run script, log statement or action input it dumps the entire secret store to wherever that string goes - logs, artifacts, third-party APIs. Pass only the individual secrets a step needs via env vars.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/secrets-tojson.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/secrets-tojson.test.yaml)

