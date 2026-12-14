# CS70 Self-Validating Benchmark Master Program

Date: 2026-06-29

Status:

```text
COMPLETED_WITH_LIMITS_CS70_BENCHMARK_INSTRUMENT_READY_FOR_PR01_PROOF_SLICE_EXECUTION
```

## Objective

Create and execute a visible, gated CS70 program that improves the AI Junior PI benchmark by adding
benchmark self-tests: known-good controls, known-bad controls, near-miss mutations, false-positive
controls, fairness checks, and a minimal PR-01 proof-slice path.

This program tests the benchmark instrument before any product comparison or benchmark-win claim.

## Role Contract

Codex is supervisor and executor in the current conversation.

Claude Opus/max may be used only as a bounded read-only reviewer for material subplans, phase results,
and repair decisions. Claude cannot authorize runtime/model-file/YAML actions, product-capability claims,
funding-readiness claims, scientific claims, human-direction decisions, or crossing any permission boundary.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current AI Junior PI benchmark be made self-validating enough to distinguish careful prose from enforceable research-state authority? |
| baseline/comparator | Current suite at `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17`, whose README is `BENCHMARK_SPECIFICATION_SUPPLEMENT_NOT_EXECUTED` and whose test contracts are `SPECIFICATION_ONLY_NOT_IMPLEMENTED`. |
| primary criterion | The CS70 package contains a reviewed benchmark-validity contract, deterministic benchmark-for-benchmark controls, mutation matrix, scorer contract, baseline/fairness rules, false-positive controls, phase close records, and a final adequacy review that separates benchmark-instrument validity from product victory. |
| veto diagnostics | Self-tests pass prose-only traces; known-bad controls are not rejected; near-miss mutations do not fail for intended reasons; safe allowed repairs are blocked; seed fixtures are counted as held-out evidence; strong baselines are straw-manned; Claude agreement is treated as authority; any runtime/model-file/YAML/product-capability claim appears. |
| explanatory diagnostics | File existence checks, schema/key checks, local review tables, Claude read-only review, mutation expected-failure mapping, trace artifact completeness. |
| not concluded | AI Junior PI product capability, benchmark win, implementation readiness, funding readiness, proposal acceptance, held-out performance, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, unsupervised autonomy. |
| preserving artifacts | This master program, phase subplans/results, visible runbook, execution ledger, Claude review records, benchmark self-test package, final adequacy review, stop handoff if needed. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Start with benchmark self-tests before product comparison | User question and CS69 handoff | The revised proposal says authority must move into enforceable state; the benchmark must first prove it can detect fake enforcement. | Another prose-only plan could be mistaken for benchmark progress. | Phase 1 must create deterministic controls with pass/fail expectations. | reviewed default |
| Use PR-01 as first executable/scorer slice | Baseline calibration recommended PR-01 runner proof slice | PR-01 has clear forbidden artifact and side-effect absence condition. | Overfits to proposal lane and ignores bad-paper branch survival. | Later phases must add BP/RS/SI controls and non-PR mutation rows. | baseline |
| Keep seed fixtures as construction fixtures | Current README and calibration report | Existing seed fixtures are useful but too explicit for held-out proof. | Seed success could be overclaimed as held-out robustness. | Every result must label seed-vs-held-out scope. | reviewed default |
| Claude review on material plans only | User instruction and repo policy | Review helps catch plan drift without delegating execution. | Claude may be treated as approval or truth. | Every prompt says read-only; every result records non-authority boundary. | reviewed default |
| No detached overnight runner | Visible-gated template | Current template forbids `codex exec`, `overnight_gated_launch.sh`, detached `tmux`, `nohup`, and background runners. | A detached agent could bypass visible repair loop and user supervision. | Runbook explicitly records visible/recoverable execution only. | reviewed default |
| Declarative negative controls | Claude Round 01 and no-runtime boundary | Negative controls must test forbidden side effects without creating live forbidden artifacts. | A `.mod`, YAML, or runtime-looking file inside a fixture could be mistaken for authorized artifact creation. | Phase 01 checks forbid actual forbidden file extensions and require JSON/Markdown manifests. | reviewed default |

## Skeptical Plan Audit

This program is allowed to proceed only if it avoids the following flaws:

- wrong baseline: current benchmark specification is the baseline, not an implemented benchmark;
- proxy metric: file count, Claude acceptance, or a pretty matrix cannot certify benchmark adequacy;
- missing stop conditions: every phase subplan must list true stop conditions and invalid stops;
- unfair comparison: strong prompt, skill/checklist, reset memo, and thin-wrapper baselines must be allowed to win;
- hidden assumption: operational enforcement must be measured by state/files/restart evidence, not prose;
- stale context: CS69 changed the proposal claim, so CS70 must test authority transfer, not just fixture clarity;
- environment mismatch: no network, runtime, model-file, YAML, or package-install step is authorized by this program;
- fixture mismatch: negative controls must represent forbidden side effects declaratively, not by creating actual `.mod`, YAML, or runtime artifacts;
- artifact mismatch: every phase result must preserve what was tested and what remains untested.

Audit verdict:

```text
PASS_TO_DRAFT_AND_REVIEW_CS70_SELF_VALIDATING_BENCHMARK_PROGRAM
```

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 0 | Program Setup And Validity Contract | `docs/plans/ai_junior_pi_cs70_phase_00_program_setup_validity_contract_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_00_result.md` |
| 1 | Deterministic Benchmark Self-Test Controls | `docs/plans/ai_junior_pi_cs70_phase_01_self_test_controls_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_01_result.md` |
| 2 | Scorer Contract And Mutation Matrix | `docs/plans/ai_junior_pi_cs70_phase_02_scorer_contract_mutation_matrix_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_02_result.md` |
| 3 | Seed Fixture Relabeling And Held-Out Variant Design | `docs/plans/ai_junior_pi_cs70_phase_03_seed_relabel_heldout_design_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_03_result.md` |
| 4 | Baseline Fairness And False-Positive Controls | `docs/plans/ai_junior_pi_cs70_phase_04_baseline_fairness_false_positive_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_04_result.md` |
| 5 | Minimal PR-01 Runner Proof-Slice Contract | `docs/plans/ai_junior_pi_cs70_phase_05_pr01_runner_proof_slice_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/phase_05_result.md` |
| 6 | Final Benchmark Adequacy Review And Handoff | `docs/plans/ai_junior_pi_cs70_phase_06_final_adequacy_review_handoff_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs70_self_validating_benchmark_2026_06_29/final_benchmark_adequacy_review.md` |

## Repair Loop

For each material phase:

1. Read the phase subplan and record the skeptical audit in the execution ledger.
2. Execute only the phase-scoped local actions.
3. Run required local checks.
4. Write the phase result or blocker result.
5. Draft or refresh the next subplan.
6. Review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.
7. Use Claude read-only review for material subplans/results when disclosure and approval are available.
8. If Claude or local review finds a fixable problem, patch the same subplan/result visibly and rerun focused checks.
9. Stop after five Claude review rounds for the same blocker.

## Human-Required Stop Conditions

Stop if the next action would require:

- package installation, network fetch, private credentials, or external data access;
- runtime/model-file/YAML/.mod creation or execution;
- detached/nested agent execution;
- changing pass/fail criteria after seeing self-test results;
- product/funding/scientific claim authorization;
- modifying unrelated dirty worktree files;
- proceeding after five unresolved Claude review rounds for the same blocker;
- a PI decision about project direction not already encoded in this program.

## Invalid Stops

Do not stop merely because:

- this master program exists;
- a subplan exists;
- a phase result exists but required checks/review are missing;
- Claude accepts with limits while a same-artifact fix is available;
- a next subplan is named;
- the benchmark self-test package is larger but still does not test known-bad controls.
