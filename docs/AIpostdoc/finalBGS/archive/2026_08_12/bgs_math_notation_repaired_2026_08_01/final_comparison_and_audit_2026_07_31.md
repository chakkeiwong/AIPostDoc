# BGS Continuous Single-Volume Comparison And Audit

Date: 2026-07-31

Status: `candidate_built_human_reader_pending`

## Candidate Pair Compared

| Artifact | Pages | Extracted words | Role |
| --- | ---: | ---: | --- |
| Previous reader route | 203 | 80,203 | Causal route, issue chapters, computational interpretation, committee conclusion |
| Previous checking companion | 312 | 123,164 | Source-led derivations, detailed computational evidence, published objects, technical records |
| New continuous report | 515 | 207,367 | One reader-facing report containing the complete route and checking material |

The new report is not presented as a shorter document. Its 515 pages are the
content-preserving combination of the previous 203-page route and 312-page
companion, with route framing and duplicated transition material changed. The
new candidate adds about 4,000 extracted words, chiefly bridge prose and the
continuous-route introductions.

## What Changed

The new route is:

```text
QE puzzle and accessible foundations
-> causal bank, capital, and lower-bound mechanism
-> complete source-led GK/SW/OccBin/efficient-OBC derivations
-> applied BGS reconstruction and candidate branches
-> complete Appendix C derivations
-> BGS paper mathematical issues
-> pydsge bugs and mathematical causes
-> detailed computational and published-object evidence
-> return to the QE question
-> committee conclusion
-> reference and provenance lookup material
```

The previous pair made the reader choose between a 203-page argument and a
312-page verification companion. The new report puts the detailed derivations
and evidence in the same route before the conclusion. They are introduced at
the point where the reader needs them, with prose stating the question they
answer and the consequence they carry forward.

The new candidate adds three explicit reader-facing bridges:

- `The Same Mechanism In The Source Models`, after the causal mechanism;
- `The Complete Applied Derivation Before The Diagnosis`, after the BGS
  candidate route; and
- `The Evidence That Can Distinguish The Candidates` followed by `From The
  Calculations Back To The QE Question`, before the conclusion.

The inherited computational introductions were rewritten so they no longer say
that their material comes after the verdict. The source-led route, evidence
record, and introduction were also corrected wherever they described a
post-verdict archive that is now part of the pre-verdict argument.

## Content Preservation

The root source inventory is preserved:

- displayed equation starts: 288 before and 288 after;
- unique equation labels: 272 before and 272 after;
- source citations in the root: 12 before and 12 after;
- no duplicate labels in the final source;
- the BGS paper mathematical-issues chapter is present as Chapter 19;
- the pydsge issues chapter is present as Chapter 20;
- the detailed evidence chapters are present as Chapters 22--26;
- the committee conclusion remains after the evidence, as Part VII;
- the notation and equation guide remains after the conclusion as lookup
  material.

No source equation, paper issue, pydsge issue, numerical evidence family, or
published-object section was removed to obtain the comparison.

## Rendered Artifact Audit

The new PDF was built with `latexmk -pdf -interaction=nonstopmode
-halt-on-error`. The final build produced 515 pages and no fatal LaTeX error,
undefined-reference warning, multiply-defined-label warning, or overfull-box
warning. The deterministic surface audit was run on the actual root source; it
reports 272 headings, 479 equation-like environments including included-source
displays, 272 labels, and 27 figures. Its unlabeled-display and unreferenced-
label findings are diagnostic inherited source patterns, not evidence that the
new route deleted equations.

Rendered boundary slices were inspected at:

- opening and table of contents;
- the lower-bound derivation transition;
- the source-led foundation transition;
- the paper mathematical-issues chapter;
- the pydsge issues and implementation chapters;
- the detailed evidence and technical record;
- the bridge back to the QE question;
- the committee conclusion; and
- the reference guide and bibliography.

The pages show the intended hierarchy and no clipping or broken equations at
the inspected boundaries. Dense technical pages remain dense; they are now
preceded by a statement of the question they answer and followed by an
interpretation rather than being presented as an unexplained second volume.

## Four-Ledger Verdict

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | Material route improvement: derivations and evidence are encountered in the same document at the point of need. Continuous human reading is still pending. |
| Mathematical integrity | Equation and label inventories preserved. No new mathematical rederivation was asserted by this editorial recomposition. |
| Source fidelity | Paper, appendix, code, replay, posterior, and exact-regime evidence remain separated and target-specific. |
| Rendering | Final 515-page PDF builds cleanly; boundary pages were rendered and inspected. |

## Remaining Boundary

This candidate is not human-panel acceptance. A fresh Codex or Claude read can
identify further interruptions, but it cannot substitute for the intended
reader's continuous judgment. The correct current label is
`candidate_built_human_reader_pending`.
