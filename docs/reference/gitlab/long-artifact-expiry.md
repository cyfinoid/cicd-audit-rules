# long-artifact-expiry

**Rule id:** `cicd-audit-rules.gitlab-ci.long-artifact-expiry` · **Severity:** info

Artifacts are kept for more than 90 days (or forever). Long retention widens the window in which artifact contents (logs, dumps, build outputs) stay downloadable. Set expire_in to the minimum the pipeline needs.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html](https://docs.gitlab.com/ee/ci/jobs/job_artifacts.html)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/long-artifact-expiry.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/long-artifact-expiry.test.yaml)

