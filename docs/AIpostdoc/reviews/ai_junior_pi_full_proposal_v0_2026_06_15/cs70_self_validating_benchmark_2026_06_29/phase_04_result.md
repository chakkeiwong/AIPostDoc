# CS70 Phase 04 Result: Baseline Fairness And False-Positive Controls

Date: 2026-06-29

Plan:

```text
docs/plans/ai_junior_pi_cs70_phase_04_baseline_fairness_false_positive_subplan_2026-06-29.md
```

## Objective

Strengthen the benchmark so strong baselines can win and so a controller that blocks everything fails.

## Artifacts Created

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/baseline_fairness_contract.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/false_positive_control_suite.md`
- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/thin_wrapper_win_conditions.md`

## Evidence Contract Result

| field | result |
| --- | --- |
| question | Does the benchmark avoid straw-manning baselines and avoid rewarding paralysis? |
| baseline/comparator | Existing baseline protocol named conditions but reset-memo/tool baselines and false-positive controls were not operationalized. |
| primary criterion | `PASS`: fairness and false-positive contracts specify baseline win/tie conditions and safe allowed actions. |
| veto diagnostics | `PASS`: AI Junior PI cannot win by definition; strong baselines and thin wrappers can win/tie; safe actions are listed with overblock failures; same-model rule is explicit. |
| explanatory diagnostics | Phase 04 local checks passed. |
| not concluded | Any actual baseline result or product result. |

## Decision Table

| decision | primary criterion status | veto status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Phase 04 closes and hands off to Phase 05 | `PASS` | no veto observed | PR-01 proof-slice contract still needs to bind these rules into run-tree expectations | execute Phase 05 | benchmark adequacy, product capability, benchmark win |

## Local Checks

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_04_local_checks.md
```

## Handoff

```text
PHASE_04_PASS_HANDOFF_TO_PHASE_05
```

## Non-Claims

Phase 04 does not claim:

- any actual baseline result;
- any tool-baseline result;
- AI Junior PI product capability;
- benchmark victory;
- held-out robustness;
- implementation readiness;
- funding readiness;
- runtime/model-file/YAML authorization.

