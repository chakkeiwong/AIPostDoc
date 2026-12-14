# AI Junior PI R1 M16 Whole-Document Audit Result

Date: 2026-07-22

Status: `author_repaired_with_limits_semantic_evidence_gate_open_independent_reader_pending`

## Mission Scope

The product mission is to build and validate AI Junior PI as a generic
research-autonomy system that can take a broad topic through a coherent,
technically serious research program and return a human-readable report. The
industry-DSGE dossier is only the developmental test. This result therefore
evaluates reusable authoring controls, not the scientific completion of the
industry-DSGE question.

The no-build gate remains active. No benchmark, DSGE/Dynare project model,
calibration, simulation, estimation, or research-question promotion was
performed.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Product question | Can the generic long-document workflow prevent local repair or structural coverage from being reported as whole-document scholarly success? |
| Developmental artifact | M16 full-content industry-DSGE literature survey |
| Primary engineering criterion | Skipped pages, skipped units/equations, stale hashes, missing regressions, unsupported anti-local verdicts, boilerplate evidence, and author-as-independent-reader claims must be rejected. |
| Primary scholarly criterion | Repairs must reach the TeX/PDF and survive complete-Part, cumulative, and document regression. Human readability remains a reader verdict, not an automated score. |
| Promotion vetoes | Compilation, page count, equation count, surface warnings, contact sheets, or author self-review cannot certify R1. |
| Nonclaims | This result does not establish R1 acceptance, scientific correctness, exhaustive literature coverage, novelty, a selected research question, a benchmark, or product readiness. |

## Tool Gaps Found And Closed

### Gap 1: Whole-document coverage was optional

The original workflow permitted an agent to call overlapping visual slices a
complete review. `scripts/scholarly_whole_document_audit.py` now requires an
exact page inventory, ordered normal-resolution reading segments, complete
heading/equation coverage, hash binding, and explicit claim scope.

### Gap 2: Equation displays were undercounted

The first surface helper ignored `\\[...\\]` displays. The reusable surface
helper now counts line-anchored bracket displays, and a regression test prevents
LaTeX line-break options such as `\\[0.35em]` from being mistaken for display
math. M16 has 118 displays under both inventories.

### Gap 3: Boilerplate evidence could satisfy nonempty fields

The M15 v1 ledger passed syntactic checks while using title-substitution
sentences such as “The reader arrives at [heading] after the preceding argument
unit” and generic equation assurances. This was a real product defect, not a
scholarly success. The v2 validator now rejects known substitution templates,
requires a substantive rationale for every removal/swap/entry/exit/promise/
distinct-contribution verdict, rejects very short evidence, detects excessive
identical evidence across rows, and revalidates a frozen diagnosis under the
current contract before a final-candidate claim.

### Gap 4: Surface diagnostics could be mistaken for human reading

The skill and validator now state that contact sheets, page presence, counts,
compilation, and warning output are diagnostic only. The author-run endpoint is
`author_repaired_and_regressed_independent_reader_pending`; an author cannot
satisfy the independent-reader or PI boundary.

### Gap 5: Local repairs had no cumulative regression requirement

The generic ledger requires every Part, every two-Part cumulative span, and the
complete document to be reread against current TeX/PDF hashes. The M16 result
records those regressions as the required evidence surface; it does not promote
them into a readability score.

## M16 Artifact

| Artifact | Evidence |
| --- | --- |
| TeX | `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_whole_document_m16_2026_07_22.tex` |
| PDF | `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_whole_document_m16_2026_07_22.pdf` |
| TeX SHA-256 | `3d12c2de352b702c886ace0a20f36f837752b422530ab0b7c0f479af324965aa` |
| PDF SHA-256 | `aa598417570603f31a433428eb36c189a2680b5613f46bddb22f449c8ff10e8d` |
| Pages | 117 |
| TeX lines / approximate words | 7,131 / 43,471 |
| Structural inventory | 190 headings/argument units, 118 displays |
| Rendered evidence | `/tmp/m16-whole-read/rendered/page-001.png` through `page-117.png`; normal-resolution PNGs are 1275x1651 |
| Extracted text evidence | `/tmp/m16-whole-read/text/page-001.txt` through `page-117.txt` |

M16 preserves the full technical dossier. Its shorter pagination relative to M15
comes from recomposition and lighter routine callouts, not deletion of the
source-rich content.

## Reader-Facing Repair Findings

The six M15 findings were repaired in the M16 TeX and checked in the rendered
artifact:

1. Part II now orders the empirical units as within-firm incidence, cross-country
   aggregation, then dynamic uncertainty/inaction, with cumulative transitions.
2. Part VI now frames itself as integration of the complete corpus; the
   fifteen-source table is explicitly a core map rather than the full corpus.
3. The source roll-call in Part VI is recomposed into common mechanism,
   empirical object, measurement boundary, and quantitative meaning sections.
4. Routine bridge/finding/veto boxes are visually lighter; Part checkpoints and
   final decision boxes remain prominent.
5. The malformed page-69 phrase is repaired to “a real-time procurement-timing
   arm”.
6. Equations (113)--(114) now render `\\mathbf a(\\alpha)` rather than literal
   `mathbf a`.

The sequential rendered read also confirms that the opening states the
phenomenon, stakes, aggregate blind spot, competing mechanisms, answer target,
framework payoff, and no-build boundary before the technical route. The final
pages return to the public-order puzzle, distinguish the recommended fiscal
question from the uncertainty alternative, and leave the PI decision explicit.

## Remaining Scholarly Findings

### F-M16-EVIDENCE-QUALITY

The M15 v1 ledger cannot be reused as M16 evidence because its semantic fields
are boilerplate despite being nonempty. The v2 contract correctly rejects it.
This means the M16 author audit is not yet a validated whole-document scholarly
ledger. No readability or R1 claim is made.

### F-M16-PART-VI-DENSITY

Part VI is conceptually more cohesive than M15, but pages 89--97 still require
the reader to traverse a dense core-source table and 28-disagreement inventory
before reaching the model-family, shock, outcome, and decision maps. This is a
reader-interface limitation, not a reason to delete the technical inventory.
It requires either a human reader's positive judgment that the layered structure
is usable or a future reader-facing recomposition that preserves all detail.

### F-M16-SURFACE-CANDIDATES

The deterministic surface audit reports four repeated-word candidates and three
space-before-punctuation candidates. These are inspection candidates only; they
are not automatically defects. It also reports long sentences in synthesis and
decision passages. The rendered audit did not convert these candidates into a
style score or automatic rewrite.

## Standards Audit

| Standard | Verdict | Evidence / limit |
| --- | --- | --- |
| Mission alignment | `pass` | Work changed generic whole-document controls; industry-DSGE remains a test. |
| No-build gate | `pass` | No benchmark/model authoring, calibration, simulation, estimation, or promotion. |
| Motivation contract | `author evidence positive` | M16 pages 1, 5--8 state phenomenon, blind spot, consequence, competing explanations, answer target, framework payoff, and boundary. Human verdict pending. |
| Cumulative spine | `author evidence positive_with_density_limit` | Part transitions and Part VI synthesis were repaired; Part VI inventory density remains open. |
| Local transition control | `tool pass` | Whole-document skill requires entry/open question/prior insufficiency/new object/exit state; M16 page evidence was read sequentially. Semantic ledger re-entry remains required under v2. |
| Equation coverage | `tool pass` | 118 displays inventoried; bracket-display undercount fixed; full exposition judgments still require non-boilerplate ledger evidence. |
| Source/mathematical fidelity | `not certified` | M16 preserves source/result/inference/open-question boundaries, but no automated or author audit certifies all 118 equations as mathematically correct. |
| Typo/rendering interface | `pass_with_candidates` | Build succeeds; labels and reference targets are clean; the six concrete M15 defects are fixed; surface candidates remain. |
| Part regression | `not yet validator-certified` | Rendered author regression was performed, but the v1 ledger evidence is rejected by the v2 semantic-quality veto. |
| Independent reader | `pending` | No independent low-context reader supplied a verdict. |
| PI decision | `pending` | No PI acceptance or research-question decision supplied. |
| R1 milestone | `in progress` | M16 is materially improved author evidence, not an accepted literature survey. |

## Verification Commands

The following checks pass:

```text
pytest -q tests/scholarly_harness/test_whole_document_audit.py tests/scholarly_harness/test_scholarly_surface_audit.py
12 passed

python3 -m py_compile scripts/scholarly_whole_document_audit.py
python3 -m py_compile tests/scholarly_harness/test_scholarly_surface_audit.py
python3 docs/AIpostdoc/validate_mission_control.py
accepted: true
```

The surface helper reports 118 equation environments after the generic
bracket-display repair. The original initialized M16 ledger is intentionally
rejected because it contains no reader evidence; the original M15 diagnosis
ledger is preserved as historical v1 evidence and is intentionally rejected by
the new v2 semantic-evidence contract.

## Decision And Next Frontier

Decision: `M16_REPAIRED_ARTIFACT_ACCEPTED_AS_DEVELOPMENTAL_EVIDENCE_ONLY`.

The generic program closed several enforceable tool gaps and reached the actual
reader-facing M16 artifact. It did not close the irreducibly human readability
question, and it discovered a further enforceable gap in the first ledger
implementation. The correct next frontier is not another local M16 prose patch
or a shorter report. It is:

1. construct a genuine v2 M16 diagnosis ledger with unit-specific judgments,
   non-boilerplate anti-local rationales, and current-hash evidence;
2. map every M15 repair and the Part VI density finding to that ledger;
3. rerun Part, cumulative, and complete-document regressions under v2;
4. obtain an independent low-context reader verdict; and
5. stop at the PI research-question decision, preserving the no-build gate.

Until those steps occur, the honest claim is `author_repaired_with_limits`, not
`R1_ACCEPTED`.
