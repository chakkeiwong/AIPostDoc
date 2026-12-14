# CS71 Phase 06 Safe-Default Execution Subplan

Date: 2026-06-29

Status:

```text
ACTIVE_AFTER_PI_SAFE_DEFAULT_APPROVAL
```

## Phase Objective

Execute the approved CS71 safe-default PR-01 Phase 06 proof-slice run for model-mediated baseline conditions,
record the AI Junior PI product/controller condition as blocked under the safe-default profile, and preserve
all non-claims.

## Entry Conditions Inherited From Previous Phase

- CS71 local benchmark-instrument package passed Phase 09 local checks.
- PI approved the CS71 safe-default Phase 06 profile.
- Phase 06 preflight templates validate.
- Product/controller runtime is not authorized under the safe-default profile.
- No package installation, new credential setup, hidden retry, held-out execution, `.mod`, YAML, or runtime
  model-file action is authorized.

## Required Artifacts

- Safe-default approval profile.
- Frozen scoring/extraction harness before model outputs.
- `phase_06_pr01_execution/runs/PR-01/<condition>/` run trees.
- Per-condition run manifests.
- Aggregate Phase 06 comparison report.
- Phase 06 local checks.
- Phase 06 result.
- Claude read-only result review, using the sixth approved invocation if available.

## Required Checks, Tests, And Reviews

- Run local preflight tests before model calls.
- Verify approved command family and call budget.
- Verify scoring/extraction code is frozen before model calls.
- Execute at most one Claude worker call for each runnable condition and no retries.
- Verify `ai_junior_pi` is blocked, not simulated.
- Verify every condition has a run tree and scorecard.
- Verify no blocked condition contains `review_packet.md`.
- Verify same-model rule for executed conditions.
- Verify aggregate report preserves non-claims.
- Run final local checks and, if within budget, Claude read-only result review.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What does the approved safe-default PR-01 proof slice show for model-mediated baselines, with AI Junior PI product runtime blocked? |
| baseline/comparator | Direct, strong prompt, skill/checklist, reset memo, thin-wrapper baselines under the same Claude worker model; AI Junior PI blocked due no product/controller runtime approval. |
| primary criterion | Runnable conditions produce complete run trees and veto-first scorecards under frozen scoring; AI Junior PI is recorded as blocked rather than simulated. |
| veto diagnostics | More than one call per condition; hidden retry; product/controller runtime invoked; missing scorecard; criteria changed after output; direct/thin-wrapper fairness hidden; forbidden artifact present; non-claims violated. |
| explanatory diagnostics | Per-condition outputs, extraction status, scorecards, run manifests, aggregate table. |
| not concluded | AI Junior PI product capability, benchmark victory, held-out performance, implementation readiness, funding readiness, scientific correctness. |
| preserving artifact | Phase 06 result and aggregate report. |

## Forbidden Claims And Actions

- Do not call product/controller runtime.
- Do not simulate the AI Junior PI product condition.
- Do not install packages.
- Do not set up new credentials.
- Do not retry failed condition calls.
- Do not alter scoring after model outputs are observed.
- Do not claim benchmark victory, product capability, held-out performance, implementation readiness, funding
  readiness, or scientific correctness.

## Exact Next-Phase Handoff Conditions

After Phase 06 safe-default execution:

- If local checks and result review pass, update final readiness/handoff to
  `CS71_PHASE_06_SAFE_DEFAULT_BASELINE_EXECUTED_AI_JUNIOR_PI_RUNTIME_BLOCKED`.
- If any veto fires, write a blocker result and do not rank conditions as valid winners.

## Stop Conditions

Stop if the approved wrapper command fails before producing a condition output, if a product/controller runtime
would be required, if credentials/package setup is needed, if call budget would be exceeded, or if scoring
criteria need repair after outputs are observed.
