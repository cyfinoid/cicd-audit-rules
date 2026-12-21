# insecure-image

**Rule id:** `cicd-audit-rules.gitlab-ci.insecure-image` · **Severity:** warning

The job image is referenced without a tag (implies latest) or with :latest: whoever controls the registry can change the code this job executes without any repo change. Pin the image to an immutable digest (image@sha256:...) or at least a specific version tag.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, containers |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/docker/custom_images.html](https://docs.gitlab.com/ee/ci/docker/custom_images.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/insecure-image.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/insecure-image.test.yaml)

