# registry-password-on-command-line

**Rule id:** `cicd-audit-rules.gitlab-ci.registry-password-on-command-line` · **Severity:** warning

A script logs into a container registry with the password on the command line (docker/podman/buildah/skopeo login -p). Command lines are visible in process listings and logs. Use --password-stdin (or CI_JOB_TOKEN with the registry) instead.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, secrets, containers |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/docker/authenticate_registry.html](https://docs.gitlab.com/ee/ci/docker/authenticate_registry.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/registry-password-on-command-line.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/registry-password-on-command-line.test.yaml)

