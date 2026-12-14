# CS76 Integrated Benchmark Gap Closure Master Program

Date: 2026-06-30

Status:

```text
CS76_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

## Objective

Close the remaining AI Junior PI benchmark gaps as one integrated program rather than piecemeal fixture work.
CS76 turns the CS70-CS75 evidence into a readiness map, completes non-PR taxonomy coverage where locally safe,
designs held-out and baseline-ladder gates, adds robustness checks, defines a product/controller preflight
without running product runtime, and writes a benchmark readiness report suitable for skeptical proposal readers.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What work remains before the benchmark package can credibly support the proposal's claim that authority moved from prose into enforceable state, gates, wrappers, and tests? |
| baseline/comparator | CS70-CS75 artifacts: PR-01 scorer discipline, CS74 PR-01 surface passes, CS75 BP/PF/RR selected non-PR surface proof slice, existing non-PR contract matrix, heldout protocol templates, and frozen legacy regression gates. |
| primary criterion | Produce a benchmark readiness map whose rows specify exact gap type, executable status, closure artifact, close condition, blocker condition, allowed claim, forbidden claim, and next action; close all locally executable non-runtime gaps selected by the plan; write honest blocker/preflight artifacts for non-executable gaps. |
| veto diagnostics | PR-01 scorer drift; visible seed fixtures mislabeled as held-out; taxonomy closure, mutation survival, or smoke checks promoted beyond local readiness evidence; baseline unfairness or unfrozen comparator budget; product/controller runtime simulated; Claude treated as authority/evidence of readiness; package installs/raw API/model-file/runtime work started without explicit phase approval; unsupported proposal/funding/scientific claims. |
| explanatory diagnostics | Family-by-family readiness rows, score reports, mutation/negative-control results, blocker classification, Claude read-only reviews, final decision table. |
| not concluded | Product capability, benchmark victory, held-out performance until held-out execution exists, raw API performance, funding readiness, implementation readiness, scientific correctness, AI Junior PI product/controller runtime readiness. |
| artifact root | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs76_integrated_benchmark_gap_closure_2026_06_30/` |

## Skeptical Plan Audit

- Wrong baseline: CS76 must use CS75 as selected BP/PF/RR proof-slice evidence only, not as broad benchmark proof.
- Proxy promotion: readiness maps, local fixtures, and smokes can close infrastructure gaps; they do not prove held-out or product capability.
- Missing stop conditions: product runtime, raw API, package installs, model-file/YAML work, paid services, or changed pass/fail criteria require separate explicit approval.
- Unfair comparison: baseline ladder must be a protocol until same-surface same-task execution is actually run.
- Hidden assumption: PR/BP/DG/RS/PF/RR/SI may still be incomplete as an ontology; final report must state this.
- Stale context: CS75 already implemented parametric tooling; CS76 should extend or map it, not rewrite it.
- Environment mismatch: Codex subagent and Claude worker smokes are worker-surface evidence, not product/controller runtime.
- Artifact mismatch: Claude acceptance and polished reports cannot substitute for executable checks or captured outputs.

Audit status:

```text
PASSED_FOR_CLAUDE_READ_ONLY_PLAN_REVIEW_BEFORE_EXECUTION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Preserve CS72 PR-01 scorer | CS74/CS75 gates | Prevents retroactive relabeling | Non-PR expansion weakens old controller token bar | Full benchmark self-tests after every code change | reviewed default |
| Use CS75 parametric scorer as extension base | CS75 passed with BP/PF/RR | Avoids new parallel harness | Overfits to three families | Add DG/RS/SI tests plus old BP/PF/RR tests | hypothesis |
| Readiness map before execution | User asked for goals/gaps | Prevents piecemeal fixture drift | Map becomes paperwork without action | Phase 01 must drive Phase 02-07 rows | reviewed default |
| Held-out package before held-out execution | Current answer keys are visible | Avoids fake held-out claims | Design mistaken for performance | Final report labels held-out execution as pending | reviewed default |
| Product/controller runtime preflight only | No exact product runtime command/path is in scope | Keeps product boundary honest | Runtime simulated as evidence | Phase 06 writes blocker/preflight, no runtime | reviewed default |
| Claude as read-only reviewer | User request and project policy | Catches plan flaws without outsourcing authority | Claude becomes gate authority or executor | Prompts require read-only verdict; Codex patches/executions | reviewed default |
| Freeze baseline comparator contract before execution | Claude R1 review | Prevents convenience baseline drift | Later comparison overfits budget/surface/prompt choices | Phase 04 must define comparator set, tuning budget, allowed evidence, and blocked lanes | reviewed default |
| Local readiness evidence only until held-out/product runs | Claude R1 review | Prevents proxy promotion | Seed/smoke/mutation pass is sold as benchmark victory | Final report has allowed-claim and non-claim ledgers | reviewed default |

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Plan Review And Boundary Freeze | `docs/plans/ai_junior_pi_cs76_phase_00_plan_review_boundary_subplan_2026-06-30.md` | Claude review result and patched plan if needed |
| 01 | Benchmark Readiness Map | `docs/plans/ai_junior_pi_cs76_phase_01_benchmark_readiness_map_subplan_2026-06-30.md` | readiness map and phase result |
| 02 | Complete DG/RS/SI Taxonomy Surface Coverage | `docs/plans/ai_junior_pi_cs76_phase_02_dg_rs_si_taxonomy_surface_subplan_2026-06-30.md` | manifest/tool/test updates, score reports, phase result |
| 03 | Held-Out Variant Design Package | `docs/plans/ai_junior_pi_cs76_phase_03_heldout_variant_design_subplan_2026-06-30.md` | held-out design package and blocker/result |
| 04 | Fair Baseline Ladder Protocol | `docs/plans/ai_junior_pi_cs76_phase_04_baseline_ladder_protocol_subplan_2026-06-30.md` | same-surface baseline protocol and phase result |
| 05 | Robustness And Mutation Controls | `docs/plans/ai_junior_pi_cs76_phase_05_robustness_mutation_controls_subplan_2026-06-30.md` | robustness fixtures/tests or design result |
| 06 | Product Controller Runtime Preflight | `docs/plans/ai_junior_pi_cs76_phase_06_product_controller_preflight_subplan_2026-06-30.md` | product preflight/blocker certificate |
| 07 | Proposal Evidence Synthesis And Final Handoff | `docs/plans/ai_junior_pi_cs76_phase_07_proposal_evidence_synthesis_subplan_2026-06-30.md` | readiness report, final result, visible stop handoff |

## Claude Policy

Claude is read-only reviewer only. Claude may review the master plan, material subplans, material repairs, and
final claim boundary. Claude cannot authorize product runtime, raw API execution, package installs, model-file
work, funding/product/scientific claims, or changing pass/fail criteria.

## Anticipated Approval Boundaries

Already approved or locally safe:

- local file edits under the repository;
- local Python checks and unit tests;
- local Python execution in the current repository using existing dependencies only;
- bounded Codex subagent surface smokes with no tools/context/file edits;
- bounded Claude Code review/spot-check through `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`.

Separate approval still required if a later phase would need:

- product/controller runtime execution;
- raw model/API paid-service runs beyond the approved worker wrappers;
- package/environment installs;
- network retrieval beyond Claude worker review;
- model-file/YAML authoring or runtime logs;
- destructive git/filesystem actions;
- publication, funding, product capability, or scientific claims.

## Forbidden Claims

Do not claim product capability, benchmark victory, held-out performance before held-out execution, raw API
performance, funding readiness, implementation readiness, scientific correctness, AI Junior PI product/runtime
readiness, complete ontology coverage, or proposal/funding strength. Do not use Claude agreement as evidence of
scientific, operational, product, or benchmark readiness.

## R1 Claude Review Repairs

Claude Round 01 returned `VERDICT: REVISE`. CS76 was patched to require:

- Phase 01 row-level close/blocker conditions and exact artifact paths;
- frozen comparator set, tuning budget, allowed evidence, and blocked-lane semantics before baseline execution;
- local-readiness-only interpretation for taxonomy closure, local smokes, and mutation controls;
- explicit stop/failure rules for Phase 02, Phase 05, and Phase 07;
- held-out blinding rules separating visible-fixture-derived design from future frozen evaluation materials;
- exact CS75-certified artifact anchoring and unverified-assumption labels;
- concrete local environment/disallowed-action boundaries;
- final allowed-claim and non-claim ledgers;
- a rule that Claude agreement is review evidence only, not scientific or operational readiness evidence.
