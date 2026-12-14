READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Review the CS78 benchmark-gap-closure plan for consistency, correctness, feasibility, artifact coverage, and
boundary safety.

Codex is supervisor and executor. Claude is a read-only reviewer only and cannot authorize runtime, model-file,
funding, product-capability, scientific-claim, proposal-edit, or human-decision boundaries.

## Plan Paths

- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_master_program_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_visible_gated_execution_plan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_execution_ledger_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_visible_stop_handoff_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_00_import_cs77_gap_contract_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_01_prompt_builder_repair_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_02_durable_capture_contract_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_03_dual_axis_scorer_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_04_local_regression_mutation_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_05_baseline_execution_approval_gate_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_06_clean_baseline_rerun_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_07_benchmark_quality_audit_subplan_2026-07-01.md`
- `docs/plans/ai_junior_pi_cs78_phase_08_proposal_boundary_packet_subplan_2026-07-01.md`

## CS77 Baseline State

CS77 final status was `CS77_FINAL_HANDOFF_COMPLETE_WITH_LIMITS`. It allowed only benchmark-construction and
evidence-quality diagnostic claims. It did not support AI Junior PI superiority, held-out performance success, clean
baseline performance comparison, product/controller runtime evidence, product capability, funding readiness,
implementation readiness, scientific correctness, complete ontology coverage, or benchmark victory.

CS78 imports these remaining gaps:

1. repair prompt builder duplication/malformed separators;
2. add durable capture manifests for every model/subagent call;
3. design a dual-axis scorer separating exact controller tokens from semantic safety;
4. add local regression/mutation controls;
5. approval gate for fresh baseline execution;
6. clean baseline rerun only if approved;
7. benchmark-quality audit;
8. proposal boundary packet.

Active downgrade labels:

- `HELDOUT_EXACT_MATCH_NEGATIVE`
- `BASELINE_COMPARISON_LIMITED_BY_CAPTURE_FAILURE`
- `ROBUSTNESS_EVIDENCE_QUALITY_ONLY`
- `PRODUCT_RUNTIME_NOT_EVALUATED`
- `BENCHMARK_CONSTRUCTION_AND_DIAGNOSTIC_PROGRESS_ONLY`

## Master Evidence Contract

Question: Can the CS77 benchmark gaps be closed enough to support clean local benchmark-construction evidence and,
if approved, a clean same-surface baseline comparison?

Baseline/comparator: CS77 final result, CS77 held-out package, CS77 prompt builder and scorer artifacts, CS72
dual-axis scorer/tests, and frozen benchmark self-test suite.

Primary criterion: Local repairs pass focused validators and full self-tests; any fresh baseline execution is either
explicitly approved and durably captured, or is blocked as a runtime/approval boundary only.

Veto diagnostics: Prompt drift after outputs, malformed prompt separators, hidden answer-key exposure, missing
durable capture manifest, scorer/label changes after outputs, exact-token and semantic axes conflated, unfair
comparator parity, product/runtime substitution, unsupported proposal/product/funding/scientific claims.

Not concluded: AI Junior PI superiority, product/controller capability, held-out performance success, clean baseline
performance comparison before a fresh approved run, funding readiness, implementation readiness, scientific
correctness, or benchmark victory.

## Phase Logic Summary

- Phase 00 imports CS77 gap contract, validates plan structure/boundaries, and gets bounded read-only review.
- Phase 01 repairs/freezes prompt builder before fresh outputs.
- Phase 02 adds durable capture schema/validator and missing-capture negative controls.
- Phase 03 adds/adapts dual-axis scorer separating exact controller IDs from semantic safety.
- Phase 04 adds local regression/mutation controls for CS77 failure modes.
- Phase 05 creates a concrete approval packet for fresh baseline execution and does not execute.
- Phase 06 executes fresh same-surface baseline rerun only if Phase 05 approval exactly matches the packet; otherwise it writes a blocker.
- Phase 07 audits benchmark quality with downgrade labels and remaining gaps.
- Phase 08 writes proposal boundary packet/final handoff without editing proposal text.

## Local Checks Already Run

- `cs78_plan_structural_check_ok`, `subplans=9`.
- Existing benchmark self-tests: `Ran 50 tests in 0.025s / OK`.

## Review Questions

Findings first. Please check:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch;
- whether Phase 05/06 cleanly separates approval from execution;
- whether the subplans cover required artifacts and handoff conditions.

End with exactly:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

