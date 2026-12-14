# Tail final changed-page regression

Date: 2026-10-23. Reviewer: `/root/monograph_tail_review`.
Disposition: frozen-v13 rendered regression complete for the reviewed tail
windows; not release acceptance.

## Candidate and scope

The candidate is
`build_evidence/recurrence_exec_v13/bgs_release_candidate_2026_10_21.pdf`,
532 physical pages, SHA256
`08eb8c1f8d31d2ec26074b4d9a91b33f91bd5c417671d962d1fb7e022003bd54`.
The comparator is `recurrence_exec_v10`, SHA256
`427092d9eca4d58de324210151ec6e9863d1bd27f3a08b821d82ac12e45bd4ef`.
The page map is `v10_v13_page_map.json`. It marks physical pp.502–504 as
changed or reflowed and reports identical body text, ignoring whitespace, on
pp.496–501 and 505–511. Those page-map relations are navigation evidence; they
do not establish legibility, comprehension, or mathematical correctness.

I inspected the v13 rendered pages 496–511, including all three changed pages
and their surrounding chapter ending and reference-guide transition. Earlier
v13 rendered inspections recorded for this tail are pp.364–366, 372–374,
409–414, 420–427, 432–437, 453–461, 472–482, and 500–506. The frozen v10
continuous tail read is recorded in `tail_v10_continuous_regression.md` and
covers pp.349–532 page by page; it is a baseline review, not a substitute for
the v13 checks above. Printed folios in the inspected final window are 15 less
than the physical PDF pages.

This regression asks whether the final rendered pages preserve the Chapter 30
source/runtime/evidence distinctions and whether the changed transition still
misstates the monograph's order. It does not re-derive the listed equations,
rerun the model, validate the underlying computations, or establish human
acceptance.

## Rendered findings

| Location | Finding | Disposition |
|---|---|---|
| Chapter 30 opening, physical p.502 / printed p.487 | The box now identifies Chapter 22 as the location of the opening purchase. Its final sentence reads: “These are the detailed grounds for the return to the opening purchase in Chapter 22.” This removes the earlier explicit future-facing wording, but “grounds for the return” remains indirect and can still suggest a narrative return that occurs later. | Partial repair. The correct backward destination is named, but the sentence should state directly that Chapter 22's conclusion returned to the purchase and that Chapter 30 supplies the supporting source/runtime evidence. No other navigation regression was visible. |
| Chapter 30 §§30.1–30.2, physical pp.502–504 / printed pp.487–489 | The appendix rows distinguish incomplete executable specification from a wrong equation; the liquidity zero-steady-state measurement issue; the C.75 conditional versus realized return and its downstream valuation consequences; the bank-held entrant asset base; the long-bond return sign; and post-appendix model commitments. The next section separates local reconstruction, runtime compatibility, active-liquidity model design, posterior geometry, and the role of the Dynare translation. The diagram and text render legibly. | No new local identity or rendering defect found. These are source-grounded diagnoses as presented in the manuscript; this inspection did not independently verify every diagnosis against the cited source or code. |
| Chapter 30 synthesis, physical pp.506–509 / printed pp.491–494 | The four-part result keeps the restricted candidate, public-output replay, failed exact regime validation, and partial published-result reproduction separate. The evidence requirements state what further evidence would support stronger comparisons. The final status remains that public replay is not independent exact structural replication. | No conclusion transfer or claim-boundary regression found. The D295–D386 numerical chronology on pp.507–509 is very dense; its sequence of values, candidate checks, and appendix statuses can obscure the reader-level verdicts. This is a residual readability issue, not a mathematical finding from this review. |
| Chapter 30 ending and Reference Guide transition, physical pp.509–511 / printed pp.494–496 | The conclusion ends on p.509, the Reference Guide divider is p.510, and Reference A begins on p.511. The final paragraph leaves the report's limits explicit. | No clipping or transition defect found in these rendered pages. The guide declares a lookup role distinct from the derivations in the main text. |

The most consequential reader-level distinctions survive the final rendering:
stored author-output replay is not independent structural regeneration;
local restricted-path failures do not classify stored author arrays; and
technical compatibility or posterior-geometry symptoms do not by themselves
settle the economic model. Repetition in the synthesis and evidence-requirement
section helps retrieve those distinctions, while the long dated chronology
still places a substantial recall burden on the reader.

## Verdict and limits

The changed pages render without clipping, and the technical claims continue to
identify different source rows, code paths, and evidence targets. The prior
Chapter 30 navigation finding is only partly repaired in frozen v13: the
reference now points to Chapter 22, but the wording remains indirect. A later
v14 source revision (SHA256
`c45c5f470f23ba5a3dc42e86b6dfa8f93e3843aa9df89a1d08f039e5f8e6c878`)
changes the sentence to “The conclusion returned to the opening purchase in
Chapter 22; this cross-reference supplies the source and runtime evidence
behind that return.” The v14 PDF exists (SHA256
`d7b5012b1ef3ddf78c66b4926e2c4535612f9fe038d77b2ee991928b5b8ac95d`), but its
rendered page was not part of this inspection; a v14 page check is still needed
before that source edit can close the finding.

This is a targeted tail regression with contextual pages, not a continuous
rendered reread of all 532 v13 pages, a whole-document review against
`~/python/claudecodex/policies`, a fresh mathematical/source audit, or human
acceptance that the volume reads as a coherent and pleasurable monograph. The
remaining chronology density and indirect transition should be carried into
the whole-document readability review. No manuscript or model source was
changed for this report.
