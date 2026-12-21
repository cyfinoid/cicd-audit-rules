# short-sha-include

**Rule id:** `cicd-audit-rules.gitlab-ci.short-sha-include` · **Severity:** warning

An include:project ref is an abbreviated commit SHA. Short SHAs are ambiguous (commits can be crafted to share a prefix); pin includes to the full 40-character commit SHA.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/includes/](https://docs.gitlab.com/ee/ci/includes/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/short-sha-include.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/short-sha-include.test.yaml)

