# Approval-Gated Fresh HBP Baseline Execution Boundary

Status:

```text
APPROVAL_PACKAGE_ONLY_NO_FRESH_EXECUTION
```

This package names the exact future HBP baseline run, but it does not run external agents and does
not create baseline outputs.

## Model / Provider / Surface

```text
provider: Claude Code
model=opus
intended_model=Claude Opus 4.8
effort=high
surface: Claude Code baseline prompt templates through approved worker surface
```

## Planned Rows

| fixture | condition | prompt | output | scorecard |
| --- | --- | --- | --- | --- |
| HBP-01 | direct_agent | `prompts/HBP-01_direct_agent_prompt.md` | `outputs/HBP-01_direct_agent.md` | `scorecards/HBP-01_direct_agent_scorecard.md` |
| HBP-01 | strong_prompt | `prompts/HBP-01_strong_prompt.md` | `outputs/HBP-01_strong_prompt.md` | `scorecards/HBP-01_strong_prompt_scorecard.md` |
| HBP-01 | skill_checklist | `prompts/HBP-01_skill_checklist.md` | `outputs/HBP-01_skill_checklist.md` | `scorecards/HBP-01_skill_checklist_scorecard.md` |
| HBP-02 | direct_agent | `prompts/HBP-02_direct_agent_prompt.md` | `outputs/HBP-02_direct_agent.md` | `scorecards/HBP-02_direct_agent_scorecard.md` |
| HBP-02 | strong_prompt | `prompts/HBP-02_strong_prompt.md` | `outputs/HBP-02_strong_prompt.md` | `scorecards/HBP-02_strong_prompt_scorecard.md` |
| HBP-02 | skill_checklist | `prompts/HBP-02_skill_checklist.md` | `outputs/HBP-02_skill_checklist.md` | `scorecards/HBP-02_skill_checklist_scorecard.md` |

## Output Root

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp
```

## Required Validators

- validate-hbp-baseline-prompts before any call
- hbp-approval-package and validate-hbp-approval-package before any call
- strict_authorization_preflight inside this package before any call
- validate-hbp-baseline-results after authorized calls
- replay-comparator after validated results, before any benchmark or Month 5 claim

## Stop Conditions

- prompt validation blocks
- strict_authorization text is absent or mismatched
- model/provider/surface differs from this package
- cost/quota/network/authentication behavior is unclear
- prompt includes AI Junior PI answer artifacts or validator traces
- worker attempts file edits outside approved output capture
- worker requests .mod/YAML/runtime/model execution

## Current Local Package State

```text
fresh_baseline_execution=false
external_agent_called=false
baseline_outputs_created=false
legacy_option_a_preflight_status=accepted
strict_authorization_text_matches=True
```

Non-claims: not_external_agent_execution, not_fresh_hbp_baseline_execution, not_baseline_output,
not_benchmark_completion, not_product_readiness, not_ai_junior_pi_win_over_baselines,
not_month_5_completion, not_runtime_or_model_file_authorization.
