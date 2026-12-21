# credentials-in-url

**Rule id:** `cicd-audit-rules.secrets.credentials-in-url` · **Severity:** error

Credentials are embedded in a URL (scheme://user:password@host). URLs end up in process listings, logs and error messages, so the password is effectively public inside the job. Use a credential helper or pass the secret via an env var and consume it from git's credential store.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions, secrets, git |
| Category | security |

## References

- [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/credentials-in-url.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/credentials-in-url.test.yaml)

