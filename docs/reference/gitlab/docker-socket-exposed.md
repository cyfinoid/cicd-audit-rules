# docker-socket-exposed

**Rule id:** `cicd-audit-rules.gitlab-ci.docker-socket-exposed` · **Severity:** error

The job reaches the runner host's Docker daemon (DOCKER_HOST pointing at unix:///var/run/docker.sock or direct socket use). A job with host daemon access can escape its container, read other build contexts and plant images on the runner. Use docker:dind with TLS, or a dedicated runner for image builds.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, containers |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/docker/using_docker_build.html](https://docs.gitlab.com/ee/ci/docker/using_docker_build.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/docker-socket-exposed.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/docker-socket-exposed.test.yaml)

