# hardcoded-credential-patterns

**Rule id:** `cicd-audit-rules.jenkins.hardcoded-credential-patterns` · **Severity:** error

A string that looks like a live credential (GitHub/AWS/GitLab/Slack/Stripe/API tokens, JWTs, private key blocks, credentials embedded in URLs) appears in the Jenkinsfile. Rotate it and move it to the Jenkins credentials store, referenced via withCredentials.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | jenkins, ci-cd |
| Category | security |

## References

- [https://www.jenkins.io/doc/book/pipeline/syntax/](https://www.jenkins.io/doc/book/pipeline/syntax/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/jenkins/hardcoded-credential-patterns.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/jenkins/hardcoded-credential-patterns.test.yaml)

