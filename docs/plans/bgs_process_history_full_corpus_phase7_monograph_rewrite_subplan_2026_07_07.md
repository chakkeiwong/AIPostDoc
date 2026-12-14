# BGS Process-History Full-Corpus Phase 7 Monograph Rewrite Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE6_COMPLETE_OUTLINE_AND_CROSSWALK_READY_FOR_PHASE7_REWRITE
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Write the V3 reader-facing process-history monograph from the Phase 6 outline
and chapter-dossier crosswalk. Reuse useful V2 prose where it remains accurate,
but reorganize the document around the accepted dossier/lesson evidence spine.

The goal is a coherent human-readable draft, not a raw artifact archive. The
main text should tell the BGS process story and the tool-design lesson without
page-count padding.

## Entry Conditions

- Phase 4 episode dossiers are complete.
- Phase 5 lesson matrix and synthesis are complete.
- Phase 6 outline and crosswalk are complete.
- Existing V2 TeX has been inspected as prior draft material.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v3.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v3.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v3_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase7_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the accepted dossier/lesson/crosswalk spine support a coherent V3 process-history monograph draft without fake length? |
| Baseline | V2 repaired monograph plus Phase 4-6 evidence spine. |
| Primary criterion | V3 TeX follows the Phase 6 chapter sequence, cites dossier and lesson support in source comments or reader-facing notes, builds to PDF, and contains no witness-plate or raw-inventory appendix padding. |
| Veto diagnostics | Chapter written without dossier support; appendix padding; raw artifact lists as prose; unexplained internal labels; claims of final BGS truth/product readiness; PDF build failure; text extract missing; rendered text still dominated by governance labels. |
| Explanatory diagnostics | Word/line count, chapter count, PDF page count, text extraction, structure scan, nonclaim scan, readback notes. |
| Not concluded | Final perfect monograph, full historical absorption, final BGS truth, exact replication, product readiness, or universal audit-replicate capability. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Reuse V2 prose selectively | V2 is a readable repaired draft | It preserves useful human voice and avoids rewriting good material for no reason. | V2 predates full Phase 4-6 evidence spine and may preserve old structure. | V3 must follow Phase 6 chapter sequence and crosswalk. | reviewed default |
| Add dossier/lesson grounding in TeX comments and prose | Phase 6 crosswalk | Keeps evidence trace without cluttering reader-facing text. | Comments could substitute for explanation. | Rendered text must still be readable without comments. | reviewed default |
| Keep appendices short | User instruction and Phase 6 plan | Prevents witness-plate/page-count padding. | Some useful evidence may need a sidecar. | Appendices limited to timeline, glossary, and cross-reference. | reviewed default |
| Build with latexmk locally | Existing V2 build path | Same local document type and packages. | Build may fail on TeX syntax. | Run `latexmk -pdf` and extract text after writing. | reviewed default |

## Skeptical Plan Audit

Verdict:

```text
PHASE7_PLAN_PASS_READY_FOR_REWRITE_WITH_NO_PADDING_GUARD
```

The main risk is to copy V2 wholesale and call it V3. The repair is to require
the Phase 6 chapter sequence and crosswalk support.

The second risk is to write a long document by adding appendices. The repair
is to keep only three short human-readable appendices and preserve raw
inventory/matrix files as sidecars.

The third risk is to turn evidence comments into reader-facing jargon. The
repair is to keep internal IDs mostly in source comments or compact
cross-reference material and explain the economics/process in ordinary
language.

## Required Checks And Reviews

- Check V3 TeX contains the ten Phase 6 chapter titles.
- Check V3 TeX contains no witness-plate or raw inventory appendix.
- Check every main chapter has dossier/lesson support comments or notes.
- Build PDF with `latexmk -pdf`.
- Extract PDF text with `pdftotext`.
- Scan text for nonclaims and forbidden overclaims.
- Write Phase 7 result with page count, build status, and remaining readback
  needs.

## Forbidden Claims And Actions

- Do not claim final BGS truth, exact full replication, exact Appendix I-L
  same-object replication, exact OBC validation, product readiness, or
  universal audit-replicate capability.
- Do not add raw artifact inventories, page images, or witness-plate dumps.
- Do not edit BGS source model, YAML, data, or final scientific report files.
- Do not make the appendix exceed the short human-readable support role.

## Handoff Conditions

Proceed to Phase 8 only after:

- V3 TeX exists;
- V3 PDF builds;
- V3 text extract exists;
- Phase 7 result records checks and nonclaims.

## Stop Conditions

Valid stops:

- Phase 7 artifacts are complete and Phase 8 rendered readback is next;
- TeX build has a genuine blocker after focused repair attempts;
- a PI decision is required about narrative scope or claim boundary;
- the declared execution budget is exhausted with exact unfinished chapters
  listed.

Invalid stops:

- one chapter is written;
- V2 was copied without crosswalk reorganization;
- TeX source exists but PDF build/text extract is missing;
- a PDF builds but readback needs are not recorded.
