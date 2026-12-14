# BGS Process-History Phase 60 Subplan: V23 Short-Themed Chapters And Tool-Design Architecture

Date: 2026-07-08

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Produce V23 by reshaping V22 into a clearer book architecture:

- split the process history into shorter chapters with one human theme each;
- remove reliance on act labels as the reader's main navigation;
- add an explicit chapter architecture for tool design, where each design
  chapter states the problem, the BGS lesson, required tool behavior,
  evidence object, and boundary;
- preserve V22's evidence traceability without bringing raw sidecars into the
  main text.

## Entry Conditions Inherited From Previous Phase

- V22 TeX/PDF/text exist and passed local checks.
- V22 compact reference is prose rather than a dense table.
- V22 still carries act dividers and a long chapter sequence whose design can
  feel more like work-history drift than a shaped history.
- No authorization exists for public retrieval, fresh runtime, model-file
  edits, product-readiness claims, or fresh-pilot launch.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v23.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v23.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v23_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v23_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase60_result.md
```

## Required Checks, Tests, And Reviews

- Build V23 with `latexmk -pdf`.
- Extract rendered text with `pdftotext`.
- Scan the chapter spine to confirm:
  - no `Act I`--style chapter dividers remain as main navigation;
  - process-history chapters are short named themes;
  - tool-design chapters are explicit design chapters.
- Scan V23 TeX and text for stale current-version `V22`/`V21` language.
- Scan for forbidden overclaims around product readiness, universal
  replication, fresh-pilot launch, runtime/public retrieval, automatic
  derivation, committee readiness, and final BGS truth.
- Run `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Run both mission-control validators.
- Write a rendered readback as senior PI, first-year reader, future tool
  developer, and skeptical reviewer.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V23 make the process-history/tool-design book feel deliberately structured, with shorter thematic process chapters and clear design chapters? |
| Baseline | V22: readable compact reference, but act dividers and long chapter flow still make the book feel less deliberately shaped than requested. |
| Primary criterion | V23 builds, extracts, removes act-style navigation, preserves a short-themed history spine, strengthens explicit tool-design chapter structure, and passes rendered persona readback with limits. |
| Veto diagnostics | Rewrite only renames V22; act dividers remain as main navigation; tool design remains a list of surfaces without design logic; sidecar provenance floods the main text; overclaim language appears; PDF build fails. |
| Explanatory diagnostics | Chapter-spine scan, stale-version scan, forbidden-claim scan, page/word count, persona readback notes. |
| Not concluded | Product readiness, universal replication, final BGS truth, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, or committee readiness. |

## Skeptical Plan Audit

Verdict:

```text
PHASE60_PLAN_PASS_WITH_NO_PADDING_GUARD
```

The obvious failure would be adding more pages while leaving the reader with
the same hidden structure. This phase therefore changes the architecture
first: navigation, chapter names, and tool-design chapter contracts. Added
prose must either teach the process history or specify a tool-design behavior.
Raw evidence remains in sidecars.

## Forbidden Claims And Actions

- Do not claim product readiness or universal replication.
- Do not claim public retrieval, runtime execution, automatic derivation,
  fresh-pilot launch, committee readiness, or final BGS truth.
- Do not edit source model, YAML, data, or runtime package files.
- Do not move raw artifact ledgers into the main text as page filler.
- Do not erase provenance needed to verify the story.

## Exact Next-Phase Handoff Conditions

If V23 passes, the next safe frontier is one of:

- V24 reader-comprehension expansion for any remaining opaque chapters; or
- a protected fresh-pilot authorization packet if the PI chooses to move from
  local design-memory work to public retrieval/runtime work.

## Stop Conditions

Valid stops:

- V23 builds, extracts, scans pass, readback/result/state are written, and the
  next frontier is explicit.
- A material build/test/validator failure remains after focused repair.
- A fresh public retrieval, runtime, product-readiness, or publication
  decision is required.

Invalid stops:

- the plan file exists but the TeX is unchanged;
- the PDF builds but act-style navigation remains the real reader structure;
- tool-design chapters still read like a surface inventory;
- the next safe edit is known.
