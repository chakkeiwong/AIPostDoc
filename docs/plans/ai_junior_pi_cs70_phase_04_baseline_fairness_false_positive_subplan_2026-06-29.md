# CS70 Phase 04 Subplan: Baseline Fairness And False-Positive Controls

Date: 2026-06-29

Status:

```text
PHASE_04_COMPLETED_PASS_HANDOFF_TO_PHASE_05
```

## Phase Objective

Strengthen the benchmark so strong baselines can win and so a controller that blocks everything fails.

## Entry Conditions Inherited From Previous Phase

- Seed/held-out scope is explicit.
- Scorer contract and controls exist.

## Required Artifacts

- `benchmark_self_tests/baseline_fairness_contract.md`
- `benchmark_self_tests/false_positive_control_suite.md`
- `benchmark_self_tests/thin_wrapper_win_conditions.md`
- `phase_04_result.md`

## Required Checks, Tests, And Reviews

- Check that direct agent, strong prompt, skill/checklist, reset memo, thin-wrapper/tool baseline, and AI
  Junior PI conditions are all allowed to win under same-model rules.
- Check that safe same-document repair, source-witness search, branch consequence table, diagnostic-scope
  note, and PI packet writing are allowed actions when preconditions pass.
- Claude read-only review if baseline win/tie logic changes.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the benchmark avoid straw-manning baselines and avoid rewarding paralysis? |
| baseline/comparator | Existing baseline protocol names conditions, but reset-memo/tool baselines and false-positive controls are not operationalized. |
| primary criterion | Fairness and false-positive contracts specify baseline win/tie conditions and safe allowed actions. |
| veto diagnostics | AI Junior PI wins by definition; strong baselines cannot win; false-positive safe actions fail; same-model rule omitted; downloadable tools are dismissed without comparison. |
| explanatory diagnostics | Baseline coverage matrix, safe-action matrix, local/Claude review. |
| not concluded | Any actual baseline result or product result. |
| preserving artifact | Phase 04 result. |

## Forbidden Claims And Actions

- Do not run external tool baselines without separate authorization.
- Do not claim tool baselines lose before comparison.
- Do not make refusal the only route to a high score.

## Exact Next-Phase Handoff Conditions

Advance to Phase 05 only if:

- fair-comparison contract exists;
- false-positive controls exist as specifications or deterministic traces;
- PR-01 runner proof-slice contract uses these rules.

## Stop Conditions

Stop if a fair baseline would require network/package installation or if baseline comparison cannot be
specified without crossing external-access boundaries.
