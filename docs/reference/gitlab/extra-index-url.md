# extra-index-url

**Rule id:** `cicd-audit-rules.gitlab-ci.extra-index-url` · **Severity:** warning

pip is configured with an extra index (--extra-index-url or PIP_EXTRA_INDEX_URL). pip consults every configured index and picks the highest version, so a malicious package uploaded to the extra index shadows your private mirror. Use --index-url for the private mirror only, or pin packages to hashes.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci, pypi |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/](https://docs.gitlab.com/ee/ci/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/extra-index-url.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/extra-index-url.test.yaml)

