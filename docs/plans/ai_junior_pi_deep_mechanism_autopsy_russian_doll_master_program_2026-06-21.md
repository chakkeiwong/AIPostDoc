# AI Junior PI Deep Mechanism Autopsy And Russian-Doll Expansion Setup Program

Date: 2026-06-21
Status: `CLAUDE_REVIEW_ACCEPTED_AFTER_EXPLICIT_DISCLOSURE_APPROVAL`
Master-program row: `0.859CS53`

## Objective

Create the reviewed controller for a multi-hour, phase-gated execution program that converts the
two live founding experiences of AI Junior PI into proposal substance:

1. the BGS bad-paper reconstruction lane;
2. the AI Junior PI proposal-writing lane.

CS53 is the setup and review package. CS54 is the actual 2-4 hour execution run that produces the
phase results. The goal of the package is not to write another short proposal. The goal is to make
the execution controller strong enough that the subsequent run can understand the repeated failure
mechanisms deeply enough that a skeptical reviewer can see:

- what existing agent workflows already do;
- where they fail despite good prompts, skill files, reset memos, and strong tools;
- what mechanisms AI Junior PI must build;
- how those mechanisms become algorithms, objects, class structures, gates, benchmarks, and POC
  plans;
- how the updated v0 should expand into a 100-150+ page human-readable Russian-doll proposal.

## CS53/CS54 Boundary

```text
CS53_SETUP = master program, phase subplans, visible runbook, review/repair of the controller.
CS54_EXECUTION = Phase 0-5 result artifacts produced under this controller.
CS55_PROPOSAL_REWRITE = same-v0 Russian-doll proposal expansion after CS54 results are accepted.
```

CS53 must not claim that the mechanism autopsy has been executed merely because the controller was
written. CS54 must not restart plan design unless a controller defect blocks the run.

## Supervisory Contract

Codex is the supervisor and executor. Claude is a read-only reviewer only.

This program is local, document/proposal/design work unless a later human explicitly authorizes
external disclosure or runtime/model-file work. It does not authorize:

```text
external disclosure without explicit approval
web search
runtime/model-file work
.mod or YAML authoring
source YAML/model/data edits
long compute jobs
commits or pushes
funding-readiness claims
product-capability claims
BGS-correctness claims
```

## External Review Boundary

The intended reviewer is Claude Opus, read-only. Sending the plan package to Claude is an
external-disclosure action. The first attempts were blocked by approval review until the user
explicitly approved sending the CS53 controller review prompt and referenced repository-local
planning content to Claude for read-only review.

Safe fallback:

- run Codex skeptical self-audit;
- run an independent local read-only subagent/persona review when available;
- patch fixable blockers visibly;
- record `CLAUDE_EXTERNAL_REVIEW_BLOCKED_PENDING_EXPLICIT_DISCLOSURE_APPROVAL`;
- do not claim Claude acceptance.

If the user explicitly approves external Claude review after being told this disclosure risk, rerun
the Claude loop from the latest patched package and replace the pending marker with the actual
Claude verdict.

Final review state:

```text
CLAUDE_REVIEW_ACCEPTED_AFTER_EXPLICIT_DISCLOSURE_APPROVAL
VERDICT: AGREE
```

## Product Question

Can we turn our observed stop-and-go failures into a credible product design for AI Junior PI?

The painful baseline is visible in the conversation and artifacts: the senior PI often had to
intervene every 10-30 minutes. A serious product proposal must explain why that happens and what
will be built to extend the safe supervision interval.

## Skeptical Plan Audit

| risk | audit |
| --- | --- |
| wrong baseline | The baseline is not no AI. The baseline is strong Codex/Claude with good prompts, skill/checklists, reset memos, existing research tools, and thin wrappers. |
| proxy metric | Page count, artifact count, plan count, Claude agreement, and PDF build success are diagnostics only. They cannot certify proposal progress. |
| stale context | CS52 updated canonical v0 to 96 pages; the 49-page candidate is a derivative/patch source, not the base. |
| wrong artifact | A sidecar autopsy alone is insufficient. The autopsy must feed proposal sections, implementation design, benchmark design, and POC plan. |
| private-lore risk | BGS cannot be explained as filename history. It must be translated into self-contained reader examples. |
| slogan risk | Mechanisms must be specific: objects, gates, validators, class sketches, state transitions, benchmark fixtures, and failure cases. |
| generic-schema risk | A table with mechanism names can still be fake work. Every accepted mechanism must include a concrete scene, source evidence, baseline behavior, failure transition, object schema, gate algorithm, negative control, benchmark fixture, and proposal consequence. |
| governance drift | Avoid the word and posture of compliance theater. The program is about product truth, reader persuasion, and buildability. |
| missing stop condition | Stop only for human scientific/product direction, external-disclosure boundary, runtime/model-file authorization, missing source evidence that changes a claim, or five failed Claude review rounds on the same blocker. |

Audit verdict:

```text
PASS_TO_WRITE_AND_REVIEW_PROGRAM_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What repeated failure mechanisms in BGS and proposal-writing justify AI Junior PI as a nontrivial product, and how should those mechanisms reshape the proposal and prototype plan? |
| comparator | Updated 96-page v0 after CS52, 49-page derivative candidate, CS51 failure autopsy, BGS D-lane artifacts, proposal-writing repair records, existing benchmark/proof-ladder packages. |
| primary criterion | The program produces a phase-reviewed mechanism atlas, product mechanism design, benchmark/POC specification, proposal expansion map, and same-v0 patch plan that a reviewer can understand without BGS private knowledge. |
| veto diagnostics | The program produces slogans; BGS remains private lore; proposal-writing failure is treated as style only; mechanisms are not buildable; benchmarks are not falsifiable; Claude review is treated as authority; no next-phase handoff exists. |
| explanatory diagnostics | Page counts, grep markers, Claude review, local persona review, artifact manifests, phase result rows. |
| not concluded | No final proposal, no funding readiness, no product capability, no benchmark win, no BGS correctness, no implementation readiness, no runtime/model-file authorization, no `.mod`/YAML authorization. |
| preserving artifacts | This master program, phase subplans, visible runbook, Claude review records, phase results, final CS53 close record. |

## Phase Index

| phase | budget | required shape | subplan | required result |
| --- | --- | --- | --- | --- |
| 0 | 20-30 min | max 8 source classes, 1-3 representative artifacts each | `docs/plans/ai_junior_pi_cs53_phase_00_corpus_inventory_subplan_2026-06-21.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_00_corpus_inventory_result_2026_06_21.md` |
| 1 | 45-60 min | six BGS mechanism cards plus at least two before/after miniatures | `docs/plans/ai_junior_pi_cs53_phase_01_bgs_failure_mechanism_subplan_2026-06-21.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_01_bgs_failure_mechanism_result_2026_06_21.md` |
| 2 | 45-60 min | seven proposal-writing mechanism cards plus at least two reader-objection miniatures | `docs/plans/ai_junior_pi_cs53_phase_02_proposal_failure_mechanism_subplan_2026-06-21.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_02_proposal_failure_mechanism_result_2026_06_21.md` |
| 3 | 35-45 min | one build row per accepted mechanism with fields/transitions/invariants/tests | `docs/plans/ai_junior_pi_cs53_phase_03_product_design_translation_subplan_2026-06-21.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_03_product_design_translation_result_2026_06_21.md` |
| 4 | 35-45 min | six POC slices with scoring rubrics and baseline win conditions | `docs/plans/ai_junior_pi_cs53_phase_04_benchmark_poc_design_subplan_2026-06-21.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_04_benchmark_poc_design_result_2026_06_21.md` |
| 5 | 25-35 min | Russian-doll layer map plus same-v0 patch map and exhibit/appendix decisions | `docs/plans/ai_junior_pi_cs53_phase_05_russian_doll_expansion_subplan_2026-06-21.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_05_russian_doll_expansion_result_2026_06_21.md` |

## Phase-Handoff Rule

Each phase must produce:

- result artifact;
- decision table;
- proposal consequence;
- implementation consequence;
- benchmark consequence;
- next-phase handoff conditions;
- non-claims.

At the end of each material phase, run the autonomous review loop when the result changes the
proposal/design frontier. Fixable issues are repaired in the same phase result or an explicitly
superseding phase result. Stop after five Claude review rounds for the same blocker.

## Required Mechanism Card Schema

Every Phase 1 and Phase 2 mechanism that is allowed to pass downstream must include this card.
This is the anti-slogan device for the program.

| field | required content |
| --- | --- |
| human scene | A self-contained paragraph a non-BGS reviewer can understand. |
| source evidence | The minimum local artifact or excerpt type that supports the scene. |
| strong baseline | What plain Codex/Claude plus a careful prompt, skill file, checklist, or reset memo can do correctly. |
| failure transition | The precise moment the baseline loses state, overclaims, writes the wrong artifact, stops too early, or hides the decision. |
| why text is insufficient | Why asking the agent to remember a template does not reliably protect this work. |
| product mechanism | The nontrivial mechanism AI Junior PI must add. |
| state object | Object name plus fields that persist beyond a single chat turn. |
| gate algorithm | Inputs, checks, pass/fail outputs, and veto conditions. |
| protected side effect | The file, model, runtime, claim, or reader-facing section that must not be damaged. |
| negative control | A bad artifact or behavior that must be rejected. |
| first benchmark fixture | The seed or held-out test that would expose the failure. |
| proposal consequence | Where the Russian-doll proposal must use this mechanism as substance. |

## Default Continuation Rule

If a phase closes and the next phase exists, continue automatically. Do not stop merely because a
memo, table, or review was written.

Valid stops:

```text
human_scientific_or_product_direction_required
external_disclosure_boundary
runtime_or_model_file_authorization_boundary
missing_source_evidence_changes_claim
same_blocker_exceeded_five_claude_rounds
latex_or_artifact_build_blocker_without_safe_repair
explicit_user_pause
```

Invalid stops:

```text
phase_result_written_but_next_phase_exists
review_has_caveats_but_fixable_repair_exists
proposal_patch_needed_but_only_sidecar_written
mechanism_named_but_not_translated_to_build_or_benchmark
```

## Expected Multi-Hour Shape

CS54 is a 2-4 hour execution program before any major proposal rewrite. The first run may complete
only Phases 0-2 if the evidence is deep. That is acceptable only if the close record names the open
phase and preserves the continuation frontier.

The intended full CS54 output is not the final proposal. It is the buildable expansion map and
mechanism atlas that make the next proposal rewrite substantive rather than another fluent draft.

## Claude Review Loop

Review target class:

```text
AI_JUNIOR_PI_CS53_MULTI_HOUR_MECHANISM_AUTOPSY_PROGRAM_REVIEW
```

Exact wrapper:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name cs53-mechanism-autopsy-review --model opus --effort max <prompt>
```

Maximum rounds:

```text
5
```

Claude must check:

- Does this program actually support multi-hour progress?
- Are phases sequenced so the previous phase creates the evidence needed by the next?
- Does it prevent slogans and governance theater?
- Does it force buildable mechanisms, benchmark tests, and proposal consequences?
- Does it keep v0 canonical and avoid another short-candidate regression?
- Does it stop only for valid reasons?

Claude is a reviewer, not an authority to execute, edit, disclose, or authorize runtime/model-file
work.

## Close Criteria

The CS53 setup closes only when:

- this master program exists;
- all six phase subplans exist;
- visible runbook exists;
- Claude review returned `VERDICT: AGREE` after explicit disclosure approval;
- master plan row `0.859CS53` records the setup status and next execution frontier.

The deep autopsy execution itself is a successor objective:

```text
CS54_EXECUTE_DEEP_MECHANISM_AUTOPSY_PHASES_UNDER_CS53
```
