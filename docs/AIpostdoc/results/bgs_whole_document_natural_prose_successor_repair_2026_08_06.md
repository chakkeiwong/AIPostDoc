# BGS whole-document natural-prose successor repair

Date: 2026-08-06

## Decision

The frozen 2,775-row diagnosis was applied to an isolated successor. The
successor builds successfully and preserves the protected August 2 baseline.
This is an implemented and rendered candidate, not a human readability or
scientific acceptance verdict.

| Ledger | Status | Evidence | Boundary |
| --- | --- | --- | --- |
| Engineering correctness | pass | 815 repair rows applied transactionally; `latexmk` completed; 522-page PDF emitted | first-pass warnings are ordinary unresolved references/citations from the source route; no fatal build error remains |
| Source fidelity | pass | baseline PDF and v7 ledger hashes unchanged; 273 labels and 10 citation keys retained; 2 local review-serialization adjudications recorded | the review partition remains author diagnosis, not independent review |
| Mathematical/source repairs | pass for recorded repairs | D140 draw-series formula and regime-margin inequality rows appear in successor source/PDF; exact source equations and qualifications preserved | the repairs do not establish the full BGS model or exact published equilibrium path |
| Typography/rendering | pass for inspected samples | opening pages and technical pages around the D140/regime repairs rendered without clipping or broken callouts; page diagnostic surface created for all 522 pages | 212 diagnostic pages remain nominated for broader rendered inspection |
| Human acceptance | pending | independent reader and PI verdicts were not supplied | naturalness, pleasure in reading, and final acceptance remain open |

The frozen baseline paragraph ledger is not reused as a claim about the
successor's new physical-page mapping. A fresh instrumented candidate inventory
and full paragraph reconciliation remain a follow-up task because the repair
expanded pagination from 515 to 522 pages.

## Frozen baseline

- PDF: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_2026_08_02.pdf`
- PDF SHA-256: `eb386fbe7b0ce6aa60ca32f1b2f00b83a552892d67c6a015a35ed26a792dc2e7`
- Ledger: `docs/AIpostdoc/finalBGS/bgs_whole_document_natural_prose_audit_2026_08_02/restart_v7/baseline_paragraph_ledger_v7.jsonl`
- Ledger SHA-256: `67f95536c985df9b340216050d469450f687be80a912d81972a23eda29a9cda2`

The authoritative diagnosis contains 1,960 `fine`, 815 `revised`, and zero
`unresolved` rows. The baseline remains byte-identical.

## Successor artifacts

- Entry TeX: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06.tex`
- Forensic source namespace: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06/`
- Technical source namespace: `docs/AIpostdoc/finalBGS/bgs_math_notation_repaired_successor_2026_08_06/`
- PDF: `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_successor_2026_08_06.pdf`
- PDF SHA-256: `a65a7285046f0bc992e217fc3608e5929f1af2c0612bedac1b1f4694fe8d9480`
- Repair map: `docs/AIpostdoc/finalBGS/bgs_whole_document_natural_prose_audit_2026_08_02/restart_v7/frozen_repair_map_v7.jsonl`
- Repair-map SHA-256: `09c530e16ac7bcd1d0effe5ab056df0c1da428d292ab6e4da13aadcc001d170`
- Page diagnostics: `docs/AIpostdoc/finalBGS/bgs_whole_document_natural_prose_audit_2026_08_02/restart_v7/successor_page_diagnostics_2026_08_06.json`

The successor has 522 pages because prose repairs changed pagination. Page
count is descriptive only and is not a promotion metric.

## Repairs of scientific significance

- `P02571` replaces the incorrect time-average display with the across-draw date series, `D=2,000`, quarterly inflation scale `4`, unit scales for investment and consumption, and outcome-specific extrema over 2004Q4--2019Q4.
- `P02616` restores the lower-bound conditions `m_t <= 0` for binding dates and `m_t > 0` for slack dates.
- The other repairs are paragraph-specific analytical-prose or visual-callout repairs; numbers, citations, equations, source boundaries, replay/validation distinctions, and appendix limitations were retained.

Two review serialization defects were corrected locally and recorded in the
repair map: `P01191` had duplicated an existing `enumerate` opener, and
`P02722` carried the neighboring visual after-caption under a question ID.

## Verification

- `latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_forensic_opening_repaired_successor_2026_08_06.tex`: pass.
- Second `latexmk` pass: no work required; pass.
- Source labels: 273 baseline, 273 successor, zero removed.
- Citation keys: 10 baseline, 10 successor, zero removed.
- Fragment checks: all 815 authorized replacement fragments occur exactly once in the successor.
- Old protected namespace references in successor TeX: zero.
- Baseline PDF hash after build: unchanged.
- Baseline ledger hash after build: unchanged.
- Rendered samples inspected: opening physical pages 2--8; successor pages 467--489, including the D140 draw-series and regime-margin passages.

## Non-claims

This result does not establish human naturalness, pleasurable reading,
independent-reader acceptance, PI acceptance, exact replication of the full BGS
model, posterior convergence, or an exact admissible lower-bound equilibrium
path. The successor is a validated candidate for those next review boundaries.
