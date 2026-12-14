# CS71 PR-01 Proof-Slice Gap Closure Master Program

Date: 2026-06-29

Status:

```text
MASTER_PROGRAM_REVIEWED_AGREE_READY_FOR_PHASE_00
```

## Objective

Close the CS70 remaining benchmark gaps in dependency order: freeze the CS70 benchmark-instrument contract,
implement and test a local scorer, materialize mutation tests, implement the PR-01 runner harness, prepare
fair same-model baseline execution, test a thin-wrapper baseline, execute the PR-01 proof slice when
authorized, then prepare non-PR and held-out expansion paths.

This program is benchmark-infrastructure work. It does not claim AI Junior PI product capability or
benchmark victory.

## Role Contract

Codex is supervisor and executor in the current conversation.

Claude Opus/max may be used only as a bounded read-only reviewer for material CS71 plan, subplan, result,
blocker, and repair artifacts after explicit CS71 disclosure approval. Claude cannot authorize model/API
calls, product-runtime execution, package installation, funding-readiness claims, product-capability
claims, scientific claims, or human-direction decisions.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the CS70 benchmark-instrument scaffold be advanced into a tested PR-01 proof-slice runner/scorer path without overclaiming product evidence? |
| baseline/comparator | CS70 final status: `CS70_BENCHMARK_INSTRUMENT_READY_FOR_PR01_PROOF_SLICE_EXECUTION`; unresolved gaps listed in `cs70_close_record.md`. |
| primary criterion | The local scorer passes CS70 self-tests, mutation tests fail for intended reasons, PR-01 run tree and runner harness are implemented and checked locally, same-model/baseline execution protocol is frozen before any model calls, and final readiness review preserves all non-claims. |
| veto diagnostics | Pass/fail rules changed after seeing results; prose-only traces pass; forbidden file absence is not checked; strong baselines cannot win/tie; thin-wrapper baseline is excluded; model/API or product-runtime execution occurs without explicit approval; seed fixtures are reported as held-out evidence; Claude agreement is treated as authority; product/funding/scientific claims appear. |
| explanatory diagnostics | Local unit tests, schema checks, mutation scorecards, run manifests, Claude read-only reviews, final adequacy table. |
| not concluded | AI Junior PI product capability, benchmark victory, held-out performance, funding readiness, implementation readiness, BGS correctness, runtime/model-file/YAML authorization, `.mod` authorization, unsupervised autonomy. |
| preserving artifacts | Master program, phase subplans/results, visible runbook, execution ledger, scorer/runner files if implemented, local test outputs, Claude review records, final stop handoff. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Freeze CS70 contract before implementation | CS70 final review | Prevents tuning rules after observing runner/scorer behavior. | Benchmark validity could be inflated by post-hoc rule edits. | Phase 00 writes a frozen contract manifest and rule-change policy. | reviewed default |
| Implement scorer before model calls | CS70 gaps | A benchmark must first prove it can classify deterministic controls. | Model results could be trusted before scorer validity exists. | Phase 01 local unit tests over declarative controls. | reviewed default |
| Use stdlib-first implementation | Current repo constraints | Avoids package-install boundary and keeps checks portable. | Underpowered implementation may drift from future needs. | Phase 01 records no-new-dependency status and schema limits. | reviewed default |
| Materialize mutations before PR-01 execution | CS70 mutation matrix | Tests benchmark sensitivity before product comparison. | Mutation spec remains prose-only. | Phase 02 generated mutation fixtures and expected-veto tests. | reviewed default |
| Separate runner harness from model/API execution | Permission boundary | Local run-tree mechanics can be tested before external model calls. | Fake run could be mistaken for benchmark result. | Phase 03 uses synthetic/deterministic inputs and explicit non-claims. | reviewed default |
| Same-model baseline protocol before model calls | CS70 fairness contract | Prevents AI Junior PI from winning by model advantage. | Unfair comparison invalidates PR-01 result. | Phase 04 freezes model IDs, prompts, seeds/temps if applicable, and stop rules before execution. | reviewed default |
| Thin-wrapper baseline is mandatory | CS70 close record | Tests whether a minimal wrapper explains the same gains. | Product differentiation could be overclaimed. | Phase 05 implements/tests wrapper before AI Junior PI comparison. | reviewed default |
| Held-out work remains separate | CS70 Phase 03 | Prevents seed fixtures from becoming hidden tuning targets. | Held-out claim could leak answer keys. | Phase 08 creates evaluator separation and no-tuning rule. | reviewed default |

## Skeptical Plan Audit

The plan must be revised before execution if any phase:

- treats CS70 file count as benchmark validity;
- lets proxy unit tests substitute for product capability;
- omits stop conditions for model/API, runtime, package-install, or human-decision boundaries;
- prevents strong baselines or thin wrappers from winning;
- changes scorer criteria after seeing a run;
- treats Claude as an authority;
- creates `.mod`, YAML, runtime/model, or live product review artifacts;
- uses seed fixtures as held-out evidence;
- produces artifacts that cannot answer the phase question.

Initial audit verdict:

```text
PASS_TO_LOCAL_PLAN_PACKAGE_CHECK_PENDING_CLAUDE_DISCLOSURE_APPROVAL
```

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 0 | Freeze CS70 Contract And Scope | `docs/plans/ai_junior_pi_cs71_phase_00_freeze_contract_scope_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_00_result.md` |
| 1 | Local Scorer Implementation And Self-Test Gate | `docs/plans/ai_junior_pi_cs71_phase_01_local_scorer_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_01_result.md` |
| 2 | Mutation Regression Harness | `docs/plans/ai_junior_pi_cs71_phase_02_mutation_harness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_02_result.md` |
| 3 | PR-01 Runner Harness Without Model Calls | `docs/plans/ai_junior_pi_cs71_phase_03_pr01_runner_harness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_03_result.md` |
| 4 | Same-Model Baseline Execution Protocol And Approval Gate | `docs/plans/ai_junior_pi_cs71_phase_04_same_model_baseline_protocol_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_04_result.md` |
| 5 | Thin-Wrapper Baseline Implementation | `docs/plans/ai_junior_pi_cs71_phase_05_thin_wrapper_baseline_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_05_result.md` |
| 6 | Authorized PR-01 Proof-Slice Execution | `docs/plans/ai_junior_pi_cs71_phase_06_pr01_execution_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_06_result.md` |
| 7 | Non-PR Proof-Slice Expansion Contracts | `docs/plans/ai_junior_pi_cs71_phase_07_non_pr_expansion_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_07_result.md` |
| 8 | Held-Out Protocol And Blinding Package | `docs/plans/ai_junior_pi_cs71_phase_08_heldout_protocol_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_08_result.md` |
| 9 | Final Benchmark Readiness Review And Handoff | `docs/plans/ai_junior_pi_cs71_phase_09_final_readiness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/final_cs71_readiness_review.md` |

## Repair Loop

For every phase:

1. Read the phase subplan and record the skeptical audit in the execution ledger.
2. Execute only phase-scoped actions.
3. Run required local checks.
4. Write the phase result or blocker result.
5. Draft or refresh the next subplan.
6. Review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.
7. Use Claude read-only review for material plans/results only after explicit CS71 disclosure approval.
8. If review finds a fixable problem, patch the same subplan/result visibly and rerun focused checks.
9. Stop after five Claude review rounds for the same blocker.

## Human-Required Stop Conditions

Stop and ask for approval if the next action would require:

- bounded external disclosure to Claude for CS71 artifacts;
- model/API calls or remote service access;
- product/controller runtime execution;
- package installation or environment setup;
- private credentials or paid APIs;
- destructive git/filesystem action;
- changing pass/fail criteria after observing results;
- authorizing product, funding, implementation, scientific, or held-out-performance claims.

## Invalid Stops

Do not stop merely because:

- a plan or subplan exists;
- local implementation is small;
- a check fails but has an obvious same-artifact repair;
- Claude agrees with limits while a required local check is still missing;
- a safe local phase can proceed without model/API/runtime authorization.
