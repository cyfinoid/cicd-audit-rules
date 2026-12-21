# deploy-without-resource-group

**Rule id:** `cicd-audit-rules.gitlab-ci.deploy-without-resource-group` · **Severity:** warning

A deploy/release job sets no resource_group, so concurrent pipelines can deploy to the same environment simultaneously and interleave partially applied changes. Assign the job to a resource_group to serialize deployments per environment.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/resource_groups/](https://docs.gitlab.com/ee/ci/resource_groups/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/deploy-without-resource-group.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/deploy-without-resource-group.test.yaml)

