# hardcoded-cloud-credentials

**Rule id:** `cicd-audit-rules.gitlab-ci.hardcoded-cloud-credentials` · **Severity:** error

A literal cloud credential (AWS secret access key, Azure client secret...) is written into the pipeline's variables. It lives in configuration history and every fork. Rotate it, store it as a masked and protected CI/CD variable, and prefer OIDC/id_tokens federation.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/secrets/](https://docs.gitlab.com/ee/ci/secrets/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/hardcoded-cloud-credentials.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/hardcoded-cloud-credentials.test.yaml)

