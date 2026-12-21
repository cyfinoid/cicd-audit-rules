# unprotected-cache

**Rule id:** `cicd-audit-rules.gitlab-ci.unprotected-cache` · **Severity:** warning

A job sets cache:unprotect: true, so caches written by unprotected branches (including merge requests from forks) can be restored by protected-branch jobs - and vice versa: merge-request code gets to choose what protected jobs restore and run. Remove unprotect and keep protected/unprotected caches separate; do not restore dependencies from a cache in deploy jobs.

| Field | Value |
| --- | --- |
| Confidence | HIGH |
| Technology | gitlab-ci |
| Category | security |

## References

- [https://docs.gitlab.com/ee/ci/caching/](https://docs.gitlab.com/ee/ci/caching/)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/gitlab/unprotected-cache.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/gitlab/unprotected-cache.test.yaml)

