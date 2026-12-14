# BGS Process-History Full-Corpus Monograph Master Program

Date: 2026-07-07

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Objective

Produce a proper evidence-grounded BGS process-history monograph by first
reconstructing the artifact inventory and episode map, then writing narrative
chapters only from accepted episode dossiers.

The target is not a quick prose refresh. The target is a serious historical
synthesis of the BGS replication and AI-Postdoc learning process across the
large artifact corpus.

## Governing Failure Being Repaired

The V2 process-history monograph is a useful reader-facing draft, but it was
created from representative artifact archaeology. Given roughly 14k tracked
BGS-related files and roughly 36k BGS files in the main docs/corpus area, a
quick draft cannot honestly claim full historical absorption.

Failure labels this master program guards against:

```text
quick_story_substituted_for_full_artifact_synthesis
representative_archaeology_overclaimed_as_total_history
monograph_written_before_episode_dossiers
artifact_inventory_skipped_before_historical_synthesis
page_count_padding_with_nonreader_appendix
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can we turn the BGS artifact corpus into an evidence-grounded, human-readable process-history monograph without pretending that a short representative pass is full absorption? |
| Baseline | V2 process-history monograph plus the bounded archaeology note. |
| Primary criterion | A compiled monograph draft whose chapters cite accepted episode dossiers built from an artifact inventory and episode map. |
| Veto diagnostics | Final prose written before inventory and episode dossiers; page-count padding; artifact lists substituted for story; unexplained internal labels; episode claims without canonical artifact support; claiming total historical absorption from partial sampling. |
| Explanatory diagnostics | Artifact counts by directory/type/date, episode count, canonical artifact coverage per episode, dossier acceptance status, chapter-to-dossier crosswalk, PDF build, text extract, common-sense readback. |
| Not concluded | BGS scientific truth, exact replication, product readiness, universal paper replication, or total inspection of every generated file unless the inventory/dossier evidence supports that narrower claim. |
| Preserving artifact directory | `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/` |

## Skeptical Plan Audit

Verdict:

```text
MASTER_PROGRAM_PASS_NO_FINAL_PROSE_BEFORE_EVIDENCE_SPINE
```

The main risk is that the agent writes another plausible story before reading
enough of the corpus. This plan blocks that by requiring a phase order:
inventory, episode clustering, canonical artifact selection, episode dossiers,
lesson matrix, outline, monograph rewrite, then rendered readback.

The second risk is drowning in 36k files and never synthesizing. The inventory
therefore classifies files mechanically and selects canonical artifacts per
episode. The monograph is written from accepted episode dossiers, not from a
raw file list.

The third risk is fake length. Appendices are capped at 10--20 human-readable
pages unless the PI explicitly approves a separate technical companion. Raw
artifact inventories belong in sidecars, not main appendices.

## Phase Spine

### Phase 0: Corpus Scope And Inventory Schema

Objective: define corpus roots, artifact categories, metadata fields, and the
canonical/derivative distinction.

Required artifacts:

```text
full_corpus_history/corpus_scope.md
full_corpus_history/inventory_schema.md
full_corpus_history/phase0_result.md
```

Handoff condition: schema is sufficient to classify plans, reviews, ledgers,
source files, code/model files, data, PDFs, TeX, result notes, close records,
and generated runtime outputs.

### Phase 1: Artifact Inventory

Objective: create a machine-readable inventory of the BGS artifact corpus.

Required artifacts:

```text
full_corpus_history/bgs_artifact_inventory.tsv
full_corpus_history/bgs_artifact_inventory_summary.md
full_corpus_history/phase1_result.md
```

Handoff condition: inventory covers the declared corpus roots and reports
counts by root, date, D-number/phase, extension, artifact class, and likely
canonical status.

### Phase 2: Episode Clustering

Objective: collapse the artifact inventory into a tractable episode map.

Required artifacts:

```text
full_corpus_history/episode_candidate_map.tsv
full_corpus_history/episode_map.md
full_corpus_history/phase2_result.md
```

Handoff condition: 40--80 candidate episodes or a justified alternate count,
with date span, objective keywords, canonical artifact candidates, and
dependencies.

### Phase 3: Canonical Artifact Selection

Objective: select the artifact subset each episode dossier must read.

Required artifacts:

```text
full_corpus_history/canonical_artifact_selection.tsv
full_corpus_history/canonical_artifact_selection_audit.md
full_corpus_history/phase3_result.md
```

Handoff condition: each episode has plan/result/review/report/code evidence
where available, or a missing-canonical-artifact reason.

### Phase 4: Episode Dossiers

Objective: write one to three reader-facing pages per episode.

Required artifacts:

```text
full_corpus_history/episode_dossiers/
full_corpus_history/episode_dossier_index.md
full_corpus_history/phase4_result.md
```

Each dossier must state:

- objective;
- starting belief;
- key artifacts inspected;
- what happened;
- result;
- failure or success mechanism;
- lesson recorded;
- whether later work obeyed or violated the lesson;
- claims not made.

Handoff condition: all high-priority episodes have accepted dossiers; lower
priority episodes are either accepted, merged, or explicitly deferred.

### Phase 5: Cross-Episode Lesson Matrix

Objective: identify recurring lessons and how they evolved.

Required artifacts:

```text
full_corpus_history/cross_episode_lesson_matrix.tsv
full_corpus_history/cross_episode_lesson_synthesis.md
full_corpus_history/phase5_result.md
```

Handoff condition: each major lesson cites at least two episodes unless it is
declared unique.

### Phase 6: Monograph Outline And Chapter-Dossier Crosswalk

Objective: design the book from accepted dossiers.

Required artifacts:

```text
full_corpus_history/monograph_outline.md
full_corpus_history/chapter_dossier_crosswalk.tsv
full_corpus_history/phase6_result.md
```

Handoff condition: every planned chapter cites episode dossiers and explains
what a reader will learn.

### Phase 7: Monograph Rewrite

Objective: write the reader-facing process-history monograph.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v3.tex
bgs_replication_bumpy_ride_monograph_v3.pdf
bgs_replication_bumpy_ride_monograph_v3_pdf_text.txt
full_corpus_history/phase7_result.md
```

Handoff condition: PDF builds, contains no page-count padding, and main prose
is grounded in the chapter-dossier crosswalk.

### Phase 8: Rendered Readback And Repair

Objective: perform common-sense rendered artifact review and repair.

Required artifacts:

```text
full_corpus_history/rendered_readback_review.md
full_corpus_history/reader_persona_gap_map.md
full_corpus_history/final_repair_log.md
full_corpus_history/phase8_result.md
```

Handoff condition: senior PI, first-year PhD student, future tool developer,
and skeptical reviewer personas can retell the story without repo history, or
remaining reader gaps are explicitly listed.

### Phase 9: Longform Memoir Expansion

Objective: expand the accepted compact V3 draft into a deeper longform memoir
without raw-artifact padding.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v4.tex
bgs_replication_bumpy_ride_monograph_v4.pdf
bgs_replication_bumpy_ride_monograph_v4_pdf_text.txt
full_corpus_history/phase9_longform_expansion_plan.md
full_corpus_history/phase9_result.md
```

Handoff condition: V4 substantially expands reader-facing explanation for the
Phase 8 persona gaps, especially background, Trial 1/early-stop history,
pydsge/Dynare construction, OBC worked explanation, Appendix I-L lanes, and
D447 committee-verdict construction, while keeping appendices short and raw
evidence in sidecars.

### Phase 10: Deep Forensic Coverage Audit

Objective: measure what the Phase 0--9 evidence spine did and did not actually
cover across the declared 37k-row BGS artifact inventory.

Required artifacts:

```text
full_corpus_history/deep_forensic_coverage_audit.tsv
full_corpus_history/deep_forensic_coverage_audit.md
full_corpus_history/phase10_deep_forensic_study_plan.md
full_corpus_history/phase10_result.md

### Phase 60: V23 Short-Themed Chapter And Tool-Design Architecture Rewrite

Objective: produce a V23 manuscript whose process history is split into
shorter, explicitly themed chapters and whose tool-design material is
organized as several clear product/design chapters rather than a long list of
controller surfaces.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v23.tex
bgs_replication_bumpy_ride_monograph_v23.pdf
bgs_replication_bumpy_ride_monograph_v23_pdf_text.txt
full_corpus_history/v23_rendered_readback_review.md
full_corpus_history/phase60_result.md
```

Handoff condition: V23 builds, extracts, and passes readback that the process
history now reads as short themed chapters and that the tool-design part gives
the reader several design chapters with problem, BGS lesson, required tool
behavior, evidence object, and boundary. V23 must preserve nonclaims and must
not use appendices, phase IDs, or artifact lists as page filler.

### Phase 61: V24 Continuity And Warmth Pass

Objective: produce a V24 manuscript that preserves the V23 theme-chapter and
design-contract architecture while smoothing any remaining template-like
tool-design prose and improving continuity between the process-history and
tool-design parts.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v24.tex
bgs_replication_bumpy_ride_monograph_v24.pdf
bgs_replication_bumpy_ride_monograph_v24_pdf_text.txt
full_corpus_history/v24_rendered_readback_review.md
full_corpus_history/phase61_result.md
```

Handoff condition: V24 builds, extracts, and passes readback that it remains
human-readable, short-themed, and tool-design explicit without feeling like a
template dump. It must preserve provenance, nonclaims, and protected-action
boundaries.

### Phase 62: V24 Current-Checkpoint Packaging

Objective: make the V24 monograph discoverable as the current process-history
and tool-design memory checkpoint, without adding new scientific or product
claims.

Required artifacts:

```text
full_corpus_history/current_process_history_tool_design_checkpoint.md
full_corpus_history/phase62_result.md
```

Handoff condition: the checkpoint note identifies the current TeX, PDF, text
extract, readback, result note, and next frontier, with explicit nonclaims and
protected-action boundaries.
```

Handoff condition: the audit names under-covered macro episodes, D-number
families, artifact classes, roots, dates, and canonical-candidate categories;
distinguishes full enumeration from actual reading; and creates a stratified
reading queue for Phase 11.

### Phase 11: Stratified Artifact Reading And Contradiction Mining

Objective: read beyond the first 234 selected artifacts by sampling and
prioritizing high-value artifacts from every major stratum, especially places
where the first-pass story may be incomplete, contradicted, or too result-note
driven.

Required artifacts:

```text
full_corpus_history/deep_reading_queue.tsv
full_corpus_history/deep_reading_notes/
full_corpus_history/contradiction_and_surprise_log.tsv
full_corpus_history/phase11_result.md
```

Handoff condition: every high-priority macro episode has additional evidence
from non-result-note strata when available; every surprise, contradiction, or
lesson-modifying artifact is logged with source path and implication.

### Phase 12: Deep Episode Dossier Revision

Objective: revise or expand episode dossiers only where Phase 11 evidence
changes, deepens, or qualifies the story.

Required artifacts:

```text
full_corpus_history/deep_episode_dossier_delta_index.md
full_corpus_history/deep_episode_dossiers/
full_corpus_history/phase12_result.md
```

Handoff condition: each changed macro episode has a delta dossier explaining
what the deeper corpus pass added, corrected, or falsified relative to the V4
story.

### Phase 13: Lesson Saturation And Controller Memory Extraction

Objective: test whether the lesson set has saturated and extract concrete
controller requirements from the deeper evidence.

Required artifacts:

```text
full_corpus_history/deep_lesson_saturation_matrix.tsv
full_corpus_history/controller_requirement_memory_from_deep_forensics.md
full_corpus_history/phase13_result.md
```

Handoff condition: each major lesson is supported by multiple independent
artifact families or is labeled as unique; new lessons, collapsed lessons, and
weakened lessons are explicitly recorded.

### Phase 14: V5 Deep Forensic Process-History Document

Objective: write a proper deep forensic process-history document from the
Phase 10--13 evidence, not from raw inventory bulk.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v5.tex
bgs_replication_bumpy_ride_monograph_v5.pdf
bgs_replication_bumpy_ride_monograph_v5_pdf_text.txt
full_corpus_history/phase14_result.md
```

Handoff condition: V5 is reader-facing, human-readable, explicitly backed by
coverage and deep-dossier evidence, and states what fraction and strata of the
37k-row corpus were enumerated, sampled, read, and lesson-bearing. It must not
claim literal reading of every derivative/runtime file unless that actually
happened and was recorded.

### Phase 15: V6 Sustained Long-Forensic Expansion Plan And Queue

Objective: continue beyond the V5 checkpoint by designing a larger second-wave
forensic pass that targets still-undercovered high-value strata rather than
adding prose directly.

Required artifacts:

```text
full_corpus_history/phase15_v6_long_forensic_expansion_plan.md
full_corpus_history/v6_second_wave_reading_queue.tsv
full_corpus_history/v6_second_wave_queue_summary.md
full_corpus_history/phase15_result.md
```

Handoff condition: a second-wave queue exists, excludes Phase 11 read paths,
targets under-covered macro buckets and artifact classes, and states exactly
how the queue can support V6 without claiming total 37k-file reading.

### Phase 16: V6 Second-Wave Direct Reading And Scene Mining

Objective: read and classify the second-wave queue in larger sustained
batches, extracting scene-level details, failure mechanisms, and lessons that
can make the eventual memoir more complete and less piecemeal.

Required artifacts:

```text
full_corpus_history/v6_second_wave_reading_status.tsv
full_corpus_history/v6_second_wave_scene_log.tsv
full_corpus_history/v6_second_wave_notes/
full_corpus_history/phase16_result.md
```

Handoff condition: every attempted second-wave path has a status; every
lesson-changing or scene-level artifact has a note; the result records what
V5 still missed and which chapters V6 must expand.

### Phase 17: V6 Scene Dossiers And Chapter Expansion Blueprint

Objective: convert second-wave reading into reader-facing scene dossiers and
a chapter expansion blueprint before writing V6.

Required artifacts:

```text
full_corpus_history/v6_scene_dossiers/
full_corpus_history/v6_scene_dossier_index.md
full_corpus_history/v6_chapter_expansion_blueprint.md
full_corpus_history/phase17_result.md
```

Handoff condition: each V6 expansion target is backed by scene dossiers, not
by raw path lists or unsupported desire for page count.

### Phase 18: V6 Long-Form Monograph Rewrite And Rendered Review

Objective: write the next long-form process-history monograph from the V6
scene dossiers and build a rendered PDF.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v6.tex
bgs_replication_bumpy_ride_monograph_v6.pdf
bgs_replication_bumpy_ride_monograph_v6_pdf_text.txt
full_corpus_history/phase18_result.md
```

Handoff condition: V6 adds substantial reader-facing scene-level explanation
relative to V5, builds as PDF, passes text/readback checks, keeps appendices
short, and preserves all nonclaims about total corpus reading, BGS truth, and
product readiness.

### Phase 19: V7 Worked-Example Expansion

Objective: expand the V6 checkpoint into a more teachable V7 by adding worked
examples, not raw appendix padding.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v7.tex
bgs_replication_bumpy_ride_monograph_v7.pdf
bgs_replication_bumpy_ride_monograph_v7_pdf_text.txt
full_corpus_history/phase19_result.md
full_corpus_history/v7_rendered_readback_review.md
```

Required worked examples:

```text
worked stop-failure episode from raw evidence to final lesson
worked active-CBL candidate comparison
worked pydsge-Dynare bridge walkthrough
worked OBC approximation example
worked Appendix I--L best-reconstruction case study
```

Handoff condition: V7 adds concrete worked examples that a senior PI,
first-year PhD student, future tool developer, and skeptical reviewer can
retell without opening sidecar ledgers. It must still preserve all V6
nonclaims and must not claim total corpus absorption, final BGS truth, or
product readiness.

### Phase 20: V8 Split Architecture

Objective: reorganize the V7 checkpoint into a clearer split document: a
shorter themed process-history part followed by several tool-design chapters.

Required artifacts:

```text
bgs_replication_bumpy_ride_monograph_v8.tex
bgs_replication_bumpy_ride_monograph_v8.pdf
bgs_replication_bumpy_ride_monograph_v8_pdf_text.txt
full_corpus_history/phase20_result.md
full_corpus_history/v8_rendered_readback_review.md
```

Required architecture:

```text
Part I: Process History In Themes
Part II: Tool Design From The BGS Lessons
Part III: Compact Reference
```

Part I should preserve the scientific story but reduce the feeling of one long
chronological note. Part II should turn lessons into concrete controller
design chapters: object contracts, foundation/corpus gates, candidate trees,
runtime/evidence ladders, stop governance, and report generation. Part III
should keep glossary, timeline, and cross-reference material compact.

Handoff condition: V8 builds as PDF, rendered text shows the part split and
tool-design chapters, readback accepts the architecture, and all nonclaims are
preserved.

### Phase 21: Implementation-Spec Extraction For BGS Backtest

Objective: convert the V8 Part II tool-design chapters into concrete
implementation contracts for the active audit-replicate milestone,
`arc_milestone_01_bgs_backtest_specification`.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase21_implementation_spec_extraction_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_backtest_specification_2026_07_07.md
docs/AIpostdoc/audit_replicate_controller/audit_replicate_controller_object_contracts_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase21_result.md
```

Required content:

```text
BGS seed evidence and nonclaims
required output classes for a future BGS replay/backtest run
exact/partial/best-reconstruction/true-blocker pass-fail gates
object-surface descriptor schema
hypothesis-node card schema
runtime and validation rung schema
report gate and readback criteria
anti-fake-work vetoes inherited from the BGS process history
```

Handoff condition: the BGS backtest specification exists, maps D447 artifacts
to controller output classes, defines pass/fail gates and nonclaims, and gives
a concrete contract that future CLI/run-directory implementation can validate.
The phase must not claim the `audit-replicate` command is implemented.

### Phase 22: Minimal Audit-Replicate CLI Run-Directory Skeleton

Objective: implement the smallest local `dynaremcp audit-replicate` substrate
that can initialize and validate a BGS replay/backtest run directory from the
Phase 21 contracts, without running models or claiming product readiness.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase22_audit_replicate_cli_skeleton_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase22_result.md
```

Required behavior:

```text
dynaremcp audit-replicate init --paper BGS --out <run_dir>
dynaremcp audit-replicate validate <run_dir>
```

The initializer must create `run_manifest.json`, `controller_state.json`,
`evidence_contract.md`, `phase_ledger.md`, the required run-directory
subdirectories, and BGS seed-evidence/object/gate records. The validator must
check that the seed artifacts, nonclaims, seven BGS gates, and report boundary
records are present.

Handoff condition: focused tests pass and the command is explicitly labeled as
a local BGS replay/backtest substrate, not a product-ready replication
controller.

### Phase 23: Gate Engine And Resume Status Hardening

Objective: harden the Phase 22 run-directory substrate so an interrupted or
resumed run can report its current state, next frontier, accepted gates,
blocked gates, nonclaims, and transition problems without relying on chat
memory.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase23_gate_resume_hardening_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase23_result.md
```

Required behavior:

```text
dynaremcp audit-replicate status <run_dir>
dynaremcp audit-replicate resume <run_dir>
```

The status command must validate the run and emit a concise machine-readable
state summary: active phase, current gate, next frontier, expected verdict,
accepted gate count, blocked gate count, required nonclaims, and resume
recommendation. The resume command must refuse to advance if the run directory
is invalid, if accepted gates are noncontiguous, if controller state points to
an unknown gate, or if the current gate is inconsistent with the gate payload.

Handoff condition: focused tests cover successful status/resume, missing state,
unknown current gate, and noncontiguous/premature gate acceptance. The phase
does not run models, fetch sources, or claim product readiness.

### Phase 24: BGS Replay Adapter Mapping

Objective: map the D447 seed package and visible D447 phase records onto the
audit-replicate workflow spine so the controller can distinguish referenced
evidence from generated evidence and can replay D447 as a worked example
without claiming fresh BGS replication.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase24_bgs_replay_adapter_mapping_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase24_result.md
```

Required behavior:

```text
dynaremcp audit-replicate replay-map <run_dir>
```

The command must write or refresh a BGS replay adapter manifest in the run
directory. The manifest must map D447 phase records, D447 seed artifacts, BGS
backtest gates, workflow phases, evidence modes, and nonclaims. The adapter
must label D447 artifacts as `referenced_existing_evidence`, not new generated
replication evidence.

Handoff condition: focused tests confirm replay-map generation, required
workflow phase coverage, nonclaim preservation, D447 phase artifact references,
and validation rejection when a required replay-map phase is missing.

### Phase 25: Phase Template And Repair-Loop Generalization

Objective: generalize the BGS replay adapter into reusable audit-replicate
phase templates and repair-loop policy records that can govern future paper
runs.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase25_phase_template_repair_loop_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase25_result.md
```

Required behavior:

```text
dynaremcp audit-replicate phase-templates <run_dir>
```

The command must write or refresh `phase_templates.json` and
`repair_loop_policy.json`. Each required workflow phase must have objective,
entry conditions, required artifacts, checks, evidence contract, forbidden
claims/actions, handoff conditions, stop conditions, close-record
requirements, repair-loop behavior, and nonclaim boundary. The validator must
block missing phases, missing required fields, and unsafe repair policies.

Handoff condition: focused tests confirm phase-template generation and
validation rejection when a required phase field or repair-loop invariant is
corrupted.

### Phase 26: Protected-Action Authorization Surface

Objective: add protected-action and authorization records to the
audit-replicate controller so future runs cannot silently cross external
retrieval, runtime, model-file, broad MCMC, publication, or scientific-claim
boundaries.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase26_protected_action_authorization_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase26_result.md
```

Run-directory artifacts:

```text
protected_actions.json
authorization_records.jsonl
```

Required behavior:

```text
dynaremcp audit-replicate protected-actions <run_dir>
dynaremcp audit-replicate check-action <run_dir> --action <action_id>
```

The command surface must accept safe local replay/status/validation actions and
block protected actions unless an explicit authorization record with scope,
provenance, and nonclaim boundary exists. The validator must reject missing
protected-action files, unknown unsafe defaults, malformed authorization
records, and protected actions marked allowed by default.

Handoff condition: focused tests confirm that safe local actions pass, runtime
or source-edit actions block without authorization, and validator corruption
tests reject unsafe policy edits.

### Phase 27: Fresh Small-Paper Pilot Authorization Packet

Objective: prepare the fresh small-paper pilot launch packet for
`arc_milestone_05_fresh_small_paper_pilot` without crossing fresh retrieval,
runtime, source-edit, MCMC, publication, or scientific-claim boundaries.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase27_fresh_small_paper_pilot_authorization_packet_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_authorization_packet_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_candidate_criteria_2026_07_08.json
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_no_run_certificate_template_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase27_result.md
```

Required behavior:

```text
define pilot target-selection criteria
list protected actions required for launch
state evidence contract and stop conditions
state exact no-run fallback
state explicit authorization still required before retrieval/runtime
```

Handoff condition: the next agent can either request explicit authorization for
the named protected actions or run a no-run/candidate-screening local pass
without ambiguity.

### Phase 28: V9 Themed Chapter And Protected-Action Design Repair

Objective: repair the V8 process-history/tool-design monograph by splitting
overloaded process-history material into shorter themed chapters and adding a
tool-design chapter for protected actions and fresh-pilot launch packets.

Required artifacts:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v9.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v9.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v9_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v9_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase28_result.md
```

Required behavior:

```text
split early-control and stop-failure process-history themes
add protected-action and pilot-launch tool-design chapter
build PDF and extract text
run stale-version and heading checks
preserve all nonclaims
```

Handoff condition: V9 builds as PDF, rendered text contains the new themed
process-history chapter and protected-action chapter, stale current-version V8
wording is absent, and the readback accepts the revision with limits.

### Phase 29: Local Fresh-Pilot Target Screening

Objective: prepare local-only target-screening artifacts for the fresh
small-paper pilot so the later authorized launch can begin from concrete
criteria, ledger fields, no-run fallback, and protected-action boundaries.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase29_local_pilot_target_screening_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_screening_form_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_screening_ledger_template_2026_07_08.tsv
docs/AIpostdoc/audit_replicate_controller/fresh_small_paper_pilot_local_screening_readout_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase29_result.md
```

Required behavior:

```text
create screening form from Phase 27 candidate criteria
create ledger template with source/code/foundation/runtime/report/no-run fields
state protected actions still blocked
state exact next authorization choices
```

Handoff condition: a future launch can screen candidates consistently without
having to rediscover the criteria or accidentally cross retrieval/runtime
boundaries.

### Phase 30: V10 Short-Themed Process History And Tool-Design Manual Repair

Objective: respond to the reader-facing critique that the process-history
monograph should be split into shorter themed process-history chapters, then
followed by several concrete tool-design chapters. V10 should preserve the
evidence spine and nonclaims from V9 while making the document easier for a
human reader to navigate.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase30_v10_short_theme_tool_design_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v10_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase30_result.md
```

Required behavior:

```text
split overloaded process-history chapters into shorter thematic chapters
add or sharpen tool-design chapters after the history part
include concrete controller design lessons from protected actions and pilot screening
avoid raw artifact appendix padding
build PDF and extract text
run heading, stale-version, nonclaim, and reader-readback checks
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the process-history monograph become more readable by splitting history into shorter themes and moving tool lessons into explicit design chapters? |
| Baseline | V9 split architecture and protected-action repair. |
| Primary pass criterion | V10 builds as PDF, contains the requested split, and the rendered text shows shorter themed history chapters plus several tool-design chapters. |
| Veto diagnostics | V10 becomes a raw artifact dump, loses nonclaims, reintroduces stale V8/V9 wording as current, replaces history with governance-only text, or implies product readiness. |
| Explanatory diagnostics | Chapter heading list, word count, PDF page count, rendered-text spot check, readback review. |
| Not concluded | Product readiness, universal paper replication, final BGS truth, exact Appendix I--L same-object replication, or that the fresh pilot has launched. |

Handoff condition: V10 is built, text-extracted, read back, and the result note
states exactly what changed relative to V9 and what remains bounded.

### Phase 31: State-Machine And Pilot-Screening Schema Implementation

Objective: convert the V10 one-command controller and pilot-screening chapters
into local run-directory artifacts and validator checks. This phase should make
the tool-design lesson executable without launching public retrieval, runtime,
source edits, broad MCMC, publication, or final scientific claims.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase31_state_machine_pilot_schema_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase31_result.md
```

Run-directory artifacts:

```text
controller_state_machine.json
pilot_screening_package.json
```

Required behavior:

```text
dynaremcp audit-replicate state-machine <run_dir>
dynaremcp audit-replicate pilot-screening <run_dir>
```

The state-machine artifact must describe the gate sequence, transition
questions, invalid-stop checks, resume requirements, evidence ledgers, and
protected-action boundary inherited from V10. The pilot-screening artifact must
describe required candidate criteria, protected-action requirements, verdict
classes, no-run fallback, and nonclaims. Validation must reject missing or
weakened schema fields.

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V10 tool-design prose be converted into local controller artifacts and tests? |
| Baseline | Phase 30 V10 state-machine and pilot-screening chapters. |
| Primary pass criterion | Run init creates both artifacts; refresh commands work; validator rejects missing required state-machine or pilot-screening fields; tests pass. |
| Veto diagnostics | Artifact exists but lacks invalid-stop rules, candidate veto criteria, protected-action boundary, no-run route, or nonclaims; command implies pilot launch or product readiness. |
| Explanatory diagnostics | JSON field coverage, focused pytest, py_compile, mission-control validation. |
| Not concluded | Fresh pilot launch, public retrieval authorization, runtime authorization, product readiness, universal replication, final BGS truth. |

Handoff condition: focused tests and validators pass, result note states
exactly what is implemented and what remains design-only.

### Phase 32: Local No-Run Certificate Generator

Objective: implement the pilot-screening no-run fallback as a local controller
artifact and CLI command. The command should create a candidate-specific
certificate when a fresh pilot cannot launch under current evidence or
authorization, without pretending that public retrieval, runtime, or exact
replication occurred.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase32_no_run_certificate_generator_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase32_result.md
```

Run-directory artifact:

```text
candidate_no_run_certificates.jsonl
```

Required behavior:

```text
dynaremcp audit-replicate no-run-certificate <run_dir> --candidate-id <id> --title <title> --blocking-action <action> --reason <reason> --unblocker <text>
```

The certificate must record candidate identity, blocking protected action,
route statuses, best local reconstruction possible, evidence or authorization
that would unblock, nonclaims, and a verdict class. Validation must reject
malformed certificates, unknown blocked actions, missing unblockers, and
nonclaim loss.

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller close a blocked fresh-pilot candidate with a useful local no-run certificate? |
| Baseline | Phase 29 no-run template and Phase 31 pilot-screening package. |
| Primary pass criterion | Command writes a JSONL certificate, validator accepts well-formed rows, rejects malformed rows, and tests pass. |
| Veto diagnostics | Certificate implies launch, omits blocker/unblocker, omits best local reconstruction, lacks nonclaims, or authorizes protected actions. |
| Explanatory diagnostics | CLI payload, JSONL field coverage, pytest result. |
| Not concluded | Candidate paper selected, public retrieval authorized, runtime authorized, exact replication, product readiness, final truth. |

Handoff condition: focused tests and validators pass and the result note
states that no-run generation is local fallback behavior only.

### Phase 33: Human-Readable Report Blueprint Generator

Objective: implement a local report-blueprint artifact and CLI command that
turns the audit-replicate run directory into an explicit human-readable report
contract. The point is to prevent a future controller from treating governance
ledgers, JSON schemas, artifact counts, or validation output as a substitute
for a reader-facing scientific report.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase33_report_blueprint_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase33_result.md
```

Run-directory artifact:

```text
human_report_blueprint.json
```

Required behavior:

```text
dynaremcp audit-replicate report-blueprint <run_dir>
```

The blueprint must state the report audience, mandatory reader-facing chapters,
required evidence objects for each chapter, required nonclaim language, no
governance-only substitution rule, table/figure/appendix status requirements,
code/package evidence requirements, and final verdict boundary. Validation must
reject a blueprint that lacks reader-facing chapters, uses governance-only
sections as sufficient report content, omits code/evidence paths, omits
candidate/no-run status, or loses nonclaims.

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller preserve a human-readable report contract instead of only machine ledgers? |
| Baseline | BGS D447 final report and V10 process-history/tool-design chapters. |
| Primary pass criterion | `report-blueprint` writes a JSON blueprint; validator accepts the full blueprint and rejects weakened reader-facing or nonclaim fields; focused tests pass. |
| Veto diagnostics | Blueprint contains only governance artifacts, lacks report chapters, omits code/package evidence, omits best reconstruction/no-run status, omits figure/table/appendix status, or implies final truth/product readiness. |
| Explanatory diagnostics | JSON field coverage, focused pytest, py_compile, smoke command output. |
| Not concluded | Final report generated, report quality accepted, fresh pilot launched, product readiness, universal replication, final truth. |

Handoff condition: focused tests and validators pass and the result note states
that this is a report contract only, not generated final report content.

### Phase 34: Report Readiness Manifest

Objective: implement a local report-readiness artifact and CLI command that
inspects the validated report blueprint and states, chapter by chapter, whether
the required evidence objects exist and whether the chapter is only contracted,
evidence-backed, or actually reader-prose-populated. This prevents a future run
from confusing a report contract with a completed report.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase34_report_readiness_manifest_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase34_result.md
```

Run-directory artifact:

```text
human_report_readiness.json
```

Required behavior:

```text
dynaremcp audit-replicate report-readiness <run_dir>
```

The manifest must read the report blueprint, check required evidence objects,
record chapter-by-chapter evidence presence, distinguish evidence presence from
reader-facing prose generation, preserve nonclaims, and give a next action for
turning the blueprint into real report content. Validation must reject manifests
that mark governance-only/evidence-only chapters as generated report prose.

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller make the gap between a report contract and an actual report visible? |
| Baseline | Phase 33 human report blueprint. |
| Primary pass criterion | `report-readiness` writes a manifest; validator accepts honest evidence-only statuses and rejects generated-report overclaims; focused tests pass. |
| Veto diagnostics | Manifest claims final report generated, omits chapter statuses, omits evidence presence, omits next report-writing action, or loses nonclaims. |
| Explanatory diagnostics | JSON field coverage, focused pytest, py_compile, smoke command output. |
| Not concluded | Final report generated, report quality accepted, fresh pilot launched, product readiness, universal replication, final truth. |

Handoff condition: focused tests and validators pass and the result note states
the manifest is a readiness/gap surface only.

### Phase 35: Draft Report Scaffold Generator

Objective: implement a local draft report scaffold artifact and CLI command
that converts the validated report blueprint/readiness manifest into a
human-readable markdown scaffold. The scaffold must contain chapter headings,
reader questions, evidence-object checklists, explicit placeholders, and
nonclaims. It must not claim to be a final report or completed prose.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase35_report_draft_scaffold_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase35_result.md
```

Run-directory artifact:

```text
report/human_report_draft_scaffold.md
```

Required behavior:

```text
dynaremcp audit-replicate report-draft-scaffold <run_dir>
```

The scaffold must be readable by a human, but every chapter body must remain
an explicit placeholder until real reader-facing prose is written and reviewed.
Validation must reject missing draft-only labels, missing chapter placeholders,
missing evidence checklists, missing nonclaims, or final-report/product/scientific
truth overclaims.

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller create a useful report-writing scaffold without pretending the report is done? |
| Baseline | Phase 33 blueprint and Phase 34 readiness manifest. |
| Primary pass criterion | `report-draft-scaffold` writes markdown; validator accepts honest draft-only content and rejects final-report overclaim or missing nonclaims; focused tests pass. |
| Veto diagnostics | Scaffold lacks draft-only boundary, lacks chapter placeholders, omits evidence checklists, omits nonclaims, or claims final report/committee readiness/product readiness/final truth. |
| Explanatory diagnostics | Markdown content checks, focused pytest, py_compile, smoke command output. |
| Not concluded | Final report generated, report quality accepted, fresh pilot launched, product readiness, universal replication, final truth. |

Handoff condition: focused tests and validators pass and the result note states
the artifact is a scaffold only.

### Phase 49: V17 Themed Acts And Tool-Design Chapters Repair

Objective: respond to the reader-facing critique that the process-history
monograph should be split into shorter process-history chapters with a theme,
then followed by several chapters on tool design. V17 should preserve the V16
scientific substance, foundation-contract update, traceability counts, and
nonclaims, but make the architecture easier to read by adding explicit
process-history acts and a clearer tool-design manual orientation.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase49_v17_themed_acts_tool_design_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v17.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v17.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v17_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v17_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase49_result.md
```

Required behavior:

```text
preserve V16 substantive content and nonclaims
add a front-matter reader map explaining the process-history acts
insert explicit act-level dividers in Part I
keep Part II as a separate tool-design manual with concrete chapters
avoid raw artifact appendix padding
build PDF and extract text
scan for stale V16-current labels and reader-hostile internal shorthand
perform rendered readback as senior PI, first-year reader, tool developer, and skeptical reviewer
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V17 make the process-history/tool-design monograph read as shorter themed history acts followed by a tool-design manual, without losing V16 substance or weakening claim boundaries? |
| Baseline | V16: 108-page checkpoint with good substance and foundation-contract alignment, but still experienced as a long procession of lessons. |
| Primary pass criterion | V17 builds as PDF, text extract exists, table of contents shows process-history acts plus distinct tool-design chapters, stale-current V16 labels are absent, readback accepts the architecture with limits. |
| Veto diagnostics | V17 only renames V16; act headings do not improve navigation; raw appendix filler returns; stale current-version language remains; internal phase labels substitute for explanation; nonclaims weaken; PDF build fails. |
| Explanatory diagnostics | Chapter/act heading list, PDF page count, word count, stale scan, rendered readback. |
| Not concluded | Product readiness, universal paper replication, final BGS truth, exact Appendix I--L same-object replication, public retrieval/runtime authorization, or fresh-pilot launch. |

Handoff condition: V17 is built, extracted, read back, and the result note
states the objective delta and the next safe local frontier.

### Phase 50: Foundation Workbench Scaffold Surface

Objective: turn the Phase 47 foundation contract from a passive JSON contract
into a local workbench scaffold that creates the concrete files a future
source-led foundation pass must fill. This phase must not derive equations,
fetch public sources, run pydsge/Dynare, or claim that a foundation exists.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase50_foundation_workbench_scaffold_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase50_result.md
```

Required behavior:

```text
add dynaremcp audit-replicate foundation-workbench <run_dir>
generate foundation/source_equation_sequence.json
generate foundation/source_grounded_notation_map.json
generate foundation/derivation_obligation_ledger.json
generate foundation/project_delta_map.json
generate foundation/reader_comprehension_repair_pass.json
generate inventories/assumption_inventory.json
generate code/code_or_no_run_alignment.json
validate all seven files as local scaffolds only
reject missing, malformed, source-derived-overclaim, final-truth, and product-readiness language
preserve protected-action boundaries for public retrieval, runtime, source edits, and final claims
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller create and validate the concrete foundation-workbench slots required by the foundation contract, without pretending the slots are filled? |
| Baseline | Phase 47 foundation contract validates required obligations but does not write the per-obligation scaffold files. |
| Primary pass criterion | `foundation-workbench` writes the seven nested scaffold files, `init` includes them, `validate` accepts honest scaffold files and rejects overclaim/malformed scaffold files, focused tests pass. |
| Veto diagnostics | Files missing; scaffold claims source-derived foundation; nonclaims missing; action is treated as public retrieval/runtime/model edit; validator ignores malformed scaffold payloads. |
| Explanatory diagnostics | JSON payload checks, protected-action checks, focused pytest, py_compile, smoke init/workbench/validate commands, mission-control validators. |
| Not concluded | Source-led foundation derivations, equation extraction, notation harmonization, executable baseline correctness, public retrieval, runtime diagnostics, product readiness, or final BGS truth. |

Handoff condition: focused tests and validators pass and the result note states
that the workbench is a scaffold-generation surface only.

### Phase 51: Source Corpus Manifest Scaffold Surface

Objective: harden the source/corpus intake side of the controller by creating a
local corpus-manifest scaffold that explains what a future fresh-paper corpus
capture must record. This phase must not perform public retrieval, download
papers, clone repositories, or claim that a fresh corpus exists.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase51_source_corpus_manifest_scaffold_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
source_corpus/corpus_manifest.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase51_result.md
```

Required behavior:

```text
add dynaremcp audit-replicate source-corpus-manifest <run_dir>
generate source_corpus/corpus_manifest.json during init and refresh command
classify current BGS D447 files as seed-only replay witnesses
create unfilled slots for seed paper, appendix, code/data, foundation, citation-closure, errata, and access-blocker sources
record required row fields for future source capture
record public retrieval/runtime/source-edit authorization boundaries
validate schema, local-only status, nonclaims, source rows, and overclaim boundaries
reject a manifest that claims public retrieval, source completeness, product readiness, or final scientific truth
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller preserve a durable corpus-intake contract before any public retrieval occurs? |
| Baseline | `source_witnesses.jsonl` hashes BGS D447 seed artifacts but does not define the future corpus capture obligations for a fresh paper. |
| Primary pass criterion | `source-corpus-manifest` writes a manifest, `init` includes it, `validate` accepts honest local-only scaffold content and rejects overclaim/malformed content; focused tests pass. |
| Veto diagnostics | Missing manifest; seed artifacts are treated as fresh public corpus; public retrieval is claimed; required source slots or required fields are missing; nonclaims missing; product/final-truth language appears as a claim. |
| Explanatory diagnostics | JSON payload checks, focused pytest, py_compile, smoke init/source-corpus-manifest/validate commands, mission-control validators. |
| Not concluded | Fresh corpus captured, public retrieval completed, citation closure completed, source paper read, code/data inspected, product readiness, or final BGS truth. |

Handoff condition: focused tests and validators pass and the result note states
that corpus intake remains a scaffold/contract until public retrieval or
package-local source inspection is authorized.

### Phase 52: Candidate Family Registry Scaffold Surface

Objective: harden the candidate-tree side of the controller by creating a
candidate-family registry scaffold. Individual hypothesis nodes already exist,
but the controller also needs family-level grouping, ranking criteria,
expansion rules, and falsifiers so a future run expands the most reasonable
source-backed branch instead of chasing isolated nodes.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase52_candidate_family_registry_scaffold_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
candidate_tree/candidate_family_registry.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase52_result.md
```

Required behavior:

```text
add dynaremcp audit-replicate candidate-family-registry <run_dir>
generate candidate_tree/candidate_family_registry.json during init and refresh command
record family-level grouping for baseline/foundation, active-CBL, appendix I-L, OBC boundary, and pydsge/Dynare bridge lanes
record ranking criteria, expansion policy, required evidence links, and falsifier policy
validate schema, local-only status, family entries, ranking weights, expansion policy, nonclaims, and overclaim boundaries
reject a registry that claims final model truth, exact replication, algorithmic discovery, or runtime completion
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller preserve a candidate-family expansion contract before runtime or fresh source inspection occurs? |
| Baseline | `hypothesis_nodes.jsonl` stores individual BGS replay nodes but lacks a family-level registry and expansion policy. |
| Primary pass criterion | `candidate-family-registry` writes the registry, `init` includes it, `validate` accepts honest local-only scaffold content and rejects overclaim/malformed content; focused tests pass. |
| Veto diagnostics | Missing registry; missing candidate families; invalid ranking weights; missing falsifier/expansion policy; final-truth/exact-replication/runtime claims; nonclaims missing. |
| Explanatory diagnostics | JSON payload checks, focused pytest, py_compile, smoke init/candidate-family-registry/validate commands, mission-control validators. |
| Not concluded | Algorithmic candidate discovery, final candidate set, exact BGS replication, runtime diagnostics, product readiness, or final BGS truth. |

Handoff condition: focused tests and validators pass and the result note states
that candidate selection remains scaffolded until source/code/runtime evidence
fills the registry.

### Phase 53: V18 Short Process-History Chapters And Tool-Design Manual

Objective: answer the reader-facing critique that the process-history still
feels too long and stop-go. V18 should split the history into shorter chapters,
each organized around a clear theme, then move into several explicit tool-design
chapters that explain how the BGS experience becomes the `audit-replicate`
controller.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase53_v18_short_history_tool_design_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v18_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase53_result.md
```

Required behavior:

```text
preserve V17 substantive history, lessons, and nonclaim boundaries
replace long process-history acts with shorter themed chapters
give each process-history chapter one reader-facing theme and a plain title
add or sharpen several tool-design chapters after the history part
explain Phase 50--52 controller surfaces in prose, not as artifact lists
avoid raw artifact appendix padding
build PDF and extract text
scan for stale V17-current labels, overlong chapter blocks, and reader-hostile internal shorthand
perform rendered readback as senior PI, first-year reader, tool developer, and skeptical reviewer
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V18 make the BGS process-history/tool-design monograph easier to read by breaking history into short themed chapters and turning the BGS lessons into a concrete tool-design manual? |
| Baseline | V17: built 115-page draft with themed acts and tool-design chapters, but still too close to a long process chronology. |
| Primary pass criterion | V18 builds as PDF, text extract exists, table of contents shows shorter process-history chapters followed by distinct tool-design chapters, stale-current V17 labels are absent, and readback accepts the architecture with limits. |
| Veto diagnostics | V18 only renames V17; chapters remain long undifferentiated chronology; tool-design chapters are artifact inventory rather than reader-facing design lessons; raw appendix filler returns; internal phase labels substitute for explanation; nonclaims weaken; PDF build fails. |
| Explanatory diagnostics | Chapter heading list, page count, word count, stale-label scan, internal-shorthand scan, rendered readback. |
| Not concluded | Product readiness, universal paper replication, final BGS truth, exact Appendix I--L same-object replication, public retrieval/runtime authorization, or fresh-pilot launch. |

Handoff condition: V18 is built, extracted, read back, and the result note
states the objective delta and next safe local frontier.

### Phase 54: Compact Audit-Replicate Implementation Manual

Objective: extract the V18 tool-design lessons into a compact implementation
manual. The manual should help a future developer or agent see the current
command surface, generated files, validators, allowed claims, nonclaims, and
remaining blocked or planned work without reading the whole monograph.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase54_tool_implementation_manual_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/audit_replicate_compact_implementation_manual_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase54_result.md
```

Required behavior:

```text
map each implemented audit-replicate command to the artifact it writes
state validator coverage and focused tests
state allowed claims and forbidden claims
separate implemented, partial, authorization-blocked, and planned surfaces
link the manual back to V18 tool-design chapters
avoid product-readiness or universal-replication claims
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the V18 design prose be converted into a compact developer-facing manual for the current local controller surface? |
| Baseline | V18 Part II explains the design in prose, but a developer still has to infer command/file/validator mappings. |
| Primary pass criterion | Manual exists, lists current commands and artifacts, preserves nonclaims, matches focused tests and validator status, and states remaining gaps. |
| Veto diagnostics | Manual claims product readiness, public retrieval, runtime execution, final truth, or fresh-pilot completion; command/file mappings disagree with current CLI/tests; gaps are hidden. |
| Explanatory diagnostics | CLI command search, test assertions, mission-control validation, manual scan for claim boundaries. |
| Not concluded | Product readiness, universal paper replication, automatic fresh-paper audit, public retrieval authorization, runtime authorization, or final BGS truth. |

Handoff condition: manual and result note exist, checks pass, and the next
frontier is explicit.

### Phase 55: Validated Tool Implementation Manual Surface

Objective: convert the Phase 54 compact manual into a local controller surface.
The controller should write and validate a run-directory implementation manual
JSON/Markdown pair so the command/artifact/status/nonclaim map is reproducible
and cannot silently overclaim product readiness.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase55_tool_implementation_manual_surface_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
tool_implementation_manual.json
report/tool_implementation_manual.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase55_result.md
```

Required behavior:

```text
add dynaremcp audit-replicate implementation-manual <run_dir>
generate tool_implementation_manual.json during init and refresh command
generate report/tool_implementation_manual.md during init and refresh command
record command map, status counts, protected actions, allowed claims, forbidden claims, and gaps
validate schema, status vocabulary, required commands, required nonclaims, protected-action boundaries, and overclaim language
reject product readiness, universal replication, public retrieval, runtime execution, automatic derivation, and final-truth claims
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the controller make the compact implementation manual a validated run-directory object rather than a one-off Markdown note? |
| Baseline | Phase 54 standalone manual exists but is not generated or validated by the controller. |
| Primary pass criterion | New command writes JSON/Markdown manual, init includes both files, validate accepts honest local-only manual content and rejects malformed or overclaiming content; focused tests pass. |
| Veto diagnostics | Missing manual files; stale command map; missing status vocabulary; missing nonclaims; protected actions marked safe; product/final-truth/runtime/public-retrieval claims. |
| Explanatory diagnostics | JSON/Markdown payload checks, focused pytest, py_compile, smoke init/manual/validate commands, mission-control validators. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime, automatic derivation, fresh-pilot launch, or final BGS truth. |

Handoff condition: focused tests and validators pass and the result note states
that implementation-manual generation is a local validated surface only.

### Phase 56: V19 Reader-Facing Tool-Design Manual Rewrite

Objective: produce a V19 monograph pass that integrates the Phase 54 compact
manual and Phase 55 validated implementation-manual surface into reader-facing
tool-design chapters. The document should explain what the controller now does
and what remains missing in prose a future tool developer and senior PI can
read, not as a raw command inventory.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase56_v19_reader_tool_design_rewrite_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v19.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v19.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v19_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v19_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase56_result.md
```

Required behavior:

```text
keep process-history chapters short and themed
add or repair tool-design chapters explaining the command surface in prose
explain init/validate/status/resume, protected actions, foundation workbench, candidate tree, runtime rungs, same-object bridges, report readiness, and implementation-manual surfaces
name remaining pilot/product gaps without implying launch or product readiness
avoid raw artifact tables as main content
avoid stale V18-current labels
build PDF and extract text
perform rendered readback as senior PI, first-year reader, tool developer, and skeptical reviewer
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V19 turn the validated implementation-manual surface into human-readable tool-design prose while preserving the shorter themed process-history architecture? |
| Baseline | V18 plus Phase 54--55 manual surfaces: readable history exists and command maps exist, but the monograph has not yet absorbed the implementation manual into reader-facing design chapters. |
| Primary pass criterion | V19 PDF builds, text extract exists, tool-design chapters explain command surfaces in prose, stale V18-current labels are absent, raw command inventory does not substitute for explanation, and readback accepts the architecture with limits. |
| Veto diagnostics | V19 only renames V18; tool-design sections become artifact lists; process-history chapters become long chronology again; product/fresh-pilot/runtime/public-retrieval/final-truth claims appear; PDF build fails. |
| Explanatory diagnostics | Chapter heading scan, command-name context scan, stale-label scan, nonclaim scan, page/word count, focused controller tests, mission-control validators, rendered readback. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, or final BGS truth. |

Handoff condition: V19 builds, extracts, readback passes with limits, and the
result note names the next safe local frontier.

### Phase 57: V20 Executive Narrative And Human Chapter Architecture

Objective: produce a V20 monograph pass that responds to the reader-facing
critique that even the split process-history/tool-design architecture still
shows too much internal phase machinery. V20 should open with a short executive
narrative for a busy human reader, split the process history into shorter
theme-first chapters, and keep the later tool-design chapters as a distinct
manual rather than a command inventory.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase57_v20_executive_theme_architecture_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v20.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v20.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v20_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v20_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase57_result.md
```

Required behavior:

```text
preserve V19 substantive history, tool-design lessons, and nonclaim boundaries
add an executive narrative that explains the whole book without repo IDs
split or reframe process-history chapters around human themes, not chronology
keep several later chapters focused on tool design and implementation lessons
move internal phase labels into provenance context instead of main explanation
avoid raw artifact tables as page filler
avoid stale V19-current labels
build PDF and extract text
run scans for stale labels, overclaim language, and reader-hostile shorthand
perform rendered readback as senior PI, first-year reader, tool developer, and skeptical reviewer
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V20 make the BGS process-history/tool-design monograph feel like a human-readable book: short themed process-history chapters first, followed by explicit tool-design chapters? |
| Baseline | V19: built 119-page draft with implementation-manual chapter, but still contains many internal phase labels and lacks a concise executive narrative. |
| Primary pass criterion | V20 builds as PDF, text extract exists, front matter contains an executive narrative, process-history chapters are theme-first, tool-design chapters remain distinct, stale-current V19 labels are absent, and readback accepts the architecture with limits. |
| Veto diagnostics | V20 only renames V19; internal phase IDs carry the story; tool-design chapters collapse into command lists; raw artifact appendix padding returns; product/fresh-pilot/runtime/public-retrieval/final-truth claims appear; PDF build fails. |
| Explanatory diagnostics | Chapter heading scan, executive-narrative scan, phase-label context scan, stale-label scan, nonclaim scan, page/word count, focused controller tests, mission-control validators, rendered readback. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, or final BGS truth. |

Handoff condition: V20 builds, extracts, readback passes with limits, and the
result note names the next safe local frontier.

### Phase 58: V21 Phase-Label Reduction And Reader Example Polish

Objective: produce a V21 monograph pass that keeps the V20 human architecture
but reduces the remaining phase-heavy provenance paragraphs in the main text.
V21 should convert phase-number explanations into reader-facing examples where
possible, while keeping compact provenance in sidecars or reference sections.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase58_v21_phase_label_reader_example_polish_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v21.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v21.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v21_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v21_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase58_result.md
```

Required behavior:

```text
preserve V20 executive narrative, chapter split, tool-design manual, and nonclaim boundaries
identify the most phase-heavy remaining main-text paragraphs
rewrite at least three such locations into human examples or explanatory prose
keep provenance available in compact reference or sidecar language
avoid stale V20-current labels
build PDF and extract text
run stale-label, heading, and overclaim scans
run focused controller tests and mission-control validators
write rendered readback and result note
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V21 make the V20 monograph still less private-label-heavy by converting remaining phase-number exposition into reader-facing examples? |
| Baseline | V20: reader architecture improved, but readback still notes remaining phase-heavy provenance paragraphs. |
| Primary pass criterion | V21 builds as PDF, text extract exists, at least three phase-heavy main-text locations are rewritten into reader-facing examples, stale-current V20 labels are absent, and readback accepts the polish with limits. |
| Veto diagnostics | V21 removes provenance needed for trust; V21 only renames V20; raw artifact appendix filler returns; overclaim language appears; PDF build fails. |
| Explanatory diagnostics | Phase-label context scan before/after, heading scan, stale-label scan, page/word count, focused controller tests, mission-control validators, rendered readback. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, or final BGS truth. |

Handoff condition: V21 builds, extracts, readback passes with limits, and the
result note names whether further local polish or protected fresh-pilot
authorization is the next frontier.

### Phase 59: V22 Compact-Reference Simplification And Public-Facing Copyedit

Objective: produce a V22 monograph pass that keeps the V21 reader-facing main
prose while simplifying the compact reference section. The main target is the
dense episode/lesson cross-reference table, which should become short annotated
paragraphs that a human reader can use without decoding an internal spreadsheet.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase59_v22_compact_reference_public_copyedit_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v22_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v22_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase59_result.md
```

Required behavior:

```text
preserve V21 executive narrative, main chapter structure, tool-design manual, and nonclaim boundaries
rewrite the compact reference cross-reference table into reader-facing annotated paragraphs
keep provenance sidecar paths and enough dossier/lesson IDs for traceability
avoid stale V21-current labels
build PDF and extract text
run stale-label, heading, compact-reference, and overclaim scans
run focused controller tests and mission-control validators
write rendered readback and result note
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V22 make the compact reference section useful to a human reader rather than a dense internal table? |
| Baseline | V21: main prose improved, but readback notes the compact reference appendix still contains dense phase/scene labels. |
| Primary pass criterion | V22 builds as PDF, text extract exists, the episode/lesson cross-reference is prose-first rather than table-first, stale-current V21 labels are absent, and readback accepts the polish with limits. |
| Veto diagnostics | V22 deletes provenance rather than explaining it; V22 only renames V21; the compact reference becomes page filler; overclaim language appears; PDF build fails. |
| Explanatory diagnostics | Compact-reference heading scan, table-removal/prose-addition scan, stale-label scan, page/word count, focused controller tests, mission-control validators, rendered readback. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, or final BGS truth. |

Handoff condition: V22 builds, extracts, readback passes with limits, and the
result note names either the protected fresh-pilot authorization frontier or a
remaining local copyedit frontier.

### Phase 63: V25 Structural Rewrite - Failure Theory And Engineering Design

Objective: produce a V25 manuscript that responds to the critique that V24 is
still too fragmented, thin, and slogan-like. V25 must become a coherent
explanatory book: background first, continuous process history second, deep
diagnosis of why the agent and harness failed third, and concrete engineering
design fourth.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase63_v25_failure_theory_engineering_design_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_phase63_v25_visible_gated_runbook_2026_07_08.md
docs/reviews/bgs_process_history_v25_structural_rewrite_plan_review_bundle_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v25.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v25.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v25_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v25_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase63_result.md
```

Required behavior:

```text
start from V24 as evidence, not as fixed structure
add BGS background for readers who do not know the paper
explain why replication required foundation derivations before code debugging
diagnose why the agent repeatedly behaved like a ten-minute task worker
diagnose why plan/governance text failed despite a strong model
turn every major failure diagnosis into a concrete engineering mechanism
for each mechanism state implementation object, validator, and residual risk
avoid thin chapter multiplication and raw artifact filler
avoid stale V24-current labels
build PDF and extract text
run stale-label, overclaim, chapter-heading, and readability scans
run focused controller tests and mission-control validators
write rendered readback and result note
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can the process-history/tool-design monograph become a coherent explanatory book that teaches the BGS problem, the failure mechanism of the agent/harness, and the concrete controller design that should prevent recurrence? |
| Baseline | V24 continuity checkpoint: readable and useful, but still fragmented, under-backgrounded, and too close to memory-card/design-contract prose. |
| Primary pass criterion | V25 builds as PDF, text extract exists, adds background-first and failure-theory/design-mechanism chapters, removes stale V24-current identity, and readback accepts that it explains why the failures happened and how the proposed engineering mechanisms address them. |
| Veto diagnostics | V25 only renames V24; it performs prose-only polish; design remains slogans without implementation objects or validators; chapters remain thin fragments; artifact lists substitute for narrative; product/fresh-pilot/runtime/public-retrieval/final-truth claims appear; PDF build fails. |
| Explanatory diagnostics | Chapter heading scan, V24-current scan, failure-mechanism phrase scan, engineering-mechanism phrase scan, page/word count, focused controller tests, mission-control validators, rendered readback. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, or final BGS truth. |

Handoff condition: V25 builds, extracts, readback passes with explicit limits,
and the result note names whether the next safe local frontier is another
reader repair, implementation hardening, or protected fresh-pilot
authorization. Phase 63 is not allowed to close by producing only a plan,
review bundle, or small prose patch.

### Phase 64: V26 Fresh-Structure Rewrite And Objective-Delta Repair

Objective: repair the over-generous Phase 63 close by producing a V26
manuscript that is rebuilt from a fresh book structure rather than patched by
inserting new sections into V25. V26 must read like a coherent human story
about BGS, the long replication ride, the repeated control failures, and the
engineering design that follows from those failures.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase64_v26_fresh_structure_rewrite_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_phase64_v26_visible_gated_runbook_2026_07_08.md
docs/reviews/bgs_process_history_v26_local_skeptical_review_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_fresh_structure_blueprint.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_keep_rewrite_discard_map.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase64_result.md
```

Required behavior:

```text
state that V25 is partial, not accepted final work
build a fresh chapter blueprint before TeX writing
classify V24/V25 material as keep, rewrite, or discard
write V26 from a new skeleton with selective imports only
explain BGS background before process-history lessons
connect each failure theory to concrete observed episodes
explain why strong-language governance did not bind the next action
turn controller lessons into implementation objects and validators
avoid raw artifact appendices and artifact-count filler
build PDF and extract text
audit objective delta against V25 before accepting the checkpoint
run focused controller tests and mission-control validators
write rendered readback with an honest accepted/failed verdict
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V26 become a real structural rewrite rather than another insertion patch? |
| Baseline | V25: compile-passing partial improvement that mostly preserved V24 and inserted failure-theory/design material. |
| Primary pass criterion | V26 builds as PDF, text extract exists, the fresh blueprint and keep/rewrite/discard map exist, objective-delta audit shows substantial body replacement, and rendered readback accepts the document as a coherent human narrative plus concrete engineering design. |
| Veto diagnostics | V26 copies V25 wholesale; the delta is mostly insertion; chapters remain a pile of notes; BGS background is still underdeveloped; failure theory is not grounded in concrete episodes; design remains slogans; appendix/page filler returns; product/scientific overclaims appear; PDF build fails. |
| Explanatory diagnostics | V25/V26 line and word counts, structural heading comparison, copied-heading scan, retained-phrase scan, rendered-text spot checks, focused tests, mission-control validators, objective-delta audit. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, exact full BGS replication, or final BGS truth. |

Handoff condition: V26 is accepted only if the objective-delta and rendered
readback gates pass. If it builds but remains a partial patch, the phase result
must say so and preserve the next repair frontier. Phase 64 is not allowed to
close merely because the TeX compiles or because a new PDF exists.

### Phase 65: V27 Failure-Mode Register And Design-Mechanism Rewrite

Objective: repair the V26 design weakness by recording the recurring BGS and
process-history failures in a reusable failure-mode register, running a V27
failure-mode preflight, and rewriting the tool-design part so each proposed
fix follows the chain:

```text
failure episode -> root cause -> recurring pattern -> mechanism invariant
-> implementation contract -> validator -> kill test -> residual risk
```

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase65_v27_failure_mode_design_rewrite_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_phase65_v27_visible_gated_runbook_2026_07_08.md
docs/reviews/bgs_process_history_v27_local_skeptical_review_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_failure_mode_preflight.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_design_mechanism_traceability_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase65_result.md
```

Required behavior:

```text
reclassify V26 as a useful fresh-structure checkpoint with weak design analysis
write a reusable failure-mode register before V27 prose acceptance
include V26 itself as a failure case: fresh structure mistaken for deep design
preflight the V27 plan against every listed failure mode
rewrite the design part around failure-derived executable mechanisms
for every mechanism state source failure, invariant, input objects, state fields, algorithm, validator, kill test, and residual risk
include at least one worked BGS/process-history example per major mechanism
forbid design paragraphs that cannot become a controller state field, run-directory artifact, CLI check, or test
avoid raw artifact appendices, page filler, and overclaim
build PDF and extract text
audit design traceability and objective delta against V26 before accepting the checkpoint
run focused controller tests and mission-control validators
write rendered readback with an honest accepted/failed verdict
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V27 turn V26's weak, handwavy design part into a failure-case-driven engineering design that actually absorbs the BGS lessons? |
| Baseline | V26: fresh structure and better narrative, but design remains too compressed and not sufficiently derived from failure evidence. |
| Primary pass criterion | V27 builds as PDF, text extract exists, failure-mode register and preflight exist, design traceability audit shows every major design mechanism has failure evidence, implementation contract, validator, kill test, and residual-risk discussion, and rendered readback accepts it as a stronger design checkpoint. |
| Veto diagnostics | Failure register is generic; V27 merely adds slogans; mechanisms lack source failures or kill tests; prose claims a validator without specifying inputs/state/verdicts; V26 weakness is hidden; PDF build is treated as enough; product/fresh-pilot/runtime/public-retrieval/final-truth claims appear. |
| Explanatory diagnostics | Failure-mode count, mechanism-to-failure traceability, heading comparison, word/page count, body-delta spot checks, overclaim scans, focused tests, mission-control validators, rendered readback. |
| Not concluded | Product readiness, universal paper replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, exact full BGS replication, final BGS truth, or completion of the full 100--200 page memoir. |

Handoff condition: V27 is accepted only if the failure register, preflight,
design traceability audit, objective-delta audit, PDF build, and rendered
readback pass. If V27 remains handwavy, the phase result must say so and
preserve a concrete next repair frontier. Phase 65 is not allowed to close
merely because the failure register exists or because the TeX compiles.

### Phase 66: V27 Failure-Regression Audit And Report Repair

Objective: audit the generated V27 report against the registered failure modes
instead of only auditing the design intent. Phase 66 must add any missing
failure modes discovered by the senior PI, then test whether V27 itself
repeats those failures. If V27 repeats a fixable report-level failure, patch
the report body and rebuild.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase66_v27_failure_regression_audit_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_failure_regression_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_failure_regression_repair_log.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase66_result.md
```

Required behavior:

```text
register the too-small-document regression failure
register the artifact-list regression failure
audit V27 against every registered failure mode, not only the new ones
classify each row as pass, partial, fail, or not applicable
for every partial/fail row, state whether the issue is fixable in the report body now
patch V27 body for fixable report-level failures
avoid shrinking the document to reduce error surface
avoid replacing prose with artifact lists or tables
rebuild PDF and extract text after patches
run focused controller tests and mission-control validators
do not claim final memoir/product readiness
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Does V27 itself repeat any registered failure mode, especially too-small-doc regression or artifact-list regression? |
| Baseline | V27 after Phase 65: stronger design checkpoint but not yet audited row-by-row against the failure register. |
| Primary pass criterion | Failure register includes FM15/FM16, V27 failure-regression audit covers all registered failure modes, fixable report-level failures are patched, PDF/text rebuild passes, and remaining partials are explicitly bounded. |
| Veto diagnostics | Audit only checks sidecars, not V27 body; audit ignores FM15/FM16; report shrinks to avoid errors; report becomes artifact/path list; failures are marked pass without evidence; product/final memoir claims appear. |
| Explanatory diagnostics | FM row count, pass/partial/fail counts, word/page count, artifact-list scan, body-patch log, PDF build, text extract, tests, validators. |
| Not concluded | Product readiness, implemented validator readiness, universal replication, final BGS truth, committee acceptance, or final 100--200 page memoir completion. |

Handoff condition: Phase 66 may close only when the failure-regression audit
exists, the fixable report-body regressions are patched, and V27 is rebuilt.
If unresolved partials remain, the result must state them as remaining limits,
not hide them under acceptance language.

### Phase 67: V28 Longform Reader Expansion

Objective: expand the failure-regression-audited V27 checkpoint into a more
self-contained V28 reader draft without using the two Phase 66 forbidden
regressions: shrinking away from substance or replacing explanation with
artifact lists.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase67_v28_longform_reader_expansion_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v28_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v28_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase67_result.md
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V28 materially improve reader-facing self-containedness without returning to padding, artifact lists, or false completion? |
| Baseline | V27 after Phase 66: 74 pages, 17,423 words, failure-regression-audited checkpoint. |
| Primary pass criterion | V28 adds substantive body expansion to named reader gaps, rebuilds, and passes objective-delta/readback checks with explicit longform limits. |
| Veto diagnostics | Mostly file/path lists; shrink-to-safety; generic governance prose; no named chapter-level reader gain; final memoir/product/scientific overclaim. |
| Not concluded | Product readiness, implemented validators, universal replication, final BGS truth, committee acceptance, or final 100--200 page memoir completion. |

Handoff condition: V28 may close only if the body expansion is rendered,
audited against V27, and read back as a genuine reader-facing improvement.

### Phase 68: V29 Chronological Scene Expansion

Objective: expand V28 into a more continuous chronological V29 scene memoir,
especially early Trial 1, candidate-tree evolution, repeated stop-go debugging
behavior, D-series report assembly, and the controller lessons that follow.
This phase exists because V28 improved reader self-containedness but still
leaves too much historical continuity implicit.

Required artifacts:

```text
docs/plans/bgs_process_history_full_corpus_phase68_v29_chronological_scene_expansion_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v29.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v29.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v29_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v29_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v29_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase68_result.md
```

Evidence contract:

| Field | Contract |
| --- | --- |
| Question | Can V29 make the process history read as a chronological story while preserving the V27/V28 failure-register and reader-expansion gains? |
| Baseline | V28: 83 pages, 21,700 words, accepted as reader expansion checkpoint but still thin on chronological scene continuity. |
| Primary pass criterion | V29 adds substantive body scenes grounded in accepted scene/deep-episode dossiers, rebuilds, and passes objective-delta/readback checks that identify chronological reader gains. |
| Veto diagnostics | New text is mostly artifact paths or labels; early Trial 1 is caricatured as absence of machinery rather than enforcement failure; candidate branches are promoted to final truth; D447 is described as full BGS truth; stop-go behavior is excused by prompt length rather than tied to controller state; final memoir/product/scientific overclaim appears. |
| Not concluded | Product readiness, implemented validators, universal replication, total corpus absorption, final BGS truth, committee acceptance, or final 100--200 page memoir completion. |

Handoff condition: V29 may close only if the chronological expansion is
rendered, audited against V28, and read back as a genuine continuity
improvement. Phase 68 is not allowed to stop at plan creation, TeX copy,
successful PDF build, or one local scene insertion while safe named expansion
targets remain.

## Forbidden Claims And Actions

- Do not claim full historical absorption before Phase 4 dossier coverage.
- Do not write final monograph prose before Phase 6 except small patch notes or
  clearly labeled draft fragments.
- Do not use raw artifact tables as main prose.
- Do not expand appendix length beyond 10--20 human-readable pages without
  explicit PI approval.
- Do not treat compact V3 acceptance as completion of the originally imagined
  100--200 page longform memoir.
- Do not treat V4 expansion as a deep forensic study of the entire 37k-row
  corpus.
- Do not count full filesystem enumeration as reading, comprehension, or lesson
  extraction.
- Do not claim lesson saturation until Phase 13 records saturation or named
  non-saturation.
- Do not claim BGS scientific truth or product readiness.
- Do not edit source model/YAML/data files for this history-writing lane.

## Stop Conditions

Valid stops:

- all phases complete and final PDF/readback artifacts exist;
- a phase exposes a genuine blocker requiring PI decision;
- declared execution budget is exhausted, with exact phase state and next
  frontier preserved.

Invalid stops:

- inventory is large;
- one cluster has been inspected;
- a plausible narrative exists;
- a PDF builds;
- a plan has been patched;
- the next action is known and safe.
