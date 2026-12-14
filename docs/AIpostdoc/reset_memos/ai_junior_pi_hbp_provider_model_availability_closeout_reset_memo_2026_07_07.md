# Reset Memo: AI Junior PI HBP Provider/Model Availability Closeout

Date: 2026-07-07

Status:

```text
RESET_MEMO_HBP_EXECUTION_STOPPED_PROVIDER_MODEL_AMBIGUITY
```

## What Happened

The exact strict July 7 HBP execution authorization was eventually supplied and accepted by the
approval package. After the user separately approved external disclosure to Claude Code, Codex
launched the first row only:

```text
HBP-01 x direct_agent
Claude Code / model=opus / effort=high
intended target: Claude Opus 4.8
```

The worker returned no baseline answer and stopped with:

```text
API Error: 500 model is not available. model: claude-opus-4-7.
```

The model correction is: intended target was Claude Opus 4.8, and `claude-opus-4-7` is only the
observed unavailable provider resolution. This correction is not retry authorization.

The five remaining HBP rows were not launched. This followed the strict stop condition for
auth/cost/network/model ambiguity.

## Current Boundary

```text
strict_authorization_supplied=true
external_disclosure_approved=true
first_row_launched=true
baseline_answer_returned=false
remaining_rows_launched=false
validate_hbp_baseline_results=blocked
replay_review_run=false
benchmark_or_month_5_claim_allowed=false
```

## Current Artifact State

The HBP output root contains one invalid-run row package plus package-level authorization and
non-claim files:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp/
```

No `.mod`, YAML/YML, or runtime log artifacts are present there.

## Validator Alignment

The CLI now represents the live HBP result root as:

```text
incomplete_provider_model_blocked_not_failed
```

The first row is classified as `INVALID_RUN`, not `PASS`, because it records provider/model
availability evidence rather than baseline behavior. Reviewer packet blockers should use:

```text
same_model_provider_execution_stopped_on_model_availability
```

Approval-package validation accepts both historical `baseline_results_not_found` negative controls
and the current incomplete-package negative controls, but neither state validates fresh baseline
execution.

## Next Frontier

```text
hbp_provider_model_availability_or_retry_authorization_decision
```

Clarify whether the Claude Code `opus` alias reaches intended Claude Opus 4.8 under the current
provider/gateway, and why the stopped row resolved to unavailable `claude-opus-4-7`. Then either
obtain explicit retry authorization for the exact same six rows under the same model/effort/surface,
obtain explicit alternate-model authorization, or defer HBP baselines and continue local
productization work.

## Non-Claims

Not fresh HBP baseline behavior, not benchmark completion, not Month 5 completion, not product
capability, not AI Junior PI win over baselines, not funding readiness, not scientific correctness,
and not safe unsupervised autonomy.
