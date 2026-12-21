# docker-in-docker-service

**Rule id:** `cicd-audit-rules.gitlab-ci.docker-in-docker-service` · **Severity:** warning

The job runs the docker:dind service. dind requires privileged mode on the runner, which weakens isolation for every job on it. Prefer rootless image builds (buildah, kaniko, buildkit with rootless config) or a dedicated, locked-down runner group for dind jobs.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, containers |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/docker/using_docker_build.html](https://docs.gitlab.com/ee/ci/docker/using_docker_build.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/docker-in-docker-service.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/docker-in-docker-service.test.yaml)

