# deploy-downloads-all-artifacts

**Rule id:** `cicd-audit-rules.gitlab-ci.deploy-downloads-all-artifacts` · **Severity:** warning

A deploy/release job sets neither needs nor dependencies, so it downloads the artifacts of every earlier job - including artifacts produced by merge-request pipelines. Declare explicit needs for the artifacts the deployment actually consumes.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html](https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/deploy-downloads-all-artifacts.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/deploy-downloads-all-artifacts.test.yaml)

