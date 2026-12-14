# BGS Reader-Journey Linear Repair: Baseline-Relative Verification

Date: 2026-08-08

Status: `one_volume_candidate_pending_independent_human_reading`

Important scope correction: this candidate is an architectural and handoff
repair, not a whole-document prose rewrite. The quantitative delta audit found
298 normalized changed TeX lines out of approximately 59,000 source lines
(about 0.5%). After removing page numbers and running headers, 384 of the first
517 candidate PDF pages are unchanged at the same position, and 387 of the 523
baseline pages have exact content matches after page-shift alignment. A reader
who samples ordinary chapters should therefore expect them to feel largely the
same. The candidate must not be described as a broad chapter-by-chapter
readability transformation.

## Comparator And Candidate

The protected comparator is the latest original reader-journey release
candidate, not the rejected shorter experiment:

- baseline PDF: `docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.pdf`
- baseline pages: 523
- baseline SHA-256: `d7476108aa741d65b0dfc17e9165f8fcff072a0f6df464848fd6c2fad573220b`
- candidate TeX: `docs/AIpostdoc/finalBGS/bgs_reader_journey_linear_repair_2026_08_08.tex`
- candidate PDF: `docs/AIpostdoc/finalBGS/bgs_reader_journey_linear_repair_2026_08_08.pdf`
- candidate pages: 517
- candidate SHA-256: `d2cb89bdfbafa781f774163d18dbbc080726217a456289c4efdbb0a6475354d8`

The candidate is one continuous volume. The baseline namespace and PDF remain
untouched.

## Reader-Facing Delta

The repair carries the unresolved economic question forward instead of opening
independent source or evidence routes:

```text
QE puzzle
-> source-led mechanism and lower-bound foundations
-> BGS rows and candidate branches
-> paper/source and runtime diagnosis
-> computed object and cross-program evidence
-> cumulative published-object evidence
-> interpretation and remaining breaks
-> one committee conclusion
```

The largest stop-start cluster was Part VI. Seven evidence chapters are now
sections 21.7--21.13 inside the single chapter `Test the BGS Candidate: From
Computed Object to Evidence`. Their equations, checks, source boundaries, and
qualifications remain in the live route.

The final boundary repair keeps `Where the Reconstruction Still Breaks` as the
last diagnostic section of Chapter 22, then opens Part VII and Chapter 23 for
the committee judgment. This prevents a Part-to-section bookmark jump and
makes the change from diagnosis to decision explicit.

## Preservation Checks

Normalized source inventories are identical to the protected baseline:

| Inventory | Baseline | Candidate |
| --- | ---: | ---: |
| `\\label` occurrences | 1,352 | 1,352 |
| `\\ref`/`\\eqref`/`\\autoref` occurrences | 415 | 415 |
| citation commands | 35 | 35 |
| displayed-equation environments | 1,337 | 1,337 |
| embedded PDF image objects | 41 | 41 |

Fresh baseline and candidate builds also emit the same live label set: 1,234
unique labels in each `.aux` file, with no label missing from or added to the
candidate. This includes 958 equation labels, 20 figure labels, 247 visual
labels, and the same chapter and Part labels. The live comparison closes the
gap that a directory-only inventory would leave if source material were present
but suppressed from the rendered route.

Required landmarks remain in extracted candidate text, including Alternative
BGS Specifications, Scientific Cross-Checks, the full source-led derivations,
Technical Numerical Record, Technical Record of Published RES Objects,
Technical Cross-Reference, the D275/D276 and D252--D255 evidence boundaries,
the D336 185-period OBC boundary, Where the Reconstruction Still Breaks, the
committee conclusion, and the notation/equation guide.

The six-page reduction is therefore attributable to removed repeated chapter
opening pages and running headers after section consolidation. It is not being
treated as evidence of completeness by page count alone; the inventory and
rendered-route checks are the preservation evidence.

## Build And Render Evidence

- fresh build directory: `/tmp/bgs_reader_journey_linear_repair_2026_08_08_verified`
- command: `latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/bgs_reader_journey_linear_repair_2026_08_08_verified bgs_reader_journey_linear_repair_2026_08_08.tex`
- final build: 517 pages, no fatal TeX error, no undefined/multiply-defined references, and no bookmark-level warning
- rendered inspection: opening pages 1--18; evidence handoffs 365--375, 416--425, 438--445, and 455--463; interpretation/diagnosis 482--490; committee landing and reference guide 500--511
- extracted-text inspection: full candidate PDF with page-specific checks at the Part VI, Chapter 22, Part VII, Chapter 23, and reference-guide boundaries

The installed surface-audit script was run from the skill package. Its report
correctly identifies itself as deterministic diagnostics only, and it inspected
the six-line wrapper rather than the expanded body. It is not used as body
coverage evidence; the source inventories, final log, extracted PDF, and
rendered pages above are the relevant checks.

## Four-Ledger Verdict

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | The major cumulative route and Part VI stop-start defect were repaired; independent whole-volume reading remains pending. |
| Mathematical integrity | No mathematical equation was changed in this structural repair; source/math correctness is not newly certified here. |
| Source fidelity | Baseline-relative labels, references, citations, equations, evidence IDs, findings, qualifications, and nonclaims remain present. |
| Typography and rendering | Fresh build and targeted rendered windows pass the inspected navigation and hierarchy checks; ordinary TeX box warnings remain diagnostic. |

This is a provisional candidate for colleague review, not a release acceptance
claim. Human reading must still decide whether the whole 517-page volume feels
smooth from beginning to end, whether captions are subordinate to the prose,
and whether any transition still makes the reader reconstruct the connection
alone.
