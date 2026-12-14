# BGS Process-History Phase 20 Subplan: V8 Split Architecture

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Reorganize V7 into V8 with a clearer document architecture:

- a shorter themed process-history part;
- several tool-design chapters derived from the BGS lessons;
- a compact reference part.

The objective is structural clarity, not more bulk.

## Entry Conditions Inherited From Phase 19

- V7 TeX, PDF, and text extract exist.
- Phase 19 rendered readback accepted V7 with limits.
- User selected the split architecture: shorter process-history chapters with
  themes, followed by several tool-design chapters.
- Phase 20 was added to the master program before execution.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v8.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v8.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v8_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v8_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase20_result.md
```

## Required Architecture

V8 must include:

```text
Part I: Process History In Themes
Part II: Tool Design From The BGS Lessons
Part III: Compact Reference
```

Part I should group the BGS story thematically:

- replication target and evidence coverage;
- control failure and foundation spine;
- candidate worlds and executable witnesses;
- validation boundaries and appendix reconstruction;
- committee report endpoint.

Part II should include multiple tool-design chapters:

- object contracts and source/corpus gates;
- candidate tree and reconstruction engine;
- runtime bridge and validation ladder;
- stop governance and supervised execution;
- report generator and committee-readability gates.

Part III should hold compact timeline, glossary, cross-reference, and final
boundary.

## Required Checks, Tests, And Reviews

- Compile V8 with `latexmk -pdf`.
- Extract V8 text with `pdftotext`.
- Check rendered text for the three part headings.
- Check rendered text for the tool-design chapter headings.
- Compare V7 and V8 source/word/page counts as explanatory diagnostics only.
- Check that V8 says it is V8 and does not retain V7-only checkpoint framing
  in the candid note or final boundary.
- Check that all V7 nonclaims are preserved.
- Run a rendered readback review with senior PI, first-year PhD student,
  future tool developer, and skeptical reviewer personas.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the V7 process-history checkpoint be reorganized into a clearer split architecture: process history plus tool design? |
| Baseline | V7 process-history monograph and Phase 19 readback review. |
| Primary pass criterion | V8 contains the required part split, tool-design chapters, PDF/text build, and readback acceptance with nonclaims preserved. |
| Veto diagnostics | Only title/metadata changed; no real part split; tool-design remains a single undifferentiated chapter; process history becomes raw chronology; nonclaims lost; PDF build failure; text extract missing. |
| Explanatory diagnostics | Source/word/page delta, part-heading scan, tool-design heading scan, readback personas. |
| Not concluded | Final memoir completion, final BGS scientific truth, product-ready audit-replicate automation, universal replication capability. |
| Preserving artifact | `full_corpus_history/phase20_result.md` plus V8 TeX/PDF/text and readback review. |

## Forbidden Claims And Actions

- Do not edit source model/YAML/data files.
- Do not claim final BGS truth or product readiness.
- Do not claim total reading of all 37,269 inventory rows.
- Do not use part headings as a substitute for reader-facing reorganization.
- Do not turn the reference part into appendix padding.

## Exact Next-Phase Handoff Conditions

Phase 20 hands off when V8 builds, text extract exists, three part headings and
tool-design chapters appear in rendered text, readback review is written, and
phase result states whether V8 is accepted with limits or blocked.

If accepted, the next frontier should be Phase 21 implementation-spec
extraction: convert Part II into concrete schemas, CLI commands, validators,
state machines, and benchmark fixtures for the automatic audit-replicate tool.

## Stop Conditions

Valid stops:

- V8 split architecture complete with PDF/text/readback/result.
- A real senior-PI decision boundary appears.
- Declared budget frontier is reached with exact remaining frontier preserved.

Invalid stops:

- Master program patched.
- Subplan written.
- V8 copy created but not structurally split.
- Part headings inserted but tool-design chapters remain undifferentiated.
- PDF builds before readback.

## Skeptical Plan Audit

Verdict:

```text
PHASE20_PLAN_AUDIT_PASS_SPLIT_ARCHITECTURE_GATE
```

The plan directly addresses the user's architecture decision. The baseline is
V7. The primary criterion is structural and reader-facing: part split plus
multiple tool-design chapters. Page count and word count are explanatory only.
The plan preserves nonclaims and remains in the document-writing lane, so no
source model, YAML, data, runtime, or scientific truth boundary is crossed.

Execution may proceed.
