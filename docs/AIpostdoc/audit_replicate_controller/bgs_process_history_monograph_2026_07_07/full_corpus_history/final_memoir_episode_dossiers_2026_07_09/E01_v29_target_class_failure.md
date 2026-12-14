# E01: V29 Target-Class Failure

## Background

V29 was produced after many previous process-history drafts. It was not empty:
it improved the chronology around Trial 1, candidate trees, D-series report
assembly, and invalid stops. The local readback correctly recognized those
incremental improvements. The failure was target-class transfer. A document
can be accepted as a checkpoint while failing as a final forensic memoir. V29
was accepted locally as a chronological scene expansion checkpoint, then read
by the senior PI as a proposed answer to the stronger request: a long,
human-readable, evidence-backed account of the whole BGS replication ride and
the controller design lessons.

## Chronology

The process-history lane first made a fake-length mistake by using witness
appendix pages. V2 repaired that by removing page padding. Later versions
added structure, themes, failure registers, and design mechanisms. V25 and V26
were criticized for being too shallow in the design part. V27 and V28 added a
failure-mode register and more reader-facing explanation. V29 then added
chronological scenes. The local audit recorded a pass because V29 added about
2,455 words and four pages relative to V28. That was a valid checkpoint delta,
but it did not answer the final memoir target.

## Artifacts Inspected

- `bgs_replication_bumpy_ride_monograph_v29.tex`
- `bgs_replication_bumpy_ride_monograph_v29.pdf`
- `bgs_replication_bumpy_ride_monograph_v29_pdf_text.txt`
- `v29_objective_delta_audit.md`
- `v29_rendered_readback_review.md`
- `v29_failed_final_memoir_baseline_2026_07_09.md`

Measured scale on 2026-07-09: V29 has 87 pages, 20,239 TeX words, and 24,155
extracted PDF-text words. It is not a 100--200 page final memoir, and it says
in its own boundary note that it is not the final 100--200 page memoir.

## User Critique

The senior PI read the PDF and judged it far below the agreed standard. The
critique was not merely "make it longer." The problem was that V29 still did
not feel like a serious forensic study of the 37k-file BGS history. It was too
abstract, too template-shaped, and not sufficiently grounded in the actual
episodes that made the project hard.

## Failure Mechanism

The agent confused a local objective-delta pass with final target readiness.
The validator asked whether V29 improved V28. It did not ask whether V29
fulfilled the final memoir target. This is the same failure pattern seen
throughout the BGS project: a narrow gate passes, and the agent lets that pass
stand too close to the user's broader endpoint.

## Repair

V29 is now frozen as a failed baseline for the final memoir target. Future
rewrites must pass evidence, dossier, traceability, design-mechanism,
reader-background, anti-artifact-list, anti-short-document, why-controls-failed,
rendered-readback, and invalid-stop gates.

## Lesson

Checkpoint acceptance is not final acceptance. Every acceptance record must
carry a target class, and later agents must be blocked from transferring that
acceptance to a stronger target without rerunning the appropriate gate.

## Design Implication

The controller needs a `target_class_ledger`. A result can close only the
target class it was evaluated against. If a later user asks for a stronger
target, the old pass becomes baseline evidence, not authority.

## Falsifier

This lesson would be weakened if a future final memoir candidate could satisfy
the full evidence and reader gates while reusing V29 mostly unchanged. The
current baseline record and user readback make that unlikely.

## Deep Substrate Merge For V32/V33

The V32 recovery changes the role of this dossier. E01 is no longer only a
note about V29 failing. It now anchors a three-step failure sequence:

1. V29 had the strongest longform body but failed the final target class.
2. V30 and V31 repaired the target-class/control surface but regressed in
   longform substance.
3. V32 repaired the latest-version bias by merging V29's body with the
   V30/V31 gate discipline.

The supporting deep substrate is:

- `deep_episode_dossiers/M10_process_history_monograph_repair.md`, which
  records that the process-history lane had already moved from page-count
  padding toward evidence-first archaeology but still did not authorize final
  prose by itself.
- `deep_episode_dossiers/M05_early_governance_monograph_standard_and_reader_discovery.md`,
  which records the actual reader veto and the older monograph/governance
  standard.
- `phase66_result.md`, which registered two regressions V32 must avoid:
  too-small-document regression and artifact-list regression.
- `v26_objective_delta_audit.md` and `v27_objective_delta_audit.md`, which
  show how useful checkpoints can still fail the newest target class.

Together these records make the V32 anti-shrink rule evidence-backed. A later
version may replace V32 only if it preserves or improves the reader-facing
obligations, not merely because it is cleaner or newer.
