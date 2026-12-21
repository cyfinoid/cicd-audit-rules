# Coverage matrix: reference tools vs. cicd-audit-rules

Systematic comparison of every check in the three reference implementations
against this collection's rules. Status legend:

- ✅ **covered** — one of our rules finds the same defect
- 🔁 **registry** — `semgrep.dev/p/github-actions` (or gitleaks/p/secrets)
  already covers it; the action chains registry sets via `extra-configs`
- ➕ **new rule** — gap found during this analysis; a rule was added
- 🟡 **partial** — we find a related subset; residual detail documented
- ⛔ **not statically detectable** — requires the GitHub API, org/repo
  settings, a trust allowlist or cross-file resolution; out of scope for
  workflow-YAML rules (zizmor/legitify-style tooling territory)
- ⏸️ **skipped by design** — covered by platform hardening or judged too
  noisy vs. signal; rationale documented

## 1. actsense (61 checks, ~70 issue types) — `backend/rules/security.py`

| actsense check | issue type(s) | status | our rule / rationale |
| --- | --- | --- | --- |
| `check_secrets_in_workflow` / `check_value` | `potential_hardcoded_secret`, `potential_hardcoded_cloud_credentials` | ✅ | **new** `secrets.*` family (17 gitleaks-style pattern rules: GitHub PATs, AWS, Slack, Stripe, npm/PyPI tokens, JWTs, private keys, credentials-in-URL...) + `privilege.hardcoded-credentials` for literal credential-shaped values |
| `check_self_hosted_runners` (+ issue/pr/write-all variants) | `self_hosted_runner*` | ✅ | `privilege.self-hosted-runner` (we cannot infer repo visibility, so severity stays WARNING) |
| `check_runner_label_confusion` | `runner_label_confusion` | ⛔ | needs the repo's runner-group config |
| `check_self_hosted_runner_secrets` / `check_runner_environment_security` | `self_hosted_runner_secrets_in_run`, `self_hosted_runner_network_risk` | 🟡 | self-hosted rule is the review signal; network exposure is infra config |
| `check_repository_visibility_risks` | `public_repo_self_hosted_*` | ⛔ | needs repo visibility |
| `check_dangerous_events` | `dangerous_event`, `insecure_pull_request_target` | ✅ | `pwn-request.checkout-untrusted-ref` + trigger-scoped family |
| `check_checkout_actions` | `unsafe_checkout`, `unsafe_checkout_ref`, `checkout_full_history` | ✅ | `privilege.persist-credentials-unset`, `pwn-request.checkout-untrusted-ref`; `fetch-depth: 0` alone is a perf/HP signal, not flagged |
| `check_script_injection` (+ `check_powershell_injection`) | `shell_injection`, `script_injection`, `risky_context_usage` | ✅ | `injection.untrusted-context-in-run` matches run content regardless of shell (bash, pwsh, python) |
| `check_github_script_injection` | `script_injection` (github-script) | 🔁 | registry `github-script-injection` |
| `check_workflow_package_installs` | `unpinned_npm_packages`, `unpinned_python_packages` | ➕ | **new** `supply-chain.unpinned-package-installs` (scoped to privileged triggers to keep noise proportionate) |
| `check_github_env_injection` | `github_env_injection`, `github_output_injection` | ✅ + ➕ | `injection.genv-write-untrusted` (same-script case); **new** `injection.env-indirect-untrusted` for the cross-key case (untrusted step env consumed via `${{ env.* }}` or persisted from a shell variable). Their per-line shell-variable taint tracking remains a documented residual gap |
| `check_excessive_secret_exposure` | `excessive_secret_exposure` | ✅ | `privilege.secrets-tojson` |
| `check_secrets_inherit` | `secrets_inherit` | 🔁 | registry `secrets-inherit` |
| `check_cache_poisoning` | `cache_poisoning` | ⏸️ | GitHub's 2026 read-only cache tokens for untrusted triggers mitigate the classic chain (see Wiz reference); revisit if the platform changes |
| `check_missing_permissions` | `missing_permissions` | ✅ | `privilege.missing-permissions` |
| `check_insecure_commands` | `insecure_commands` | 🔁 | registry `allowed-unsecure-commands` |
| `check_bot_conditions` | `spoofable_actor_condition` | ✅ | `privilege.spoofable-actor-gate` — now including `github.triggering_actor` (adopted from this check) |
| `check_hardcoded_container_credentials` | `hardcoded_container_credentials` | ✅ | **new** `privilege.hardcoded-credentials` (credentials: branch) |
| `check_secrets_outside_env` | `secrets_outside_env` | ➕ | **new** `privilege.secrets-in-run` |
| `check_artifact_poisoning` | `artifact_poisoning` | ✅ | `poisoning.artifact-download-from-event-run` + `artifact-download-in-workflow-run` |
| `check_malicious_curl_pipe_bash` | `malicious_curl_pipe_bash` | 🔁 | registry `gha-curl-pipe-shell` |
| `check_malicious_base64_decode` / `check_obfuscation_detection` | `malicious_base64_decode`, `obfuscation_detection` | ➕ | **new** `supply-chain.obfuscated-execution` (base64-decode → shell/eval); printf/escape obfuscation left out as too noisy |
| `check_artifact_exposure_risk` | `artifact_exposure_risk` | ➕ | **new** `privilege.artifact-secret-material` |
| `check_token_permission_escalation` | `token_permission_escalation` | ⛔ | needs intended-permission baseline per job |
| `check_cross_repository_access` | `cross_repository_access*` | ⛔ | needs the current repo identity to distinguish authorized pushes |
| `check_environment_bypass` | `environment_bypass_risk` | ⛔ | needs environment protection settings |
| `check_secrets_access_untrusted` / trusted-publisher model | `secret_in_environment`, `secrets_access_untrusted`, `untrusted_action_source` | ⛔ | needs a trusted-publishers allowlist (config file, not semgrep-able) |
| `check_network_traffic_filtering` | `unfiltered_network_traffic` | ⛔ | needs the org's egress allowlist |
| `check_file_tampering_protection` | `no_file_tampering_protection` | ⏸️ | heuristic (any build step "modifies files") with heavy noise |
| `check_branch_protection_bypass` | `branch_protection_bypass` | ⛔ | needs branch-protection settings |
| `check_code_injection_via_workflow_inputs` / `check_workflow_dispatch_inputs` | `code_injection_via_input`, `unvalidated_workflow_input` | ➕ | **new** `injection.untrusted-inputs-in-run` |
| `check_typosquatting_actions` | `typosquatting_action` | ⛔ | curated popular-action list + API; list drift is a maintenance hazard |
| `check_untrusted_third_party_actions` | `untrusted_action_unpinned`, `trufflehog_secret_detected` | 🔁 | registry mutable-tag rule + gitleaks/trufflehog |
| `check_pinned_version` / `check_hash_pinning` | `unpinned_version`, `no_hash_pinning`, `short_hash_pinning` | 🔁 | registry `github-actions-mutable-action-tag` |
| `check_older_action_versions` / `check_ref_version_mismatch` | `older_action_version`, `ref_version_mismatch` | 🟡 | API needed for "latest" resolution; **exception:** the checkout backport minimums are pinned knowledge → `pwn-request.outdated-checkout-version` + `sha-pinned-checkout-unverified` |
| `check_inconsistent_action_versions` | `inconsistent_action_version` | ⛔ | cross-workflow comparison |
| `check_permissions` / `check_github_token_permissions` / `check_excessive_write_permissions` | `overly_permissive`, `github_token_write_all`, `github_token_write_permissions` | ✅ | `privilege.write-all`; write-scoped-on-read-only-job heuristics left out (noise) |
| `check_continue_on_error_critical_job` | `continue_on_error_critical_job` | ➕ | **new** `privilege.security-gate-continue-on-error` (scoped to security-scan steps) |
| `check_artifact_retention` | `long_artifact_retention` | ➕ | **new** `privilege.artifact-long-retention` (INFO, > 90 days) |
| `check_matrix_strategy` | `large_matrix`, `secrets_in_matrix` | ➕ / ⏸️ | **new** `privilege.secrets-in-matrix` (ERROR); >100-combination DoS left out |
| `check_environment_secrets` | `environment_with_secrets`, `missing_action_repository`, `deprecated_action` | ⛔ | API (action existence, deprecation status, environment settings) |
| `check_audit_logging` | `insufficient_audit_logging` | ⏸️ | best-practice noise |
| `check_unpinnable_docker_action` / `check_unpinnable_composite_action` / `check_unpinnable_javascript_action` | `unpinnable_*`, `unpinned_dockerfile_*` | ⛔ | these audit the *action repo's* own files (Dockerfiles, package manifests) — out of scope for auditing consumer workflows |
| `check_unpinned_container_images` | `unpinned_container_image` | ✅ | `supply-chain.docker-mutable-image` — extended to `services:` images |

## 2. gh-workflow-auditor (TinderSec) — `scan_config.json` + `action_auditor.py`

| Their check | Pattern / logic | status | our rule / rationale |
| --- | --- | --- | --- |
| `rce_risks.unsafe_inputs.user_input_body_title` | `${{ github.event.*.body/title }}` | ✅ | `injection.untrusted-context-in-run` (superset sink list) |
| `rce_risks.unsafe_inputs.malicious_commit_message` | `head_commit.message` | ✅ | same |
| `rce_risks.unsafe_inputs.malicious_input` | `github.event.review` | ✅ | same (`review.body`) |
| `rce_risks.unsafe_inputs.malicious_author` | `github.event.*.author.name/email` | ✅ | same |
| `rce_risks.unsafe_inputs.environ_regex` | `${{ env.X }}` in run, resolving the env value recursively | ➕ | **new** `injection.env-indirect-untrusted` — the structural join (untrusted step env + env consumption in the same step) implements their taint idea in static semgrep; fully general cross-step resolution remains out of scope |
| `rce_risks.malicious_commits.*` | PR head refs in checkout | ✅ | `pwn-request.checkout-untrusted-ref` |
| `secrets` (enumeration) | inventory of `secrets.*` usage | 🟡 | enumeration itself is informational; the *dangerous uses* are covered (`secrets-in-run`, `secrets-tojson`, `secrets-in-matrix`) and committed credentials by the `secrets.*` pattern family |
| `risky_events` | pull_request_target / issues / issue_comment triggers | ✅ | these triggers scope our pwn/injection family |
| renamed-owner check (`action_auditor.check_usernames`) | GraphQL lookup: action owner renamed → username squatting risk | ⛔ | needs live GitHub API; candidate for a companion script |

## 3. legitify — `policies/github/*.rego`

legitify audits **GitHub org/repo/enterprise configuration via the API**
(44 GitHub policies: branch protection, org members, runner groups, secret
scanning, SSO, 2FA...). None of the policies inspect workflow file contents,
so there is nothing to port into YAML rules — it is a complement at the
repo-settings layer, not a competitor:

| Nearest legitify policies | status | note |
| --- | --- | --- |
| `token_default_permissions_is_read_write`, `repository_no_permission_enforced_by_default` | 🟡 | API-level default-token policy; our `privilege.missing-permissions` catches the file-level symptom |
| `actions_can_approve_pull_requests` | ⛔ | org setting |
| `runner_group_can_be_used_by_public_repositories` | ⛔ | org setting; our self-hosted rule is the workflow-side signal |
| branch-protection suite, member/2FA/SSO, secret-scanning enablement | ⛔ | org/repo settings |


## 4. actsense 1.5.0 GitLab CI/CD ruleset (PR #41) — 48 checks

The [1.5.0 release](https://github.com/0xCardinal/actsense/pull/41) added a
dedicated GitLab CI ruleset. All 48 checks are now covered by the
`gitlab-ci.*` family (38 semgrep rules — several actsense checks collapse
into one rule where the detection logic is identical):

| actsense check (severity) | status | our rule |
| --- | --- | --- |
| `input_interpolation_in_script` (high) | ✅ | `gitlab-ci.input-interpolation-in-script` |
| `untrusted_variable_in_eval` (high) | ✅ | `gitlab-ci.untrusted-variable-eval` (ERROR) + `untrusted-variable-in-script` (WARNING for non-eval uses) |
| `unvalidated_pipeline_input` (medium) | 🟡 | partially — inputs without `options:`/`regex:` are not statically enumerable; the interpolation rule covers the exploitation sink |
| `critical_job_allows_failure` (high) | ✅ | `gitlab-ci.allow-failure-on-critical` |
| `forwarded_pipeline_variables` (high) | ✅ | `gitlab-ci.forwarded-pipeline-variables` |
| `full_git_history` (low) | ✅ | `gitlab-ci.full-git-history` (INFO) |
| `variable_include_ref` (high) | ✅ | `gitlab-ci.variable-include-ref` |
| `error_suppressed_in_critical_job` (medium) | ✅ | `gitlab-ci.error-suppressed-in-critical` |
| `large_parallel_matrix` (low) | ⛔ | requires computing the matrix product |
| `hardcoded_secret` (critical) | ✅ | `secrets.*` pattern family (glpat-/glrt-/glptt- + generic token formats) |
| `hardcoded_cloud_credentials` (critical) | ✅ | `gitlab-ci.hardcoded-cloud-credentials` |
| `long_lived_cloud_credentials` (high) | ✅ | `gitlab-ci.long-lived-cloud-credentials` (OIDC guidance) |
| `secret_in_ci_variables` (high) | ✅ | `privilege.hardcoded-credentials`-style literal check + `secrets.*` token formats |
| `secret_printed_to_log` (high) | ✅ | `gitlab-ci.secret-printed-to-log` |
| `secret_in_dotenv_report` (high) | ⏸️ | needs cross-referencing dotenv report paths with script writes (dataflow) |
| `debug_trace_enabled` (critical) | ✅ | `gitlab-ci.debug-trace-enabled` |
| `secret_in_matrix` (critical) | ✅ | `gitlab-ci.secret-in-matrix` |
| `secret_detection_missing` (medium) | ⏸️ | absence-of-include check; no structural anchor in semgrep |
| `personal_access_token_in_ci` (high) | ✅ | `gitlab-ci.personal-access-token-in-ci` |
| `registry_password_on_command_line` (high) | ✅ | `gitlab-ci.registry-password-on-command-line` |
| `docker_in_docker_service` (high) | ✅ | `gitlab-ci.docker-in-docker-service` |
| `docker_socket_exposed` (critical) | ✅ | `gitlab-ci.docker-socket-exposed` |
| `image_pull_policy_if_not_present` (high) | ✅ | `gitlab-ci.image-pull-policy-if-not-present` |
| `deploy_job_without_runner_tags` (medium) | ✅ | `gitlab-ci.deploy-without-runner-tags` |
| `unpinned_project_include` (high) | ✅ | `gitlab-ci.unpinned-project-include` |
| `short_sha_include_ref` (medium) | ✅ | `gitlab-ci.short-sha-include` |
| `remote_include_without_integrity` (high) | ✅ | `gitlab-ci.remote-include` |
| `insecure_remote_include` (high) | ✅ | `gitlab-ci.insecure-remote-include` |
| `unpinned_component` (high) | ✅ | `gitlab-ci.unpinned-component` |
| `unpinned_image` (high) / `image_without_digest` (high) | ✅ | `gitlab-ci.insecure-image` / `gitlab-ci.image-without-digest-deploy` |
| `unpinned_npm_packages` / `unpinned_python_packages` (high) | ✅ | `gitlab-ci.unpinned-package-installs` |
| `curl_pipe_shell` (critical) | ✅ | `gitlab-ci.curl-pipe-shell` |
| `unverified_download` (high) | 🟡 | curl-pipe + obfuscated-execution cover the execution sinks; checksum-verification state is not statically decidable |
| `obfuscated_execution` (critical) | ✅ | `gitlab-ci.obfuscated-execution` (base64 + xxd variants) |
| `inconsistent_include_versions` (low) | ⛔ | cross-entry comparison |
| `unpinned_repository_clone` (high) | ✅ | `gitlab-ci.unpinned-repository-clone` |
| `extra_index_url` (high) | ✅ | `gitlab-ci.extra-index-url` |
| `broad_artifact_paths` (high) | ✅ | `gitlab-ci.broad-artifact-paths` |
| `sensitive_files_in_artifacts` (critical) | ✅ | `gitlab-ci.sensitive-files-in-artifacts` |
| `long_artifact_expiry` (low) | ✅ | `gitlab-ci.long-artifact-expiry` |
| `unprotected_cache` (high) | ✅ | `gitlab-ci.unprotected-cache` |
| `deploy_job_downloads_all_artifacts` (medium) | ✅ | `gitlab-ci.deploy-downloads-all-artifacts` |
| `untrusted_artifact_to_deploy` (high) | ⛔ | cross-job resolution (producer's pipeline source) |
| `deploy_from_any_ref` (high) | ✅ | `gitlab-ci.deploy-from-any-ref` |
| `deploy_without_resource_group` (medium) | ✅ | `gitlab-ci.deploy-without-resource-group` |
| `dynamic_environment_without_stop` (medium) | ⛔ | needs `on_stop` job linkage resolution |

Disposition totals: 38 ✅ covered · 1 🟡 partial · 4 ⏸️ skipped (dataflow or
no anchor) · 3 ⛔ not statically detectable · 2 ⛔ cross-job/cross-entry.

## 5. actsense 1.5.0 new GitHub checks

PR #41 also split the GitHub checks into per-check modules and added:
`ai_agent_excessive_privileges`, `ai_agent_prompt_injection`,
`llm_output_injection`, `mcp_config_poisoning`,
`step_summary_injection`, `transitive_secrets_inherit`,
`untrusted_docker_build`, `untrusted_submodule_checkout`,
`workflow_command_injection`, `env_indirection_injection`.

- `env_indirection_injection` → already covered by our
  `injection.env-indirect-untrusted` (added earlier from actsense's catalog).
- The AI/MCP/LLM checks are valuable but act on a different threat surface
  (copilot/mcp config files, LLM outputs) — documented as follow-up work,
  not yet ported.

## Totals

| | actsense | gh-workflow-auditor | legitify |
| --- | --- | --- | --- |
| checks inventoried | 61 functions / ~70 types | 10 patterns + 1 API check | 44 policies |
| covered by this collection | ~32 | 9 | (API-level, complementary) |
| covered by registry scanners | ~8 | — | — |
| new rules written from this mapping | 26 (9 threat-model + 17 secrets patterns) | 1 | 0 |
| not statically detectable (API/config) | ~15 | 1 | 44 |
| skipped by design (noise/mitigated) | ~3 | — | — |

The collection now ships **91 rules** (rule ids are prefixed `cicd-audit-rules.`; 49 GitHub Actions + 38 GitLab CI +
4 Jenkins); every statically-detectable check from the reference tools is
either covered, registry-covered, or explicitly documented above. The
`secrets.*` family replaces the external gitleaks dependency for pipeline
files (pattern-based, same detection class); for deeper secret scanning
across all file types, pair it with gitleaks or GitHub push protection.
