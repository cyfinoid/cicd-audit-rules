# debug-trace-enabled

**Rule id:** `cicd-audit-rules.gitlab-ci.debug-trace-enabled` · **Severity:** error

CI_DEBUG_TRACE (or CI_DEBUG_SERVICES) is enabled in the configuration. Debug tracing prints every command, variable expansion and service connection - including masked secret handling - into the job log. Enable it temporarily per-job via the UI for troubleshooting, never in the committed configuration.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/variables/](https://docs.gitlab.com/ee/ci/variables/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/debug-trace-enabled.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/debug-trace-enabled.test.yaml)

