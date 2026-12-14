# Phase 67 Subplan: V28 Longform Reader Expansion

Date: 2026-07-08

Status:

```text
DRAFT_PHASE67_V28_LONGFORM_READER_EXPANSION_SUBPLAN
```

## Phase Objective

Produce V28 of the BGS process-history and audit-replicate tool-design memoir
by expanding the reader-facing body where V27 remains too compressed. This
phase exists because V27 passed the failure-regression checkpoint but remains
far below the final longform memoir standard.

## Entry Conditions

- V27 TeX/PDF/text exist and pass the Phase 66 failure-regression audit.
- FM15 and FM16 are registered:
  too-small-document regression and artifact-list regression.
- The current checkpoint explicitly says V27 is not the final 100--200 page
  memoir.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase67_v28_longform_reader_expansion_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v28_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v28_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v28_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase67_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V28 materially improve reader-facing self-containedness without using shrink-to-safety or artifact-list regression? |
| Baseline | V27 after Phase 66: 74 pages, 17,423 words, failure-regression-audited checkpoint. |
| Primary criterion | V28 adds substantive body prose to named reader gaps and rebuilds; the objective-delta audit identifies chapter-level reader gains, not just page or word count. |
| Veto diagnostics | New text is mostly artifact paths, phase labels, raw lists, or governance talk; new text shrinks or removes substantive V27 body; new text overclaims final memoir/product/scientific readiness; PDF build only is treated as progress. |
| Explanatory diagnostics | Page count, word count, section scan, V27-to-V28 body expansion summary, rendered readback personas, focused tests and validators. |
| Not concluded | Final 100--200 page memoir completion, product readiness, implemented validator readiness, universal paper replication, final BGS truth, committee acceptance. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use V27 as base | Phase 66 accepted V27 with limits | Preserves repaired arc and failure-regression section | V28 could become insertion-only patchwork | Objective-delta audit must name body sections and reader gains | reviewed baseline |
| Expand six body zones | V27 readback and master-program Phase 9 gaps | These zones are the most compressed reader-facing areas | Expansion may still be too shallow | Readback must ask what a first-year reader can retell | reviewed hypothesis |
| No raw appendices | FM16 and master-program appendix cap | Prevents artifact-list regression | Evidence may be under-cited | Use selective in-body evidence references and sidecar audit | reviewed default |
| Checkpoint, not final memoir | Phase 66 limit | Avoids false completion | User may expect full final book | Result must state remaining longform gap honestly | reviewed default |

## Expansion Targets

V28 must expand body prose in these zones:

1. Scientific object background: explain BGS, DSGE, QE, lower bound, and the
   object chain for a reader without repo memory.
2. Executable witnesses: give a clearer story of pydsge, Dynare, same-surface
   matching, what matched, and what did not.
3. OBC boundary: give a more self-contained explanation of why OccBin-like and
   efficient-OBC methods can be accepted approximations while still failing
   exact official-mask validation.
4. Appendix I--L: restate each appendix lane as a scientific target, the best
   reconstruction route, remaining same-object gap, and why that still teaches
   something.
5. D447 restricted verdict: explain what the committee report did, what it did
   not do, and why the restricted positive claim is still useful.
6. Control-design bridge: connect the scientific episodes to the controller
   mechanisms in ordinary prose before implementation contracts appear.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_OBJECTIVE_DELTA_AND_READBACK_GATES
```

The main risk is fake longform repair: making V28 longer by adding file lists,
appendices, or repetitive warnings. The repair is body prose with explicit
reader payoff. The second risk is underclaiming the work into a few safe
paragraphs. The repair is to expand the six named zones enough that a reader
can retell the issue without opening V27 sidecars. The third risk is
overclaiming V28 as final. The repair is an explicit checkpoint label and
remaining-frontier result.

## Stop Conditions

Valid stops:

- V28 is built, text-extracted, audited against V27, read back with personas,
  and recorded with limits; or
- a TeX/build blocker is recorded with exact next repair.

Invalid stops:

- subplan only;
- V28 file copied but not materially expanded;
- PDF built but no objective-delta/readback evidence;
- new text is mostly artifact lists or governance ledgers;
- final memoir/product/scientific completion is claimed.
