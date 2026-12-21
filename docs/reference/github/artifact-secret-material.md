# artifact-secret-material

**Rule id:** `cicd-audit-rules.privilege.artifact-secret-material` · **Severity:** warning

This upload-artifact step collects files that typically contain secrets (dotfiles like .env, credentials such as .npmrc/.netrc, key material like *.pem/*.key, or .ssh/.aws/.kube state). Artifacts are downloadable by anyone with read access to the repository and are not covered by GitHub's 2026 cache-token protections. Restrict the path list to build outputs and add these files to .gitignore-style exclusions.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/artifact-secret-material.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/artifact-secret-material.test.yaml)

