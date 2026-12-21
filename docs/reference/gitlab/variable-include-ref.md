# variable-include-ref

**Rule id:** `cicd-audit-rules.gitlab-ci.variable-include-ref` · **Severity:** error

An include takes its ref from a variable or pipeline input. The included CI configuration - which defines what jobs run - is then chosen by whoever controls that variable, instead of a pinned commit. Pin included configuration to a full commit SHA.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/includes/](https://docs.gitlab.com/ee/ci/includes/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/variable-include-ref.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/variable-include-ref.test.yaml)

