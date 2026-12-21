# image-without-digest-deploy

**Rule id:** `cicd-audit-rules.gitlab-ci.image-without-digest-deploy` · **Severity:** warning

A deploy/release/publish job runs its image pinned by tag but not by digest: the tag can be re-pushed with different content between review and deployment. Pin deployment images by digest (image@sha256:...).

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | gitlab-ci, containers |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/docker/custom_images.html](https://docs.gitlab.com/ee/ci/docker/custom_images.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/image-without-digest-deploy.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/image-without-digest-deploy.test.yaml)

