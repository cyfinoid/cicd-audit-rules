# secret-in-matrix

**Rule id:** `cicd-audit-rules.gitlab-ci.secret-in-matrix` · **Severity:** error

A parallel:matrix entry carries a credential-shaped value (a literal token or a variable named TOKEN/PASSWORD/SECRET). Matrix instantiations are rendered into the pipeline UI and job logs. Keep credentials out of the matrix; resolve them inside the job from protected CI/CD variables.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/yaml/#parallelmatrix](https://docs.gitlab.com/ee/ci/yaml/#parallelmatrix)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/secret-in-matrix.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/secret-in-matrix.test.yaml)

