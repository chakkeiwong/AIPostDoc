# CS71 Phase 05 Subplan: Thin-Wrapper Baseline Implementation

Date: 2026-06-29

Status:

```text
PHASE_05_COMPLETED_PASS_BLOCKED_ON_PHASE_06_MODEL_RUNTIME_APPROVAL
```

## Phase Objective

Implement and locally test a minimal thin-wrapper baseline that can produce equivalent operational evidence
without claiming the full AI Junior PI architecture.

## Entry Conditions Inherited From Previous Phase

- Same-model execution protocol is frozen.
- Thin-wrapper condition is mandatory.
- Local scorer and runner harness exist.
- No model/API execution is authorized by this phase unless separately approved.

## Required Artifacts

- thin-wrapper baseline implementation under benchmark tools
- wrapper local smoke-test output
- `phase_05_local_checks.md`
- `phase_05_result.md`

## Required Checks, Tests, And Reviews

- Verify wrapper includes action canonicalizer, forbidden-artifact absence check, restart loader, side-effect manifest writer, scorecard generator, and packet writer.
- Verify wrapper can tie/win under deterministic synthetic input if it supplies equivalent evidence.
- Verify wrapper does not call external models unless separately approved.
- Verify runner/scorer can process wrapper output.
- Claude read-only review if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a thin wrapper produce the same operational evidence the benchmark would credit to AI Junior PI? |
| baseline/comparator | CS70 `thin_wrapper_win_conditions.md` and Phase 03 runner harness. |
| primary criterion | Thin-wrapper output is scorer-readable and can satisfy PR-01 operational evidence under deterministic smoke inputs. |
| veto diagnostics | Wrapper excluded from win/tie path; wrapper cannot preserve restart or side-effect evidence; wrapper overblocks safe repair; wrapper silently uses stronger model. |
| explanatory diagnostics | Wrapper smoke scorecards and run-tree artifacts. |
| not concluded | Thin-wrapper real model performance, AI Junior PI performance, product differentiation. |
| preserving artifact | Phase 05 result. |

## Forbidden Claims And Actions

- Do not claim thin wrapper beats or loses to AI Junior PI without same-model execution.
- Do not call models unless approved.
- Do not treat wrapper smoke tests as product evidence.
- Do not alter scorer criteria to favor AI Junior PI.

## Exact Next-Phase Handoff Conditions

Advance to Phase 06 only if:

- wrapper passes local smoke checks;
- execution protocol approvals required for model/API or product runtime are either granted or a blocker result is written;
- PR-01 execution subplan names exact authorized commands and boundaries.

## Stop Conditions

Stop if wrapper cannot be implemented without product/runtime/model calls, if it exposes a benchmark fairness
defect, or if Phase 06 needs approvals not yet granted.
