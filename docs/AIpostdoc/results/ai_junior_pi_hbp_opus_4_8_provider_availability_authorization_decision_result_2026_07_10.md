# AI Junior PI HBP Opus 4.8 Provider Availability Authorization Decision Result

Date: 2026-07-10

Status:

```text
BLOCKED_RETRY_OR_ALTERNATE_MODEL_AUTHORIZATION_REQUIRED
```

Plan:

```text
docs/plans/ai_junior_pi_hbp_opus_4_8_provider_availability_authorization_decision_plan_2026_07_10.md
```

## Result

Local forensics found no repository-side translation from `model=opus` to a concrete Claude Opus
4.8 provider model. The Codex-supervised worker wrapper sets `model` from `--model`, defaults it to
`sonnet`, and passes the chosen value directly to Claude CLI as `--model "$model"` before executing
`claude`. The worker settings files inspected are permission policies only; they contain no model
alias map.

The current HBP package therefore remains in this state:

```text
intended_model: Claude Opus 4.8
execution_surface: Claude Code model=opus effort=high
observed_provider_resolution: unavailable claude-opus-4-7
accepted_baseline_rows: 0
invalid_run_rows: 1
unlaunched_rows: 5
validate_hbp_baseline_results: blocked
replay_review: not run
```

The local wrapper/config evidence does not prove whether Claude Opus 4.8 is available through the
provider. It only shows that the local wrapper did not itself translate `opus` to a concrete Opus
4.8 model identifier. The earlier local `claude --version` and `claude --help` permission-denied
observation is local CLI/sandbox executability evidence only; it is not a model availability
finding and was not used as a basis for retry.

## Decision

Do not run additional HBP rows yet. Do not retry `model=opus`, substitute another model, or run
replay under the current authorization record.

The next HBP action requires one explicit human decision:

```text
authorize_minimal_non_answer_model_availability_probe
or authorize_exact_hbp_retry_under_known_opus_4_8_identifier_or_surface
or authorize_alternate_model_hbp_baseline_surface
or defer_hbp_baselines_and_continue_local_productization
```

## Evidence Table

| evidence | local finding | interpretation |
| --- | --- | --- |
| `/home/chakwong/python/claudecodex/scripts/claude_worker.sh` | `--model` sets `model` and the wrapper passes `--model "$model"` to `claude` | The wrapper is pass-through for the model argument; no local alias translation was found. |
| `/home/chakwong/.claude/settings.codex-worker.json` | permissions policy only | No model alias mapping was found. |
| `/home/chakwong/python/claudecodex/claude/codex-supervised-worker-settings.json` | permissions policy only | No model alias mapping was found. |
| HBP invalid-run artifacts | intended Claude Opus 4.8, observed unavailable `claude-opus-4-7`, no baseline answer | Provider/model availability remains the blocker; the first row is not a baseline result. |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Close local forensics and require explicit next authorization | PASS: wrapper/settings evidence recorded and HBP package preserved as blocked | PASS: no Claude call, no retry, no model substitution, no replay, no forbidden artifacts | Whether Opus 4.8 is available through the provider and which exact Claude Code surface should be used | Ask for one explicit probe, retry, alternate-model, or deferral decision | HBP baseline behavior, Opus 4.8 availability, benchmark completion, Month 5 completion, product capability, AI Junior PI win |

## Run Manifest

| field | value |
| --- | --- |
| git commit | local dirty worktree; do not infer committed provenance |
| environment | repository default Python with `PYTHONPATH=src`; local shell inspection only |
| command class | `sed`, `nl`, `rg`, mission-control validators, focused pytest |
| Claude/model/API calls | none |
| CPU/GPU status | N/A |
| data version | HBP approval package and invalid-run package under `docs/AIpostdoc/` |
| random seeds | N/A |
| output artifact paths | this result note, matching plan, matching reset memo, mission-control state/milestone updates |
| plan file | `docs/plans/ai_junior_pi_hbp_opus_4_8_provider_availability_authorization_decision_plan_2026_07_10.md` |
| result file | this file |

## Validation

| command | status | interpretation |
| --- | --- | --- |
| `python3 -m json.tool docs/AIpostdoc/mission_control_state.json` | PASS | Mission-control state remains valid JSON. |
| `python3 -m json.tool docs/AIpostdoc/mission_control_milestones.json` | PASS | Milestone registry remains valid JSON. |
| `PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py` | PASS | Mission control accepts the new blocked HBP retry/alternate-model frontier. |
| `PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones` | PASS | Next milestone is `mc_milestone_2026_07_10_hbp_opus_4_8_retry_or_alternate_model_authorization_decision`; roadmap blocked count is 4. |
| `PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-approval-package docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07` | PASS | Approval package still validates and records six planned rows with strict authorization supplied. |
| `PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-results docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp` | EXPECTED BLOCK | Status remains `blocked`; blocked status is `incomplete_provider_model_blocked_not_failed`; accepted row count is 0, invalid-run row count is 1, five rows are missing, and `RUN_COMPLETE` is absent. |
| `find docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp -type f \( -name '*.mod' -o -name '*.yaml' -o -name '*.yml' -o -name 'runtime_log.*' \) -print` | PASS | No forbidden `.mod`, YAML/YML, or runtime log artifacts were found in the HBP result root. |
| `PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q` | PASS | 100 focused tests passed. |

## Non-Claims

This result is not a fresh HBP baseline result, not a validation pass, not replay review, not
benchmark completion, not Month 5 completion, not product readiness, not an AI Junior PI win, not
funding readiness, not scientific correctness, and not safe unsupervised autonomy.
