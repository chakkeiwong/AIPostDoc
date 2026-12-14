# BGS Hierarchy And Page-Readability Repair: Final Comparison

Date: 2026-08-01

Status: `candidate_built_human_reader_pending`

## Result

The isolated candidate now has a coherent visible hierarchy, substantive
bodies for all 31 numbered chapters, and a completed rendered-page review for
all 507 physical pages.  Chapter-like bridge text has an explicit owner.  In
particular, `The Complete Applied Derivation Before The Diagnosis` is an
opening section inside Chapter 16 rather than an apparent chapter peer, and
Chapters 26--28 and their sections appear in the contents.

The page review found and repaired 20 orphan-heading or separated-teaching-unit
defects.  The final reviewed ledger contains no unresolved rendered-review
row.  This is an author-side hierarchy and page-boundary result, not a panel
reader verdict and not a new mathematical revalidation.

## Reader Standard Preserved

The target reader is a technically serious chemist, physicist, or researcher
who can read equations but does not begin with DSGE vocabulary.  The required
teaching sequence remains:

```text
QE puzzle
-> economic object
-> reason the object is needed
-> staged derivation
-> interpretation and limiting case
-> source/code consequence
-> next necessary question
```

No repair was authorized merely to reduce page count.  A scientific paragraph,
equation, limitation, source qualification, or figure could not be removed to
improve the hierarchy or pagination.

## Bound Artifacts

- Protected baseline PDF:
  `docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_repaired_2026_08_01.pdf`
- Protected baseline PDF SHA256:
  `b79674f7ba036f729012a129488ac8d880e1f056a9006006c2953bf7def67b27`
- Candidate PDF:
  `docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01.pdf`
- Candidate PDF SHA256:
  `1569a934fb70c685bcb2c7cc037f756f0b2ea94eac07ed47f466223c49e0e91c`
- Candidate root TeX SHA256:
  `1b2ba5732f0bc56d9334d932be55e230797938de1587f17de0ee49aa7ce4df01`
- Candidate main source SHA256:
  `b9f5ffe00d755dc66286e1fa68d28ae6e0d637b773a4726da1fe6e1f9316335d`

## Hierarchy Repair

The active route has seven scientific Parts plus a reference guide.  Numbered
Chapters 1--31 appear in order.  The issue chapters remain the scientific
center of the report:

- Chapter 19: mathematical and theoretical issues in the BGS paper and
  appendices;
- Chapter 20: pydsge bugs, runtime issues, and their mathematical causes;
- Chapters 21--28: computed objects, implementation, numerical evidence,
  published objects, and the detailed evidence needed to assess the issues;
- Chapter 29: what the computations teach;
- Chapter 30: where the reconstruction still breaks; and
- Chapter 31: the conclusion returned to the opening purchase.

The final ownership decisions are:

| Former apparent peer | Final owner |
| --- | --- |
| `Follow One Purchase, Not Two Papers` | Part II opening |
| `The Constraint Is a Forecast About a Path` | Part III opening |
| `The Same Mechanism In The Source Models` | source-led foundation opening |
| `From Published Rows to Candidate Models` | Part IV opening |
| `The Complete Applied Derivation Before The Diagnosis` | Chapter 16 opening section, with its complete explanatory paragraph |
| `Where To Look For The Problems` | Part V opening |
| `The Evidence That Can Distinguish The Candidates` | Part VI opening |
| `From The Calculations Back To The QE Question` | section before the committee conclusion |
| archive and verification introductions | sections inside their owning reference layer |

Chapters 26--28 were already substantive in the rendered body, but an
archive-only contents suppression hid them.  The suppression is now
conditional, so the contents shows Chapter 26 at printed page 393, Chapter 27
at 416, Chapter 28 at 448, and Chapter 29 at 456.

## Page-By-Page Review

The PDF was read in document order in rendered segments of no more than six
pages.  Contact sheets were used only to navigate.  Suspected pages, every
Part and chapter boundary, equation-dense breaks, full-page figures, the
conclusion, the notation guide, and the bibliography were inspected at
readable or full resolution.  After each repair the affected pages and the
downstream Part/chapter boundaries were rechecked.

The machine diagnostic is preserved separately from the rendered judgment:

| Final rendered disposition | Pages |
| --- | ---: |
| `confirmed_defect_repaired` | 20 |
| `acceptable_page_break` | 103 |
| `not_a_defect` | 384 |
| unresolved | 0 |

The 103 acceptable page breaks are ordinary prose, derivation, contents, or
reference continuations whose reader meaning is present before the page turn.
The 384 no-defect pages include intentional title pages and Part dividers,
chapter openings with body text, equations with their local motivation and
interpretation, attached figures and captions, reference tables, and the
bibliography.

### Repaired Page Boundaries

| Final physical page | Printed page | Repaired teaching unit |
| ---: | ---: | --- |
| 24 | 11 | `From productive services to the cost of one more unit` |
| 30 | 17 | `When separate decisions have to fit together` |
| 91 | 78 | `A singular block can be a coordinate problem` |
| 96 | 83 | `From Bank Net Worth to the Cost Channel` |
| 125 | 112 | `GK2013 Section 3: Production Sector, Government, And Equilibrium` |
| 143 | 130 | `SW equations (12) and (13): wage markup and wage dynamics` |
| 207 | 194 | `C.69--C.85 carry valuation into aggregates and data` |
| 208 | 195 | `The Finite Candidate Questions` |
| 228 | 215 | `Active Liquidity Remains A Model Question` |
| 245 | 232 | `Direct Household Holdings` |
| 258 | 245 | `BGS Policy, Lower Bound, QE, And Measurement` |
| 273 | 260 | `BGS Linearized Financial Block` |
| 284 | 271 | `A Local Test For Discount-Factor And Entrant-Net-Worth Choices` |
| 350 | 337 | Section 19.3 and `C.79 has a sign and coefficient-name conflict` |
| 399 | 386 | `Which model is being compared?` |
| 409 | 396 | `Limited-B16 Posterior Interpretation` |
| 472 | 459 | `The exact lower-bound test fails` |
| 474 | 461 | `Best-available reconstruction of Appendices I--L` |
| 482 | 469 | `Second Break: Bank Valuation, Entrant Funds, and the Long Bond` |
| 484 | 471 | `Third Break: Liquidity, Interest Rates, Wages, and Observations` |

The last repair was Section 19.3.  Before repair, printed page 336 ended with
the parent section heading and printed page 337 supplied the motivating
question and derivation.  After repair, printed page 336 ends the entrant-base
discussion, while printed page 337 contains Section 19.3, subsection 19.3.1,
the question, bond-payoff diagram, level-return equation, sign interpretation,
and source boundary as one unit.

## Preservation Comparison

| Check | Protected baseline | Final candidate | Verdict |
| --- | ---: | ---: | --- |
| PDF pages | 512 | 507 | layout and hierarchy changed; not used as a quality metric |
| Extracted words | 205,703 | 207,976 | 2,273 more words, so the shorter pagination is not content compression |
| Auxiliary labels | 1,231 | 1,231 | preserved |
| Displayed-math starts across candidate source files | 1,523 | 1,523 | preserved |
| Visual placements | 269 | 269 | preserved |
| `includegraphics` calls | 54 | 54 | preserved |

The five-page reduction comes from removing duplicate hierarchy entries,
demoting bridge headings to their true structural level, and page reflow.  It
does not reflect scientific summarization.

### Deleted-Line Classification

Every deletion in the protected-baseline-to-candidate TeX diff was inspected.
The deletions fall into the following classes:

- old candidate-namespace paths replaced by isolated candidate paths;
- `chapter*` bridge wrappers replaced by Part openings or owned sections;
- duplicate manual `addcontentsline` commands removed from already numbered
  chapters;
- archive contents suppression disabled for reader-facing Chapters 26--28;
- route-order conditionals used to place detailed evidence before its
  interpretation;
- `The Complete Applied Derivation Before The Diagnosis` moved intact, with
  its explanatory paragraph, into Chapter 16; and
- the premature sentence `The scientific journey ends here` replaced because
  detailed evidence still follows.

No scientific prose, displayed mathematics, source qualification, limitation,
figure, or evidence conclusion was deleted.  The preserved label, display,
visual, graphic, and extracted-word counts independently support this source
inspection.

## Build And Navigation Checks

`latexmk -pdf -interaction=nonstopmode -halt-on-error` completed after two
passes and produced the 507-page PDF.  The final log contains no fatal error,
undefined control sequence, undefined-reference warning, duplicate-label
warning, destination collision, or overfull-box finding.  Underfull-box
messages remain in a few narrow evidence-table cells; rendered inspection did
not find clipping.

The current raw diagnostic records the candidate path and all 507 pages.  The
rendered review, whole-document inventory, and hierarchy inventory bind to the
same 507-page PDF SHA256.  The latter two are marked
`claim_scope: not_reviewed`: they inventory the current source and PDF but do
not impersonate completed scholarly judgment.

## Four Ledgers

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | The reported empty/detached chapters, orphan bridge hierarchy, and 20 confirmed page-boundary defects are repaired. Human whole-report acceptance remains pending. |
| Mathematical integrity | All equation displays and labels were preserved. This pass did not independently rederive the report's mathematics. |
| Source fidelity | Source statements, candidate/inference boundaries, limitations, and issue verdicts were preserved; deleted-line inspection found only structural relocation or replacement. |
| Typography and rendering | All 507 pages received a page-specific rendered disposition; no unresolved orphan row, clipping, detached caption, or unacceptable page-boundary defect remains in this pass. |

## Evidence Files

- Raw page diagnostic:
  `page_readability_audit_2026_08_01.json` and
  `page_readability_audit_2026_08_01.md`
- Final rendered page review:
  `page_readability_reviewed_2026_08_01.json` and
  `page_readability_reviewed_2026_08_01.md`
- Current source/PDF inventories:
  `whole_document_audit_current_2026_08_01.json`,
  `hierarchy_current_2026_08_01.json`, and
  `hierarchy_current_brief_2026_08_01.md`

The older files named `whole_document_audit_final.json` and
`hierarchy_final.json` bind to an earlier pagination state and are superseded
by the dated current inventories above.

## Remaining Boundary

The candidate is ready for a genuine continuous human read, but this pass does
not establish reader pleasure, full mathematical correctness, or panel
acceptance.  The correct status is therefore
`candidate_built_human_reader_pending`.
