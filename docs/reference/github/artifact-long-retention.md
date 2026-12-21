# artifact-long-retention

**Rule id:** `cicd-audit-rules.privilege.artifact-long-retention` · **Severity:** info

Artifacts are kept for more than 90 days. Long-lived artifacts broaden the window in which embedded sensitive data (logs, dependency dumps, debug output) stays downloadable by everyone with read access. Reduce retention to the minimum the workflow actually needs.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions |
| Category | security |

## References

- [https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/retention-periods-for-workflow-runs-and-artifacts](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/retention-periods-for-workflow-runs-and-artifacts)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/artifact-long-retention.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/artifact-long-retention.test.yaml)

