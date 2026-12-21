# forwarded-pipeline-variables

**Rule id:** `cicd-audit-rules.gitlab-ci.forwarded-pipeline-variables` · **Severity:** warning

A trigger job sets forward:pipeline_variables: true, forwarding every variable of the upstream pipeline into the child pipeline. Upstream variables may include merge-request-provided values; forward only what the child needs, or drop the flag.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/pipelines/downstream_pipelines.html](https://docs.gitlab.com/ee/ci/pipelines/downstream_pipelines.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/forwarded-pipeline-variables.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/forwarded-pipeline-variables.test.yaml)

