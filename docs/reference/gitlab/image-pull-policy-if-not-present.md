# image-pull-policy-if-not-present

**Rule id:** `cicd-audit-rules.gitlab-ci.image-pull-policy-if-not-present` · **Severity:** warning

An image (or service) sets pull_policy: if_not_present (or never). The runner then reuses whatever image is already cached on the host, so a previous (possibly compromised) build's image persists into this job. Use the default always policy on shared runners.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, containers |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/docker/custom_images.html](https://docs.gitlab.com/ee/ci/docker/custom_images.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/image-pull-policy-if-not-present.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/image-pull-policy-if-not-present.test.yaml)

