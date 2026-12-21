# spoofable-actor-gate

**Rule id:** `cicd-audit-rules.privilege.spoofable-actor-gate` · **Severity:** warning

Authorization logic based on github.actor, github.triggering_actor, author_association or substring checks over comment/issue bodies is spoofable or untrustworthy: author_association does not reflect current permissions, actor names can collide, and anyone can comment "/deploy" or open issues. Verify the actor's actual permission (getCollaboratorPermissionLevel, write or above) via the API, and validate command arguments against a strict anchored allowlist.

| Field | Value |
| --- | --- |
| Confidence | MEDIUM |
| Technology | github-actions |
| Category | security |

## References

- [https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning](https://www.wiz.io/blog/github-actions-security-pwn-request-reckoning)

## Source

- [Rule file](https://github.com/cyfinoid/cicd-audit-rules/blob/main/rules/github/spoofable-actor-gate.yaml)
- [Test fixtures](https://github.com/cyfinoid/cicd-audit-rules/blob/main/tests/github/spoofable-actor-gate.test.yaml)

