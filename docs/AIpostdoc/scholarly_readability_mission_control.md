# Scholarly Readability Mission Control

Status:

```text
SCHOLARLY_READABILITY_MISSION_REOPENED_FOR_PRODUCT_LEARNING_ITERATION
```

Date activated: 2026-07-19

Date closed: 2026-07-19

Date reopened: 2026-07-19

Reopen reason: PI inspection found that the M4 artifact's global argument could
pass while a local formal transition still arrived before the reader had an
economic need or prerequisite path.  The program is reopened to modify AI
Junior PI behavior and rerun the modified program, not merely to patch the
reported paragraph.

Historical closure decision: retain the argument-first behavior in the existing
`repair-scholarly-readability` skill and stop automatic corpus-wide expansion.
PI inspection invalidated that closure as premature because the program had not
tested local reader-state transitions. The current decision boundary is the
M4-to-M6 comparison after installing and rerunning the modified behavior.

## Mission

Develop and demonstrate a reusable authoring behavior that turns technically
sound scholarly material into a coherent, motivating, teachable argument without
deleting substantive content or weakening mathematical and source fidelity.

This is a supporting capability lane inside the AI Junior PI research-autonomy
mission. Its current product test is whether AI Junior PI can turn the complete
industry-DSGE technical substrate into an accepted human-readable literature
survey. The topic, document, skill, and H7 harness are test surfaces, not the
mission itself.

The target is not prettier prose. The target is a reader who can follow a
necessary sequence of belief changes:

```text
live puzzle
-> competing explanations
-> discriminating evidence
-> revised explanation
-> unresolved tension
-> justified research question and falsifier
```

## Why This Lane Exists

The repository has repeatedly produced good local source notes, equations,
reviews, and compiled documents while the reader still experiences a collection
of papers or artifacts with no spine. The root-cause audits identify source-unit
anchoring, synthesis after prose has frozen, local completion bias, weak reader
state, and missing belief-change accounting.

The 2026-07-18 monetary identification subpass is useful industry-DSGE science.
It is not a writing-transfer test and does not advance this mission's milestones.
This classification is the first anti-drift precedent for the lane.

## Governing Outcome

A milestone advances only when it changes a reader-facing TeX/PDF or produces a
predeclared behavioral transfer result. A target reader must be able to answer:

1. What is the live puzzle and why does it matter?
2. What explanation is live before this part?
3. What evidence changes that explanation?
4. Which source or equation is decisive, and what does it not establish?
5. Why is the next part necessary?
6. What remains unresolved?
7. What research action follows, and what would falsify it?

Reader comprehension, mathematical integrity, source fidelity, and typography
are separate ledgers. Passing one cannot certify another.

A stated puzzle is not sufficient motivation. Before the technical route, the
reader must see the observed phenomenon, the aggregate or conventional blind
spot, the consequence of getting the mechanism wrong, the competing
explanations, the exact answer target, the knowledge or decision payoff, why the
selected framework can obtain that answer, and the claim boundary.

A global argument pass is not sufficient. Every mechanism-bearing section or
important formal object must also pass a local reader-state transition test:

```text
entry knowledge
-> concrete question and prior-object insufficiency
-> concrete bridge and smallest new object in words
-> staged notation and equation
-> interpretation, limit, and exit understanding
```

The test uses only the preceding page or paragraph, the new heading, and the
opening through the first important display. Later explanation cannot repair an
abrupt opening retrospectively.

## What Does Not Count As Progress

- creating or validating this control plane;
- page, word, source, equation, box, bridge, or citation counts;
- shorter documents;
- compilation success or a clean LaTeX log;
- a confusion map, review memo, checklist, or result note without body repair;
- MathDevMCP output without checked TeX repair;
- source retrieval or a scientific subpass that does not test the authoring behavior;
- reviewer agreement on a narrower target class;
- preserving all content while leaving paper units as the load-bearing narrative;
- honest nonclaims without a reader-facing or behavioral delta.

## Operating Loop

```text
read mission and live state
-> name the active reader task and artifact
-> inspect the rendered baseline
-> maintain argument and reader-belief state
-> repair the actual TeX/PDF
-> run the frozen reader test
-> audit math/source fidelity separately
-> record the behavioral result and next decision
```

The next action must repair the active body, test the frozen reader contract,
inspect a source/math boundary required for that body, record a transfer failure,
or make a predeclared capability decision. Unrelated scientific work belongs to
its scientific lane and must not be called readability progress.

## Milestones

The canonical registry is
`docs/AIpostdoc/scholarly_readability_milestones.json`.

| Milestone | Purpose | Progress-bearing output |
| --- | --- | --- |
| M0 | Freeze baseline, reader contract, and targets | none; prerequisite only |
| M1 | Demonstrate the manual argument-state method on a bounded multi-source slice | changed TeX/PDF plus frozen reader-test result |
| M2 | Test the same method on an independent scholarly artifact | changed second TeX/PDF or precise transfer-failure result |
| M3 | Decide whether a minimal reusable skill is justified | comparative behavior decision; no infrastructure by default |
| M4 | Integrate the demonstrated method into one canonical reader path | canonical body and rendered reader-path delta |
| M5 | Decide continuation, skill integration, bounded expansion, or stop | cross-artifact long-horizon decision |

Milestones cannot be skipped by retrospective relabeling. Earlier artifacts may
be candidate evidence, but must be audited against the frozen milestone contract.

## Drift Vetoes

Stop or redirect the current action when any of these fires:

- `scientific_subpass_substituted_for_writing_transfer`
- `source_registry_or_note_substituted_for_reader_artifact`
- `shortening_or_deletion_substituted_for_readability`
- `transitions_or_boxes_added_without_argument_recomposition`
- `review_or_validator_substituted_for_body_repair`
- `pi_supplied_spine_hidden_as_agent_transfer`
- `new_runtime_or_schema_before_independent_transfer`
- `whole_document_claim_from_bounded_slice`
- `source_or_math_fidelity_sacrificed_for_story`
- `reader_requires_repository_history`
- `milestone_closed_without_reader_or_behavior_delta`
- `global_argument_passed_but_local_reader_transition_failed`
- `formal_object_arrived_before_reader_need`
- `program_closed_before_pi_reader_inspection`
- `phenomenon_stated_without_scientific_stakes`
- `aggregate_blind_spot_unexplained`
- `topic_named_without_answer_target`
- `framework_named_without_explanatory_payoff`

When a veto fires, record it in the live state and return to the last valid
reader-facing frontier. Do not create a new governance phase as the repair.

## Authority And Boundaries

This is a trusted single-user academic lane. Routine local inspection, TeX
editing, compilation, rendering, and bounded public scholarly retrieval follow
the existing academic profile. No security product work is required.

The lane does not authorize DSGE/Dynare model authoring, project derivation,
calibration, simulation, estimation, data-panel construction, benchmark
selection, publication, or claim promotion. It does not modify scientific
conclusions under an editorial mandate.

No new argument-first runtime, controller, schema family, or plugin may be built
before M2. After M2, M3 must compare the demonstrated manual method with direct
Codex plus the existing `repair-scholarly-readability` skill. Infrastructure is
justified only by an observed failure that the simpler method cannot repair.

## Current State

The live snapshot is
`docs/AIpostdoc/scholarly_readability_mission_control_state.json`.
It names the active milestone, target artifact, reader task, argument hypothesis,
criterion, veto status, PI interventions, next action, and nonclaims.

Run:

```bash
python3 docs/AIpostdoc/validate_scholarly_readability_mission_control.py
```

The validator checks structural consistency only. It cannot establish reader
comprehension, writing improvement, source fidelity, mathematical integrity, or
milestone completion.

The active M5 iteration now serves the R1 literature-survey acceptance gate.
PI feedback established that the prior whole survey was not acceptable even
though bounded M6/M7 repairs improved flow and motivation. M15 brought
Parts I–VI together in a single report. The [current M17 candidate](results/ai_junior_pi_r1_m17_generic_hierarchical_authoring_result_2026_07_23.md)
has 118 pages. M7 remains the protected baseline.

The [reuse program](../plans/aipostdoc_reuse_master_2026-12-15.md#current-decision-17-december-2026)
proposes testing whether an agent can recover the argument and its limits
from the report alone. Existing automated checks protect selected passages. The
independent reading and the PI's verdict on the full report remain open.

H7R3 and H7R4 remain incomplete or invalid evidence, and the H7R5 deterministic
repair does not create an automatic live-run frontier. Resume model-backed H7
evaluation only if a skeptical comparison shows it is the smallest
discriminating test of a named authoring failure. Do not let harness
availability displace the reader-facing survey.

## Canonical Evidence

- `docs/AIpostdoc/results/scholarly_writing_failure_root_cause_audit_2026_07_18.md`
- `docs/AIpostdoc/results/ai_junior_pi_proposal_to_behavior_root_cause_audit_2026_07_18.md`
- `docs/AIpostdoc/results/industry_dsge_manual_epistemic_authoring_pilot_result_2026_07_18.md`
- `docs/AIpostdoc/results/industry_dsge_full_content_reader_edition_result_2026_07_18.md`
- `docs/AIpostdoc/results/industry_dsge_reader_synthesis_spine_rebuild_result_2026_07_18.md`
- `docs/plans/scholarly_readability_mission_control_setup_2026_07_19.md`

If a stale plan, note, or session memory conflicts with this mission about what
counts as readability progress, this file and the live state control the lane.
