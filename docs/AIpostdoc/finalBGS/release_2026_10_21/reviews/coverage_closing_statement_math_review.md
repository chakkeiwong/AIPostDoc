# Review of the proposed final coverage statement

Reviewer: `math_plan_review`. Date: 2026-10-22. This reviews the evidence
description, not the forthcoming final-v8 PDF. No source edit, build, main-ledger
edit, model run or new whole-document reading is performed here.

The defensible claim is continuous rendered coverage of the whole frozen v4
across assigned consecutive ranges, followed by separately bound repair and
dependency reviews of later versions. The evidence must not be described as a
fresh continuous reading of the final v8 PDF. The old machine inventory is
incomplete even though substantial page-level and mathematical review exists
outside it.

## Actual continuous evidence

All intervals below are physical PDF page indices in integrated_v4, SHA256
`65a1031d77fe8a1ad49c40e62cd78559c73166e67ea102ff28ec1597870f0078`.
Their union is exactly pages 1–547. These reports record consecutive reading
segments and reader entry/exit states, rather than isolated spot checks.

| Pages | Reader and record | What the record establishes |
| --- | --- | --- |
| 1–83 and 193–228 | `math_plan_review`, `root_repair_continuous_render_review.md/json` | Actual rendered reading of frontmatter, Chapters 1–5 and 12–13, independent of root's implementation; source/algebra checks have their own scope. |
| 84–192 | `coverage_plan_review`, `chapters_6_11_independent_regression.md` | Actual continuous rendered Chapters 6–11 reading, independent of this reviewer's implementation, with specific independently reconstructed mathematical chains. |
| 229–347 | `fresh_release_comprehension`, `central_independent_regression.md` | Continuous central reading and issue-specific mathematical/source findings. |
| 348–547 | `chapter1_fresh_review`, `late_independent_regression_review.md` and its page manifest | Continuous late-document reading, including historical result identities, conclusions, technical material, concordances and bibliography. |

V4 was not accepted as clean: these readers found defects requiring further
repair. The historical reports retain those findings and their original hashes.
Full page coverage is evidence of what was read; it is not proof that each
equation was independently rederived or that no error remains.

## Later-version evidence and carry-forward limits

The independent Chapters 6–11 repair regression uses a separate
`reviewer_validation_v5` build, SHA256
`74fc87f2850e86d54246df4cd93f37f1f17a4c1f860bf89bbd1d52104ca2aa14`.
It closes the named follow-up repairs on that build. It must not be relabeled
as root's `integrated_v5`.

Integrated_v5 has 548 pages and SHA256
`9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`.
`root_post_v4_render_review.json` records 122 actual page inspections in 27
segments, including root's changed early pages, central repairs and consequential
repetitions. It deliberately does not claim another continuous whole-volume
reading. `final_central_continuous_review.md` separately records root's
continuous central reading and the shared figure/layout checks; root's checking
of its own RC edits is distinguished from the independent colleague review.

`late_v5_regression.md` and its manifest report 83 individually inspected late
pages. A further 120 mapped late pages have matching body text and body raster.
The excluded running headers and folios do not inherit a visual pass from that
body comparison. The whole-volume `v4_v5_page_map.json` reports 385 pages with
identical body text after removing whitespace and running furniture, and 163
changed or reflowed pages. Text equality supports carrying an old content
judgment; it does not itself prove layout or comprehension. The corresponding
v5-to-v7 map is also navigation/equivalence evidence, not a claim that its 22
changed or reflowed pages were read merely because they were detected.

The final v8 needs its own frozen hash, source/build binding, actual inspection
of changed renderings, and confirmation of consequential mathematical/source
dependencies. Any material late change reopens the affected prior judgments.
Unchanged content may retain its actual prior review with an explicit mapping;
its old reviewer and old PDF hash must remain visible.

## Structured inventory versus substantive review

At this reconciliation, `diagnosis_ledger.json` still contains:

| Inventory | Actual stored state |
| --- | --- |
| 1,394 equation rows | 269 `diagnosed` rows, comprising 202 mechanism and 67 support classifications; 1,125 `not_reviewed`/pending rows. |
| 809 unit rows | All `not_reviewed`. |
| 3,789 prose rows | All `not_reviewed`. |
| Sequential reading and regressions | No segments in this ledger, and empty/null regression fields. The actual reading records are the separate reports above. |

These unpopulated fields cannot establish that the corresponding pages were
unread; the separate reports are direct evidence that the rendered pages were
read. Conversely, those page reports cannot be used to manufacture completed
equation-by-equation or paragraph-by-paragraph adjudications. The structured
inventory remains incomplete as a structured inventory. It must not be filled
with generic pass statements or presented as a passing automated release audit.

`../issue_dispositions_math.json` now reconciles 63 specific finding IDs:
CH7-01–30, OB-01–11, ROOT-C6-01–21 and ROOT-C6-V01. Each has its own substantive
resolution, repaired-source locations, source witnesses, independent report
locations and exact reviewed targets. It retains the false-positive histories
IR7-01, IR11-01 and IR11-02. This is issue-level reconciliation, not a replacement
for the unpopulated per-equation/prose rows and not a new review of all 63 chains.

## Consequence for the closing statement

The master program's Phase 5 literally requests a complete continuous reading
of the final candidate and a consolidated ledger rebound to that candidate.
The current evidence uses an earlier complete distributed reading plus later
delta reviews and equivalence carry. If that method is used to close the
program, describe it as the actual evidence method and document the difference
from the literal final-reread requirement. Do not claim that every original
row-level gate or validator has passed. Do not turn a missing administrative
row into a scientific defect, or turn completed page reading into an invented
row-level proof.

Before final-v8 inspection, a candid statement is:

> The entire 547-page v4 manuscript received rendered review across assigned
> consecutive ranges. Later mathematical and source repairs were checked in
> separately identified builds, with focused review of changed pages and their
> dependencies. The final v8 changes still require their own verification.
> The original per-equation and prose inventory remains incompletely populated;
> review evidence is preserved in the substantive reports and issue dispositions.

After the actual final delta checks pass, replace the third sentence with
the specific final hash and the completed delta-check record. Retain the
distinction between an end-to-end earlier reading and a new uninterrupted final
reading. `release_candidate_agent_reviewed_human_acceptance_pending` is the
appropriate human-acceptance boundary only to the extent supported by those
completed checks; it does not mean error-free mathematics, a uniquely identified
BGS model, reproduced historical computations, or human approval.

## V8 addendum

`final_v8_math_delta_review.md/json` records 20 actual focused v8 page inspections and explicit Parts I–II/prefix synthesis. It preserves the v8 PDF hash `10f7717d9d73eb1b319227b2a2e181838eb030d141d774c602b0a57e08eb729c`. The small PDF36 label-box contact remains open in that version. Root has now commissioned a literal continuous reading of frozen v9 across consecutive reviewer ranges; that work must be recorded at its actual completion and cannot be inferred from this v8 addendum.

## V9 continuous-reading addendum

The literal continuous review of `integrated_v9` is now complete for this
reviewer's assigned physical PDF pages 1–192. The frozen PDF has 548 pages and
SHA256 `4edca1abef181e1da40126b9ac4f1bfd61d328806a39c13e954ff7c9d06d6db4`.
`final_continuous_opening.md/json` records 32 ordered segments of at most six
pages, each actually opened individually at 110 dpi, with substantive
observations and verbatim adjacent entry/exit continuity. PDF1–83 is independent
follow-up of root-owned repairs; PDF84–192 is author follow-up of Chapters6–11
with prior independent colleague evidence retained separately.

The same record now includes complete-Part I, II and III syntheses and
cumulative prefixes through II and III. PartIII ends on PDF191; PDF192 is the
PartIV title page. All 192 image hashes, 53 frozen source hashes, and the PDF
and source-manifest hashes were checked. The original PI defects are visibly
repaired: the 1.23–1.24 derivation on PDF28–30, the positive productivity shock
on PDF125, and the resource hats and first-order expansion on PDF134–135.
The PDF36 overlap found in v8 is visibly absent in v9.

The v9 reading found seven narrow prose/reference problems, retained as
V9-OPEN-01–07, and reported them to root. They still need final source and
rendered delta review after repair. The v9 record does not by itself establish
whole-volume final coverage: the other assigned ranges have their own actual
records. Neither this continuous reading nor a later delta check fills the
unpopulated historical equation/prose inventory. This addendum supersedes
the earlier statement that no final-version continuous read had occurred,
only within the exact scope stated here.

## Final v10 correction review and v11 binding

The v10 correction review is complete. `final_v10_math_delta_review.md/json`
records40actual full-page110dpi reads:17changed opening pages and23context
or dependent pages. V9-OPEN-01–07 are resolved in the source and rendering.
The v9finding status above remains a historical statement, superseded for
current issue closure by this explicitly later evidence. The four-file
post-v5 preservation follow-up checks ten contextual hunks and retains the
earlier299span baseline audit; it found no lost substantive content in the
assigned changes.

The final v11 has549pages, SHA256
`dfd10087ef7dd7aced5763678ce002520173c16f9dd19a08a944975b7e0a8ce5`.
Its PDF and all53frozen source hashes were verified. Compared with v10,
191of192opening full-page72dpi rasters are exactly equal. Only contents
PDF14 changes, and it was actually opened at110dpi: section23.13now points
to printed417, verified at physicalPDF432. All opening body pages and the
four preservation files are unchanged. `final_v11_math_binding.md/json`
records this carry without relabeling prior reads as new v11reads.

The63specific dispositions now have final-v11carry bindings. Their original
independent targets, issue-specific reasoning and false-positive histories
remain visible. The actual sequence is192continuous v9pages,40focused
v10pages, and one changed v11contents page, plus exact equivalence checks.
PartsI–III and cumulative prefixes throughIIandIII carry under this evidence.
This is the opening assignment's closure, not a whole-document or human
verdict. The incomplete structured inventory remains incomplete; neither
later reading nor issue closure supplies missing per-equation judgments.
