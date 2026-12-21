# long-lived-cloud-credentials

**Rule id:** `cicd-audit-rules.gitlab-ci.long-lived-cloud-credentials` · **Severity:** warning

The job authenticates to a cloud with static credentials (AWS access keys, Azure client secrets, Google service-account files). Static keys outlive people and machines and are the most-exfiltrated credential class. Prefer GitLab OIDC: id_tokens with the cloud provider's federation (configure-aws-credentials, azure/login with client-id/tenant-id and federated token).

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, secrets |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/cloud_services/](https://docs.gitlab.com/ee/ci/cloud_services/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/long-lived-cloud-credentials.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/long-lived-cloud-credentials.test.yaml)

