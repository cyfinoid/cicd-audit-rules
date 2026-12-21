# Contributing

Thanks for looking at **cicd-audit-rules**. The repo is intentionally
mechanical: one rule per file, one test file per rule, three verification
layers. Everything below assumes you can run `semgrep` (1.180.0 pinned) and
python 3.12+.

## Layout

```
rules/github/<check>.yaml      one rule per file (49 rules)
rules/gitlab/<check>.yaml      one rule per file (38 rules)
rules/jenkins/<check>.yaml     one rule per file, generic mode (4 rules)
tests/<system>/<check>.test.yaml   the rule's annotated bad/good fixtures
tests/unit/                    pytest for the helper scripts
samples/bad/, samples/good/    realistic scenario corpus + frozen manifest
scripts/                       audit CLI, SARIF/summary converters, e2e harness
```

Rule ids are prefixed `cicd-audit-rules.<family>.<check>` (GitHub),
`cicd-audit-rules.gitlab-ci.<check>` (GitLab), `cicd-audit-rules.jenkins.<check>`
(Jenkins).

## Adding a rule

1. Create `rules/<system>/<check>.yaml` — copy the closest existing rule and
   keep the metadata block (category, confidence, references) filled in.
2. Create `tests/<system>/<check>.test.yaml` with at least one bad case
   (`# ruleid: <full-rule-id>` directly above the anchored line) and one good
   case that must **not** fire. Per-system conventions:
   - GitHub fixtures that also trip registry rules carry
     `# nosemgrep: <registry-rule-id>`.
   - Fake credentials carry `# gitleaks:allow`.
   - GitLab fixtures are generated from `tests/gitlab/generate.py` — prefer
     editing the spec there if your change fits the existing shape.
3. Run the checks:

```bash
semgrep scan --config rules --validate
semgrep scan --test --config rules tests/
python3 scripts/e2e.py
python3 -m pytest tests/unit -q
```

4. If your rule is meant to fire on the `samples/bad/` corpus, re-freeze the
   manifest (`python3 scripts/e2e.py --update`) and include the diff.

## Testing conventions

- Annotations reference **only** the rule under test — a per-check test file
  is evaluated against only its own rule file.
- Bad fixtures are deliberately vulnerable; keep `# nosemgrep:`/`# gitleaks:allow`
  markers so generic repo-wide scanners don't double-report them.
- File-level rules (like `missing-permissions`) cannot share a document with
  their positive case — document the negative case in `samples/good/`.

## Docs

The per-check reference pages on
[cicd-audit-rules docs](https://cyfinoid.github.io/cicd-audit-rules/) are
generated from the rule files (`scripts/generate_docs.py` + mkdocs) — never
edit `docs/reference/` by hand.

## Reporting false positives / negatives

Open an issue with the pipeline snippet, the rule id, and what you expected.
For suspected true positives we won't act on, use a `# nosemgrep:` comment
locally — don't fork the rule file.
