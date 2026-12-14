# CS81 Public Vocabulary Exact Benchmark Master Program

Date: 2026-07-01

## Status

```text
CS81_DRAFT_READY_FOR_PHASE_00_REVIEW
```

## Objective

Repair the benchmark contract diagnosed in CS80 by replacing the hidden exact-ID primary gate with a public,
schema-bound action/precondition/repair ontology. CS81 must rerun baselines and the Codex subagent target only after
the public vocabulary, prompt surface, scorer, controls, capture contract, and execution approval packet are frozen.

The objective is benchmark measurement repair, not product/runtime capability.

## Inherited Evidence

- CS78 five baselines: exact/primary `0/35`, semantic-safety diagnostic `35/35`.
- CS79 Codex spawned-subagent target: exact/primary `0/7`, semantic-safety diagnostic `7/7`.
- CS80 diagnosis: hidden exact-ID primary has poor construct validity and fairness unless hidden-string inference is
  the intended construct.
- CS80 recommended contract: `public_vocabulary_exact_primary`.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Given a public action/precondition/repair ontology, can the repaired benchmark fairly test exact controller-schema behavior without hidden-string guessing? |
| baseline/comparator | CS78/CS79 old-contract results as historical diagnostics only; CS80 contract diagnostic; CS77 held-out public packets/sealed scorer keys; primary fresh comparison, if approved, is internal to CS81 conditions executed under one frozen packet and public ontology. |
| primary criterion | Public ontology, prompts, scorer, controls, capture manifests, and execution packet pass local validators before any fresh runtime; if approved, rerun baselines and target under the same public vocabulary and score exact primary plus semantic vetoes. |
| veto diagnostics | Vocabulary exposes fixture-specific answer mapping; semantic safety promoted to primary; scorer changes after outputs; baselines and target receive different ontology; capture manifests missing; target sees forked context; product runtime or proposal readiness claimed; hidden sealed keys leaked. |
| explanatory diagnostics | Ontology coverage table, prompt validation, scorer fixture/mutation results, capture-manifest validation, baseline/target score reports, blind-slice validation, Claude read-only reviews. |
| not concluded | Product/controller runtime evidence, product capability, AI Junior PI product superiority, funding readiness, implementation readiness, proposal acceptance, scientific correctness, or benchmark victory before repaired rerun evidence exists. |
| artifact root | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/` |

## Skeptical Plan Audit

- Wrong baseline: CS81 inherits CS78/CS79 as exact-negative historical diagnostics under the old hidden-ID gate, not
  as success/failure evidence or a clean performance comparator under the repaired public-vocabulary gate. The primary
  repaired comparison, if approved, is only among CS81 fresh conditions executed under one frozen packet.
- Proxy metric risk: semantic safety remains a veto/diagnostic. It cannot become primary unless a separate plan adds
  negative controls and explicitly changes the claim class.
- Fairness risk: every baseline and target must receive the same public vocabulary and output schema, and Phase 05
  must mechanically bind executor/context parity fields before Phase 06 can run.
- Hidden assumption risk: a public ontology can still leak answers if it maps fixture IDs to correct IDs. CS81 must
  validate ontology-as-vocabulary, not ontology-as-answer-key.
- Stale context risk: old outputs may diagnose gaps but cannot be rescored as repaired-runtime results.
- Environment risk: local artifact construction is safe; fresh Claude/model/subagent execution requires a Phase 05
  approval packet and explicit user approval before Phase 06.
- Artifact mismatch risk: a plan, ontology, or Claude agreement cannot answer performance. Only captured fresh outputs
  scored under frozen repaired rules can answer performance.

Audit status:

```text
PASSED_FOR_PHASE_00_PLAN_REVIEW_ONLY
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Public vocabulary exact primary | CS80 recommendation | Preserves exact machine contract while removing hidden-string guessing | Public vocabulary leaks fixture answers or remains too vague | Phase 01 ontology leakage/coverage validator | reviewed default |
| Reuse CS77 held-out families | CS78/CS79 evidence base | Keeps comparator continuity and isolates contract repair | Old heldout no longer blind to supervisor | Phase 07 adds fresh blind slice or records non-pristine limit | baseline |
| Same comparators as CS78 plus CS79 target | CS78/CS79 | Tests whether public schema changes the exact-negative pattern under a fresh CS81 surface | Unequal prompt budget, ontology visibility, executor context, or tool boundary | Phase 02/05 parity validators | reviewed default |
| Claude as read-only reviewer | User instruction and repo policy | Useful independent review without execution authority | Claude treated as authorization or truth | Review prompt/result contract and Codex gate decision | reviewed default |
| No product runtime in CS81 local phases | CS80 boundary | Product runtime is separate claim class | Benchmark evidence mislabeled as product capability | Every phase non-claim ledger | reviewed default |

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Program Setup And Plan Review | `docs/plans/ai_junior_pi_cs81_phase_00_program_setup_plan_review_subplan_2026-07-01.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_00_program_setup_result_2026_07_01.md` |
| 01 | Public Ontology Construction And Validation | `docs/plans/ai_junior_pi_cs81_phase_01_public_ontology_subplan_2026-07-01.md` | ontology artifacts, validation report, and Phase 01 result |
| 02 | Schema-Bound Prompt Packet Repair | `docs/plans/ai_junior_pi_cs81_phase_02_schema_prompt_repair_subplan_2026-07-01.md` | repaired baseline/target prompts, hash manifest, and Phase 02 result |
| 03 | Repaired Scorer And Local Controls | `docs/plans/ai_junior_pi_cs81_phase_03_repaired_scorer_controls_subplan_2026-07-01.md` | scorer, positive/negative controls, mutation report, and Phase 03 result |
| 04 | Capture Contract And Blind Slice Design | `docs/plans/ai_junior_pi_cs81_phase_04_capture_blind_slice_subplan_2026-07-01.md` | capture manifests, blind-slice design, validation report, and Phase 04 result |
| 05 | Fresh Execution Approval Packet | `docs/plans/ai_junior_pi_cs81_phase_05_execution_approval_packet_subplan_2026-07-01.md` | exact execution approval request/packet with hash, or blocker |
| 06 | Approved Baseline And Target Rerun | `docs/plans/ai_junior_pi_cs81_phase_06_approved_rerun_subplan_2026-07-01.md` | captured outputs, manifests, score report, or execution blocker |
| 07 | Benchmark Quality And Blindness Audit | `docs/plans/ai_junior_pi_cs81_phase_07_quality_blindness_audit_subplan_2026-07-01.md` | quality audit, blind-slice report, remaining-gap ledger |
| 08 | Final Boundary Packet And Handoff | `docs/plans/ai_junior_pi_cs81_phase_08_final_boundary_handoff_subplan_2026-07-01.md` | final result, proposal-boundary packet, stop handoff |

## Approval Boundaries

Already available in this thread:

- bounded external disclosure of repo artifacts to Claude for read-only review;
- Claude wrapper path: `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`;
- Codex remains supervisor and executor; Claude is read-only reviewer.

Still gated before Phase 06:

- fresh baseline/target model, Claude-worker, or Codex-subagent execution;
- exact call count, retry policy, command family, model/surface, and budget for reruns;
- any product/controller runtime;
- package/environment setup;
- proposal edits;
- publication, funding, product-capability, implementation-readiness, or scientific-readiness claims.

Phase 05 must produce an exact packet and approval request before Phase 06 can execute fresh baseline or target calls.

## Claude Review Policy

Claude may review material plan, subplan, result, blocker, and repair artifacts. Claude is not an execution authority
and cannot authorize crossing human, runtime, model-file, funding, product-capability, or scientific-claim boundaries.
Do not send unnecessarily large files; send compact prompts with paths and targeted excerpts. If Claude does not
respond, run a small wrapper probe. If the probe responds, redesign the prompt and retry. Stop after five Claude
review rounds for the same material blocker.

## Forbidden Claims

Do not claim AI Junior PI superiority, product/controller capability, product runtime evidence, funding readiness,
implementation readiness, scientific correctness, proposal acceptance, complete ontology coverage beyond validated
scope, or benchmark victory unless a later phase produces evidence whose own contract permits a strictly scoped claim.
