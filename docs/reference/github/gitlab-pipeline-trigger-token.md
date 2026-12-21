# gitlab-pipeline-trigger-token

**Rule id:** `cicd-audit-rules.secrets.gitlab-pipeline-trigger-token` · **Severity:** error

String that looks like a GitLab pipeline trigger token (glptt-...) is committed in this workflow. Revoke it and trigger downstream pipelines via CI_JOB_TOKEN or the API with secrets context.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets, gitlab |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/triggers/](https://docs.gitlab.com/ee/ci/triggers/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/gitlab-pipeline-trigger-token.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/gitlab-pipeline-trigger-token.test.yaml)

