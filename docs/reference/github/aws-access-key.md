# aws-access-key

**Rule id:** `cicd-audit-rules.secrets.aws-access-key` · **Severity:** error

String that looks like an AWS access key ID (AKIA/ASIA/...) is committed in this workflow. Deactivate the key in IAM, clear it from history, and switch to OIDC federation (actions/configure-aws-credentials with role-to-assume) instead of long-lived keys.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | github-actions, secrets, aws |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/aws-access-key.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/aws-access-key.test.yaml)

