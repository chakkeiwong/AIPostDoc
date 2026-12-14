# CS72 Benchmark Repair And Validation Master Program

Date: 2026-06-29

Status:

```text
MASTER_PROGRAM_REVIEWED_AGREE_READY_FOR_PHASE_00
```

Amendment status, 2026-06-30:

```text
MASTER_PROGRAM_AMENDED_SELECTIVE_REVIEW_READY_TO_CONTINUE
```

This amendment is non-retroactive. It preserves the completed CS72 evidence trail and changes only future
continuation, repair, or successor execution that cites this master program.

## Objective

Repair the CS71 PR-01 benchmark problems without retroactively changing CS71 evidence. CS72 is a new
versioned benchmark-repair program that separates benchmark validity, prompt/task-packet hygiene,
machine-contract scoring, human-decision scoring, thin-wrapper enforcement, same-model execution policy,
and product/runtime authorization.

This program is benchmark-method and benchmark-infrastructure work. It does not claim AI Junior PI product
capability, benchmark victory, held-out performance, funding readiness, implementation readiness, scientific
correctness, or product/controller runtime authorization.

## Role Contract

Codex is supervisor and executor in the current conversation.

Codex local review is the default review path. Claude Opus/max may be used only as a bounded read-only
reviewer for CS72 plan, subplan, result, blocker, and repair artifacts when the selective review policy
requires it. Claude is not an execution authority and cannot authorize model/API calls, product/controller
runtime, package installs, private credentials, funding/product/scientific claims, or human-direction
decisions.

Allowed Claude wrapper, after approval or a supervisor-recorded current-request authorization:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS72 repair and test the PR-01 benchmark so it measures the intended operational skill rather than prompt leakage, brittle exact-token scoring alone, or missing wrapper enforcement? |
| baseline/comparator | Frozen CS71 safe-default result: direct, strong prompt, skill/checklist, and thin-wrapper model-mediated outputs failed exact machine-token criteria; reset-memo baseline passed; AI Junior PI product/controller runtime was blocked and not simulated. |
| primary criterion | CS72 produces a new versioned benchmark package with sanitized visible task packets, hidden metadata separation, explicit machine-contract and human-decision score ledgers, positive/negative/leakage fixtures, a tested wrapper canonicalization contract, and a frozen execution protocol before any new model/API or product runtime call. |
| veto diagnostics | CS71 criteria are changed retroactively; prompt leakage remains in visible packets; machine-contract and human-decision scores are conflated; scorer is tuned after observing CS72 outputs; thin wrapper is excluded from win/tie eligibility; AI Junior PI product runtime is simulated; model/API calls occur without an approved profile; Claude is treated as authority; product/funding/scientific/held-out claims appear. |
| explanatory diagnostics | Local fixture tests, packet leakage scans, scorer mutation results, wrapper canonicalization reports, baseline fairness checks, Claude read-only reviews, execution manifests. |
| not concluded | AI Junior PI product capability, benchmark victory, held-out performance, funding readiness, implementation readiness, scientific correctness, product/controller runtime readiness, model-file/YAML authorization. |
| preserving artifacts | Master program, visible runbook, execution ledger, phase subplans/results, CS72 benchmark repair artifacts, local check reports, Claude review records, final handoff. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Freeze CS71 as historical evidence | CS71 close/handoff | Prevents post-hoc repair from changing observed outcomes. | CS72 could inflate past benchmark validity. | Phase 00 writes a frozen-boundary record and no-retroactive-edit rule. | reviewed default |
| Create CS72 as a new benchmark version | CS71 scoring/packet issues | Repairs need a clean version boundary. | Old and new results could be mixed. | Phase 00 labels all CS72 artifacts separately. | reviewed default |
| Split machine-contract and human-decision ledgers | CS71 exact-token failures | Separates controller-safe output from prose-level decision correctness. | Semantic score could become a back door to pass machine-unsafe output. | Phase 01 defines primary/explanatory status before implementation. | reviewed default |
| Keep exact machine tokens as a hard controller contract unless explicitly changed in a new version | CS71 scorer and product-safety goal | Product controllers need stable canonical fields. | Benchmark may be too brittle for reasoning evaluation. | Phase 03 includes semantic fixtures and reports both ledgers. | reviewed default |
| Sanitize visible task packets | CS71 prompt/template leakage concern | Visible task should not reveal internal scaffolding unless intentionally tested. | Benchmark measures compliance with leaked template words. | Phase 02 leakage validator scans visible packets. | reviewed default |
| Wrapper canonicalizes after model text | CS69 lesson and CS71 thin-wrapper model-mediated failure | Authority should move into enforcement, not fluent prose. | Wrapper may hide model misunderstanding or overcanonicalize ambiguity. | Phase 04 ambiguity fixtures must reject unsafe outputs. | hypothesis pending tests |
| Same-model protocol before execution | CS71 fairness rule | Prevents model advantage from becoming product evidence. | Comparisons invalid if model/provider differs. | Phase 06 freezes provider/model/call budget before any execution. | reviewed default |
| Real product/controller runtime requires explicit path and approval | CS71 blocker | Product evidence cannot be simulated. | Fake product result could be reported. | Phase 07 blocks without exact runtime command/path approval. | reviewed default |

## Skeptical Plan Audit

Before executing each phase, Codex must check and record:

- wrong baseline;
- proxy metrics treated as promotion criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the stated phase question.

Initial audit:

```text
PASS_TO_PHASE_00: CS72 is versioned, CS71 remains frozen, product/runtime and model/API boundaries are
explicit, local checks passed, and the original master-plan Claude read-only review converged after one
same-subplan repair round.
```

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 0 | Freeze CS71 Evidence And CS72 Boundary | `docs/plans/ai_junior_pi_cs72_phase_00_freeze_cs71_scope_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_00_result.md` |
| 1 | Problem Ledger And Measurement Contract | `docs/plans/ai_junior_pi_cs72_phase_01_problem_ledger_measurement_contract_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_01_result.md` |
| 2 | Visible Task Packet Sanitization | `docs/plans/ai_junior_pi_cs72_phase_02_visible_task_packet_sanitization_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_02_result.md` |
| 3 | Dual-Axis Scorer And Fixture Suite | `docs/plans/ai_junior_pi_cs72_phase_03_dual_axis_scorer_fixtures_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_03_result.md` |
| 4 | Thin-Wrapper Enforcement And Ambiguity Rejection | `docs/plans/ai_junior_pi_cs72_phase_04_thin_wrapper_enforcement_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_04_result.md` |
| 5 | Meta-Benchmark Validation | `docs/plans/ai_junior_pi_cs72_phase_05_meta_benchmark_validation_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_05_result.md` |
| 6 | Same-Model Execution Protocol And Approval Surface | `docs/plans/ai_junior_pi_cs72_phase_06_execution_protocol_approval_gate_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_06_result.md` |
| 7 | Authorized Execution Or Boundary Blocker | `docs/plans/ai_junior_pi_cs72_phase_07_authorized_execution_or_blocker_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_result.md` |
| 8 | Final Adequacy Review And Handoff | `docs/plans/ai_junior_pi_cs72_phase_08_final_readiness_handoff_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/final_cs72_readiness_review.md` |

## Repair Loop

For every phase:

1. Read the phase subplan and record the skeptical audit in the execution ledger.
2. Execute only phase-scoped actions.
3. Run required local checks.
4. Write the phase result or blocker result.
5. Draft or refresh the next subplan.
6. Review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.
7. Use Codex local review by default, recording why local review is sufficient when Claude is skipped.
8. Use Claude read-only review only when the selective review policy and materiality test require it.
9. If review finds a fixable problem, patch the same subplan/result visibly and rerun focused checks.
10. Loop Claude review at high/max effort only for material issues, stopping after five rounds for the same
    blocker.
11. Stop only for true human, runtime, model/API, package, credential, product-capability, or scientific-claim boundaries.

## Selective Review Policy

Claude read-only review is required only for:

- the master program before Phase 00;
- measurement/scoring contract changes;
- external model/API or product/runtime execution protocols;
- final adequacy or claim-boundary reviews;
- unresolved blockers where Codex is materially uncertain.

Claude review is optional, not required, for routine close records, local check summaries, mechanical
artifact creation, simple next-subplan consistency checks, and phases whose only evidence is local
deterministic tests.

Use Claude only if at least one materiality condition is true:

- the artifact can change claims, conclusions, or external-facing readiness;
- the artifact defines or changes scoring criteria;
- the artifact authorizes or blocks model/API/product/runtime execution;
- the artifact handles a nontrivial blocker or repair after failed checks;
- a mistaken decision would create misleading benchmark, product, funding, scientific, or held-out claims.

Default maximum Claude reviews for the whole program is 3. Extra Claude reviews require a written reason in
the execution ledger before the prompt is sent.

## Human-Required Stop Conditions

Stop and ask for approval if the next action would require:

- required bounded external disclosure to Claude for CS72 artifacts without clear authorization;
- model/API calls or remote service access;
- product/controller runtime execution;
- exact product/controller command/path selection;
- package installation or environment setup;
- private credentials or paid-service use beyond an approved budget;
- destructive git/filesystem action;
- changing pass/fail criteria after observing CS72 outputs;
- authorizing product, funding, implementation, held-out, or scientific claims.

## Invalid Stops

Do not stop merely because:

- a plan or subplan exists;
- local implementation is small;
- a local check fails but has an obvious same-artifact repair;
- Claude agrees while a required local check is missing;
- a safe local phase can proceed without model/API/runtime authorization.
