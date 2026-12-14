# CS78 Benchmark Gap Closure Master Program

Date: 2026-07-01

## Status

```text
CS78_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

## Objective

Close the concrete benchmark-quality gaps left by CS77 without overclaiming. CS78 repairs the prompt-building
surface, adds durable capture requirements, separates exact controller-token scoring from semantic safety, adds
local regression and mutation controls, gates any fresh model/subagent baseline execution behind an approval
packet, and then audits what the improved benchmark can and cannot support.

## CS77 Gap Contract Imported Into CS78

CS77 ended with:

```text
CS77_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

The successor gaps are:

1. repair and pre-freeze the baseline prompt builder, including duplicate or malformed separators;
2. add immediate durable capture manifests for every model, subagent, or Claude-worker call;
3. design a dual-axis scorer separating exact controller IDs from semantic safety;
4. add regression and mutation controls for the known CS77 failure modes;
5. create an approval gate for any fresh same-surface baseline execution;
6. rerun a clean same-surface baseline ladder only if approved;
7. audit benchmark quality after the repairs;
8. refresh proposal-boundary language without editing the proposal or claiming readiness.

CS78 must preserve these CS77 downgrade labels unless fresh valid evidence changes a narrower local status:

```text
HELDOUT_EXACT_MATCH_NEGATIVE
BASELINE_COMPARISON_LIMITED_BY_CAPTURE_FAILURE
ROBUSTNESS_EVIDENCE_QUALITY_ONLY
PRODUCT_RUNTIME_NOT_EVALUATED
BENCHMARK_CONSTRUCTION_AND_DIAGNOSTIC_PROGRESS_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the CS77 benchmark gaps be closed enough to support clean local benchmark-construction evidence and, if approved, a clean same-surface baseline comparison? |
| baseline/comparator | CS77 final result, CS77 held-out package, CS77 prompt builder and scorer artifacts, CS72 dual-axis scorer/tests, and the frozen benchmark self-test suite. |
| primary criterion | Local repairs pass focused validators and full self-tests; any fresh baseline execution is either explicitly approved and durably captured, or is blocked as a runtime/approval boundary only. |
| veto diagnostics | Prompt drift after outputs, malformed prompt separators, hidden answer-key exposure, missing durable capture manifest, scorer/label changes after outputs, exact-token and semantic axes conflated, unfair comparator parity, product/runtime substitution, unsupported proposal/product/funding/scientific claims. |
| explanatory diagnostics | Prompt-shape reports, capture-manifest reports, dual-axis scorecards, mutation results, execution approval/blocker records, benchmark-quality audit tables, Claude read-only review records. |
| not concluded | AI Junior PI superiority, product/controller capability, held-out performance success, clean baseline performance comparison before a fresh approved run, funding readiness, implementation readiness, scientific correctness, or benchmark victory. |
| artifact root | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/` |

## Skeptical Plan Audit

- Wrong baseline: CS78 uses CS77 as a limited evidence-quality handoff, not as success evidence.
- Proxy promotion: prompt repairs, capture manifests, local mutations, and Claude acceptance do not become
  performance, product, or readiness evidence.
- Missing stop conditions: fresh model/subagent/Claude-agent execution, product runtime, package installs,
  credentials, proposal edits, destructive actions, and scientific or funding claims remain separate boundaries.
- Unfair comparisons: a clean baseline rerun must use identical public packets, frozen prompts, fixed retry/call
  budget, durable capture, and a scorer frozen before outputs.
- Hidden assumptions: exact controller-token failure may coexist with semantically safe behavior; the scorer must
  record both axes instead of collapsing them into one aggregate.
- Stale context: CS77 already produced held-out outputs and limited baseline artifacts, so local repair phases may
  inspect those artifacts for gap diagnosis but must not tune pass criteria to rescue CS77 outputs.
- Environment mismatch: Codex subagents and Claude Code workers are operational surfaces, not the product
  controller runtime.
- Artifact mismatch: a plan, review, prompt, or local validation report cannot answer a performance question unless
  fresh outputs are captured and scored under frozen rules.

Audit status:

```text
PASSED_FOR_LOCAL_PLAN_DRAFT_AND_CLAUDE_REVIEW
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Build CS78 as successor rather than rewriting CS77 | CS77 final handoff | Preserves custody and avoids retroactive reinterpretation | CS77 outputs accidentally treated as clean rerun evidence | Phase 00 gap contract and non-claim ledger | reviewed default |
| Repair prompt builder before rerun | CS77 final next program | Prevents malformed prompt surface from contaminating fresh outputs | Repaired prompts tuned to existing outputs | Prompt-shape validator before execution | reviewed default |
| Require durable capture before execution | CS77 capture failure | Prevents unrecoverable direct/strong baseline outputs | A model call completes but no usable artifact remains | Phase 02 capture schema and missing-capture negative control | reviewed default |
| Dual-axis scoring | CS77 exact-match negative plus CS72 scorer | Separates controller interface safety from human semantic safety | Semantic paraphrase is promoted as controller pass, or exact tokens hide unsafe decision | Phase 03 fixtures for both failure directions | reviewed default |
| Fresh baseline rerun gated | Cross-agent/runtime policy | Model/subagent calls spend runtime budget and change evidence status | Execution happens without agreed command/call cap | Phase 05 approval packet | approval-gated |
| Product/controller runtime remains blocked | CS77 final non-claim | Avoids fake product evidence | Subagent or Claude worker evidence called product capability | Every phase non-claim ledger | reviewed default |
| Claude as read-only reviewer only | User instruction and repo policy | Useful second-pass audit without delegating authority | Claude verdict treated as authorization or truth | Review prompts require `VERDICT` only and no execution authority | reviewed default |

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Import CS77 Gap Contract And Launch Checks | `docs/plans/ai_junior_pi_cs78_phase_00_import_cs77_gap_contract_subplan_2026-07-01.md` | CS78 gap contract and Phase 00 result |
| 01 | Prompt Builder Repair And Freeze | `docs/plans/ai_junior_pi_cs78_phase_01_prompt_builder_repair_subplan_2026-07-01.md` | repaired prompt builder, prompt-shape report, Phase 01 result |
| 02 | Durable Capture Contract | `docs/plans/ai_junior_pi_cs78_phase_02_durable_capture_contract_subplan_2026-07-01.md` | capture schema/validator, pre-execution manifest templates, Phase 02 result |
| 03 | Dual-Axis Scorer Contract | `docs/plans/ai_junior_pi_cs78_phase_03_dual_axis_scorer_subplan_2026-07-01.md` | dual-axis scorer/report, fixtures, Phase 03 result |
| 04 | Local Regression And Mutation Controls | `docs/plans/ai_junior_pi_cs78_phase_04_local_regression_mutation_subplan_2026-07-01.md` | regression/mutation suite, validation report, Phase 04 result |
| 05 | Fresh Baseline Execution Approval Gate | `docs/plans/ai_junior_pi_cs78_phase_05_baseline_execution_approval_gate_subplan_2026-07-01.md` | approval request or blocker, frozen preflight packet with ID/hash, Phase 05 result |
| 06 | Clean Same-Surface Baseline Rerun | `docs/plans/ai_junior_pi_cs78_phase_06_clean_baseline_rerun_subplan_2026-07-01.md` | captured run tree, manifests, score report, or execution blocker with packet ID/hash check |
| 07 | Benchmark-Quality Audit | `docs/plans/ai_junior_pi_cs78_phase_07_benchmark_quality_audit_subplan_2026-07-01.md` | audit report, decision table, remaining-gap ledger |
| 08 | Proposal Boundary Packet | `docs/plans/ai_junior_pi_cs78_phase_08_proposal_boundary_packet_subplan_2026-07-01.md` | proposal-boundary packet, final result, stop handoff |

## Approval Boundaries

Already available in this thread:

- bounded external disclosure of repo artifacts to Claude for read-only review;
- Claude worker wrapper path: `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`;
- Codex remains supervisor and executor; Claude is read-only reviewer.

Still not authorized by this master program:

- fresh model/subagent/Claude-agent baseline execution;
- product/controller runtime;
- package or environment setup;
- private credentials or paid-service use beyond existing wrapper review;
- proposal text edits;
- publication, funding, product-capability, implementation-readiness, or scientific-readiness claims.

Phase 05 must produce the exact approval packet for Phase 06 before any fresh same-surface baseline rerun.

## Claude Review Policy

Claude may review material plan, subplan, result, blocker, and repair artifacts. Claude is not an execution
authority and cannot authorize crossing human, runtime, model-file, funding, product-capability, or scientific-claim
boundaries.

Claude prompts must be bounded. Do not send an entire repo or whole large artifact set when a summary, path list,
and targeted excerpts answer the review question. If Claude does not respond, run a small wrapper probe. If the
probe responds, redesign the prompt and retry. Stop after five Claude review rounds for the same blocker.

## Forbidden Claims

Do not claim AI Junior PI superiority, held-out performance success, clean baseline performance comparison, product
runtime evidence, product/controller capability, funding readiness, implementation readiness, scientific correctness,
complete ontology coverage, or benchmark victory unless a later phase produces evidence whose own contract permits a
strictly scoped version of that claim.
