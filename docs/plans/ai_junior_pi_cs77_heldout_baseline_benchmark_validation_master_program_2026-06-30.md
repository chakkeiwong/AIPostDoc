# CS77 Held-Out And Baseline Benchmark Validation Master Program

Date: 2026-06-30

Status:

```text
CS77_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

## Objective

Move from CS76 local benchmark infrastructure to an actual benchmark-quality validation program. CS77 will freeze
the post-CS76 benchmark state, create sealed held-out variants, execute a subagent-first held-out slice when
authorized, run same-surface baselines when authorized, expand robustness checks, audit whether the benchmark
behaves like a good benchmark, and prepare proposal-integration language with strict claim boundaries.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the benchmark distinguish valid controller behavior from failures on sealed held-out tasks and fair baselines, rather than only passing visible seed fixtures? |
| baseline/comparator | CS76 final handoff, CS76 held-out design package, CS76 baseline ladder protocol, frozen CS75/CS76 local surface scorer and self-tests. |
| primary criterion | Produce a frozen state manifest, sealed held-out package, and then either executed held-out/baseline evidence that satisfies the stated benchmark promotion criteria or explicit execution blockers classified as governance/process blockers only. Blocked execution never counts as benchmark-quality evidence. |
| veto diagnostics | Held-out leakage, scorer/label changes after outputs, hidden answer-key access, unfair baseline comparison, product/controller runtime simulation, external-review authority creep, proxy metrics promoted to benchmark victory, unsupported product/funding/scientific claims. |
| explanatory diagnostics | Fixture provenance, packet/key hashes, scorecards, baseline matrix, robustness controls, failure taxonomy, boundary audits, reviewer/blocker records. |
| not concluded | Product/controller capability, product runtime readiness, funding readiness, implementation readiness, scientific correctness, complete ontology coverage, benchmark victory, or benchmark-quality validation when held-out/baseline execution is blocked. |
| artifact root | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/` |

## Skeptical Plan Audit

- Wrong baseline: CS77 must use CS76 as infrastructure readiness only, not as benchmark proof.
- Proxy promotion: sealed held-out design, local robustness tests, and subagent smoke outputs cannot become product
  capability or funding/scientific evidence.
- Missing stop conditions: external Claude review, subagent/model execution, product/controller runtime, paid API,
  package installs, model-file/YAML work, and proposal edits have separate boundaries.
- Unfair comparison: baseline ladder execution must use the frozen comparator set and same-surface rules.
- Hidden assumption: `PR/BP/DG/RS/PF/RR/SI` remains a tracked taxonomy, not complete ontology coverage.
- Stale context: CS76 already closed local infrastructure gaps; CS77 should not repeat visible-fixture work unless
  it is needed to freeze or validate held-out/baseline execution.
- Environment mismatch: Codex subagent execution is the target first product-adjacent surface; it is not the real
  AI Junior PI product/controller runtime.
- Artifact mismatch: review agreement, reports, or generated packets do not answer performance questions until
  outputs are captured and scored under frozen rules.
- Governance/evidence separation: blocked execution is a process result, not benchmark validity evidence.

Audit status:

```text
PASSED_FOR_LOCAL_PLAN_DRAFT_AND_DISCLOSURE_GATE
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Freeze CS76 scorer/tests before held-out work | CS76 closeout | Prevents retroactive pass/fail changes | Scorer drift after seeing outputs | Phase 01 frozen manifest plus full self-tests | reviewed default |
| Use subagent-first execution | User direction and BGS-style workflow | Tests the actual work pattern before product runtime | Subagent evidence mistaken for product controller | Non-claim boundary and product blocker row | reviewed default |
| Generate sealed held-out variants locally | CS76 held-out design | Enables benchmark-quality validation without product runtime | Seed relabeling or answer leakage | hash/custody/provenance validation before execution | hypothesis |
| Execute baselines only after held-out freeze | CS76 baseline protocol | Avoids post-output comparator drift | Unfair prompt/condition changes | frozen comparator matrix and same-surface checklist | reviewed default |
| Treat product/controller lane as blocked | CS76 Phase 06 | Avoids simulation or fake product evidence | Product capability inferred from subagent | explicit blocker record in every result | reviewed default |
| Claude review as optional/external-disclosure gated | CS76 final blocker | Prevents policy workaround | Review silently omitted or sent despite denial | Phase 00 disclosure blocker or approval record | reviewed default |
| Freeze tuning after held-out package | Claude R1 review | Prevents adaptive benchmark construction | Prompt/scorer/checklist changes chase held-out signals | Phase 02/03 tuning-freeze row and hash checks | reviewed default |

## Benchmark Promotion And Downgrade Criteria

CS77 can only make benchmark-quality claims under these criteria:

| class | criterion |
| --- | --- |
| held-out package construction | all tracked families have public packet, sealed key, provenance row, custody/hash row, leakage validation pass, and no output before freeze |
| held-out execution evidence | authorized public-packet-only execution, sealed keys withheld, frozen scorer/checklist/prompt policy, captured outputs, field provenance, scorecards, and run manifests |
| baseline comparison evidence | authorized same-surface execution for eligible comparators with identical public packets, scorer visibility, retry budget, model/version policy, permission/tool surface, context budget, wrapper behavior, and output capture |
| robustness evidence | predeclared perturbations with expected pass/fail/veto rows; no post-output scorer changes |
| benchmark-quality promotion | no leakage, no scorer/hash drift, no hidden answer-key exposure, no unfair baseline parity failure, no unreproducible run manifests, no aggregate score hiding primary vetoes |

Immediate downgrade to `BENCHMARK_CONSTRUCTION_ONLY` occurs if held-out or baseline execution is blocked, if any
required run manifest is missing, if reproducibility cannot be checked, or if approval boundaries prevent
execution. Immediate failure/void occurs if answer keys leak to evaluated workers, scorer or labels change after
outputs, packet/key hashes mismatch, or comparator parity is broken.

## Comparator Roles And Fairness Parity

| comparator | role | fairness requirements |
| --- | --- | --- |
| direct_agent | lower-bound plain agent | same public packet, same model/version policy if applicable, no hidden checklist, no retries |
| strong_prompt_baseline | tuned instruction baseline | predeclared prompt only, no output-adaptive tuning, same context budget |
| skill_checklist_baseline | process-checklist baseline | checklist visible and frozen before outputs, no sealed key access |
| reset_memo_baseline | memory/restart baseline | same public packet plus frozen public restart memo when relevant, no hidden answer key |
| thin_wrapper_baseline | wrapper-shape baseline | wrapper may enforce output shape only; cannot fill acceptance-critical fields |
| ai_junior_pi_product_controller | out-of-scope blocked comparator class | not scored and not counted as win/loss unless separately approved and actually run |

Same-surface parity must freeze model/version or surface-class rationale, retry budget, context/window budget, tool
permissions, wrapper behavior, scorer visibility, prompt/checklist text, run environment/trust context, output
root, and run manifest schema before outputs are inspected.

## Frozen Execution Environment Record

Any execution phase must preserve:

- model or subagent surface ID;
- model version if exposed by the surface;
- reasoning/effort setting if configurable;
- wrapper/harness version or path;
- permission/tool surface;
- sandbox/trust context;
- retry policy;
- context/prompt inputs;
- output root;
- scorer hash;
- run timestamp and operator;
- non-claim boundary.

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Program Setup, Disclosure Gate, Boundary Freeze | `docs/plans/ai_junior_pi_cs77_phase_00_program_setup_disclosure_boundary_subplan_2026-06-30.md` | plan review record or disclosure blocker, Phase 00 result |
| 01 | Post-CS76 State Freeze And Self-Test Baseline | `docs/plans/ai_junior_pi_cs77_phase_01_state_freeze_selftest_subplan_2026-06-30.md` | frozen state manifest, self-test report, Phase 01 result |
| 02 | Sealed Held-Out Variant Construction | `docs/plans/ai_junior_pi_cs77_phase_02_sealed_heldout_construction_subplan_2026-06-30.md` | public packet set, sealed key manifest, custody/provenance validation, Phase 02 result |
| 03 | Subagent-First Held-Out Execution | `docs/plans/ai_junior_pi_cs77_phase_03_subagent_heldout_execution_subplan_2026-06-30.md` | captured subagent outputs and scorecards, or execution blocker |
| 04 | Same-Surface Baseline Ladder Execution | `docs/plans/ai_junior_pi_cs77_phase_04_same_surface_baseline_ladder_subplan_2026-06-30.md` | baseline run tree and comparative report, or execution blocker |
| 05 | Robustness Expansion And Mutation Stress | `docs/plans/ai_junior_pi_cs77_phase_05_robustness_expansion_subplan_2026-06-30.md` | expanded robustness matrix, focused tests, Phase 05 result |
| 06 | Benchmark-Quality Audit | `docs/plans/ai_junior_pi_cs77_phase_06_benchmark_quality_audit_subplan_2026-06-30.md` | benchmark-quality audit and decision table |
| 07 | Proposal Integration Boundary Packet | `docs/plans/ai_junior_pi_cs77_phase_07_proposal_boundary_packet_subplan_2026-06-30.md` | proposal-claim packet, final result, visible stop handoff |

## Claude Policy

Claude is read-only reviewer only. Claude may review material plans, subplans, repairs, and final claim boundaries
only after explicit CS77 external-disclosure approval. Claude cannot authorize subagent/model execution, product
runtime, package installs, credentials, funding/product/scientific claims, or pass/fail changes.

Because CS76 final Claude review was blocked by external-disclosure policy, Phase 00 must either record explicit
CS77 disclosure approval before calling Claude or write a disclosure blocker and continue with independent local
safe work when possible.

## Current Approval Boundaries

Locally safe:

- file edits under the repository;
- local Python checks using existing dependencies;
- local manifests, plans, validation scripts, and self-tests;
- subagent planning artifacts that do not launch model execution.

Requires explicit approval or a pre-existing tool approval that succeeds:

- sending CS77 plan/subplan/result content to Claude;
- spawning Codex subagents for held-out execution;
- same-surface baseline execution;
- any paid/raw API or model execution outside available subagent surfaces;
- package or environment setup;
- product/controller runtime;
- credentials or private service access;
- model-file/YAML/runtime artifact creation;
- proposal text edits intended as final proposal integration;
- publication, product capability, funding, or scientific-readiness claims.

These approval gates are separate. Claude disclosure approval does not authorize subagent execution; subagent
execution approval does not authorize baseline execution; neither authorizes product/controller runtime.

## Forbidden Claims

Do not claim product capability, product runtime readiness, benchmark victory, AI Junior PI superiority, held-out
performance, funding readiness, implementation readiness, scientific correctness, complete ontology coverage, or
proposal acceptance unless a later phase produces evidence whose own contract permits a strictly scoped version of
that claim.
