# broad-artifact-paths

**Rule id:** `cicd-audit-rules.gitlab-ci.broad-artifact-paths` · **Severity:** warning

A job uploads the whole workspace (., ./, $CI_PROJECT_DIR) or all untracked files as artifacts. That sweeps in whatever earlier steps left behind - credentials written to disk, .env files, caches - and publishes them as downloadable artifacts. List explicit output paths.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html](https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/broad-artifact-paths.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/broad-artifact-paths.test.yaml)

