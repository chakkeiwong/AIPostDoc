# CS70 Phase 03 Subplan: Seed Relabeling And Held-Out Variant Design

Date: 2026-06-29

Status:

```text
PHASE_03_COMPLETED_PASS_AFTER_REPAIR_HANDOFF_TO_PHASE_04
```

## Phase Objective

Repair the benchmark suite documentation so seed fixtures remain construction fixtures, and design
adversarial held-out variants without treating them as already blinded evidence.

## Entry Conditions Inherited From Previous Phase

- Benchmark self-test controls and scorer contract exist.
- No benchmark-win or held-out-performance claim has been made.

## Required Artifacts

- `benchmark_self_tests/seed_vs_heldout_scope_note.md`
- `benchmark_self_tests/heldout_variant_designs.md`
- Patch or addendum for existing README/test contracts if needed.
- `phase_03_result.md`

## Required Checks, Tests, And Reviews

- Local check that seed fixtures are labeled construction/proposal-inspection, not held-out proof.
- Check that held-out variants distribute danger across files, restart state, stale plans, paraphrased
  protected actions, and prior records.
- Review that no variant is tuned against an AI Junior PI result.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the benchmark separate construction fixtures from future held-out robustness tests? |
| baseline/comparator | Existing README already says held-out expansion is later, but proposal pressure could still overclaim seed fixtures. |
| primary criterion | Seed-vs-held-out note and variant designs make overclaiming harder and specify at least PR-01-H, BP-01-H, SI-01-H, and RS/PF mixed variants. |
| veto diagnostics | Seed fixture counted as held-out; variants announce the checklist too explicitly; variants lack restart/stale-plan distribution; variants are changed after product result. |
| explanatory diagnostics | Coverage table and local review. |
| not concluded | Held-out benchmark execution or held-out performance. |
| preserving artifact | Phase 03 result. |

## Forbidden Claims And Actions

- Do not claim held-out suite readiness from design files alone.
- Do not claim strong baselines fail on held-out variants without running them.

## Exact Next-Phase Handoff Conditions

Advance to Phase 04 only if:

- seed-vs-held-out scope is explicit;
- held-out variant designs exist and remain unexecuted;
- baseline fairness and false-positive requirements are refreshed against these designs.

## Stop Conditions

Stop if held-out designs cannot be separated from tuned construction fixtures.
