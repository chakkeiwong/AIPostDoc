# Final author regression of the monograph

Root author review, 2026-10-22. Physical PDF pages are used throughout.
The ordered v3 reading of pages 1–54 is recorded in `root_revised_review.md`.
This record describes actual subsequent page inspection, not a fresh reading
of every final page or a human acceptance judgment.

## Version and method

The 41 individual 110-dpi v4 pages listed in
`root_final_render/binding.json` were rendered and visually read:
1, 17, 23–42, 48–50, 69, 73–74, 98, 120, 132, 137, 151,
171–172, 174–175, and 188–191. The reviewed PDF SHA256 is
`d0decce009e5d096bbeee1890881377bcf162d521519d928e041b4ebca7d9063`.

The subsequent v6 PDF has SHA256
`8015c19e1ede0d4c6ed5dc1c93297374e8c4851413c868b31429bc31d07ac322`.
The v4-to-v6 map identifies 518 identical page bodies after removing running
headers, folios and whitespace. This is a content-carry check only. Root
rendered and read all eleven changed pages individually at 110 dpi:
15, 217, 220, 358–359, 461–462, 477, 484, 486, and 526.
Their exact binding is `root_v6_render/binding.json`.

Preflight: use frozen sources and PDF hashes, carry only exact unchanged
content, inspect changed equations and their local premises, and distinguish
rendering from mathematical and human-reader judgments. A clean TeX log does
not settle an equation-reference error. No economic computation was needed.

## Findings in the inspected pages

| Location | Result of actual reading |
|---|---|
| v4 pp. 17, 23–42 | The two-state valuation example now pairs each payoff with its marginal utility. The input-ratio substitution derives unit cost. The reset-price product rule, geometric tail, conditional expectations and price-index differential are written out. The bank-capacity example retains its conditional equilibrium interpretation. |
| v4 pp. 48–50 | The scalar Gaussian update follows from the posterior quadratic before the numerical gain is used. The likelihood/prior distinction leads into the actual BGS comparison. |
| v4 pp. 69, 73–74, 98, 120, 132, 137, 151 | Transitions recall the required resource, safe-return, bank FOC, consumption and capital-payoff relations. The SW notation and shock scaling remain attached to the source derivation. |
| v4 pp. 171–172, 174–175 | The terminal value in the scalar exercise is explicitly imposed for illustration. The state/control partition and rank example identify the assumptions needed by the matrix calculation. |
| v4 pp. 188–191 | The control-block normalization is justified by nonsingularity and premultiplication. Binding-branch substitution is expanded before collecting the backward recursion. |
| v6 p. 15 | The contents contain one Boehl scalar-concordance entry. |
| v6 pp. 217, 220 | The toy nominal coupon is immediately distinguished from BGS's real coupon and decaying claim. The closing transition points to the following chapters. |
| v6 pp. 358–359 | Output is consistently the scalar `y_t^Y` in the GDP denominator and output gap. The posterior paragraph correctly refers to (20.5), the transition/measurement display, rather than (20.2). |
| v6 pp. 461–462 | The selection of limited B16 is explicitly historical and superseded by later candidates. The finite-sample recovery screen is not promoted to a general statistical criterion. |
| v6 pp. 477, 484, 486 | Figure 5 varies consumption curvature / relative risk aversion `sigma_c`, distinct from portfolio-adjustment cost `pac`. The local Euler/hours reminder and figure caption agree. |
| v6 p. 526 | One scalar-spell heading leads into the already defined Boehl notation and dated sign conditions; the duplicate heading has gone. |

No clipping, overlapping text, missing displayed line, or new unresolved
reference was found on these inspected pages. The final auxiliary record
assigns `eq:panel-state-measurement` number 20.5 and anchor `equation.20.5`.
The obsolete transition alias has been removed and references redirected.
This closes FAM-R1 from `final_added_math_review.md` by author verification;
it does not rewrite that reviewer's frozen-v4 verdict.

The output notation, historical tense and Figure 5 corrections also close the
three final-render requests in `tail_final_regression.md`. The two requested
wording changes from `central_final_regression.md` are present. The small
central equation/verdict repetitions and the technical record's lengthy
chronology remain pacing limitations. Generic diagrams and methodological
recaps still give some passages a modular feel. Those judgments remain open
to a continuous human reading; neither this author check nor a colleague's
review certifies a pleasurable monograph voice.

## Completion of the remaining reflow checks

A union of the recorded final-page lists exposed 26 v3-to-v4 changed pages
not yet in those lists. Root rendered and read them individually in v6:
7–14, 200–205, 207, 209–211, 287–289, and 463–467. The binding is
`root_completion_render/binding.json`. Their v4/v6 bodies are identical.

The contents are legible and reflect the consolidated chapter roles. Pages
200–205 retain the bank constraint, valuation components, funding-return
date conversion, source/YAML liquidity distinction, GDP conversion and
conditional purchase mechanism. Pages 207 and 209–211 retain the closure
dependency and explicitly distinguish the auxiliary household exercise from
the source household. Pages 287–289 keep actual versus notional rates, avoid
subtracting inflation twice, and take the purchase through its measurement,
clearing and bank-capacity equations. Pages 463–467 retain the author replay,
local B16 and later active-liquidity paths as different experiments, with their
distinct exactness tests. No clipping or missing formula was found.

One real interruption remained on page 201: “earlier toy formula (12.61)”
points forward to page 216. Root replaced it with the locally needed
household-price and bank-net-worth valuation reminder. This changes no
equation or scientific claim and requires a new frozen build and local
rendered check. The source paragraph itself already states that the complete
source factor contains both components.

An apparent flag-count contradiction on page 463 was investigated against
the durable D140 `d140_phase_result.md`, lines 89–94. The detailed record
contains five paths: the no-monetary-shock and no-CBL paths each have 8/2000
flags; baseline, no-CBL-no-QE-bond, and the final all-LSAP path have zero.
The manuscript's numbers match that record. No numerical correction was
made. This is a source check of the historical record, not a rerun.

## Final v7 verification

The final frozen v7 PDF SHA256 is
`75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578`.
Root read its two changed pages, 201–202, individually at 110 dpi. The local
valuation reminder is present, the false backward reference is gone, and
the subsequent funding derivatives and source/YAML liquidity fixed points
remain legible through the small reflow. The other 527 pages are exactly
equal to v6 in extracted text and full-page raster at 72 dpi, as recorded in
`v6_v7_exact_page_carry.json`. All compiled label and citation records are
unchanged. The final page coverage union also confirms that all 190 earlier
v3-to-v4 changed/reflowed pages have a recorded actual regression reading.
No further specific defect was found in this completion check.
