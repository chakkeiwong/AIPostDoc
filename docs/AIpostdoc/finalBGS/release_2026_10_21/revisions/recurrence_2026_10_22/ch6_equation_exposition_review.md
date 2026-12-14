# Chapter 6 equation, source and reader review

Date: 2026-10-23. Status: v21's bounded Chapter 6 rendered/layout regression
and navigation closeout are complete. This supersedes the older pending-v20
status; it does not relabel inherited reads as new ones.
This record concerns the GK2013 foundation chapter. It does not close the
whole-book mathematical/source audit or human acceptance.

## Comparators and reader task

V18 is the frozen Chapter 6 baseline: 535 pages, SHA256
`2ea6d58e60c3432d5cc73f600bf79223cb030d069032a029079ad1a6edc554d0`.
V19 is an intermediate 536-page repair, SHA256
`aebfd7de45310074a2102f88ee872ab41ac556d3f366f2c239cdef2551057833`.
V20 is 538 pages, SHA256
`9607574bfa5513c2ee699156b9b5b9d9edd08bba7159e129f1fcf2a222f2124b`.
All are preserved under `../../build_evidence/recurrence_exec_vNN/`.

V21 is the final Chapter6 layout repair, 538 pages, SHA256
`a2fce5e337f731d187f4979d88276f15a67f03f84c048c228eb793078ae41673`.
The readback is bound by [v21 rendered review](ch6_v21_rendered_review.json),
[navigation checks](v21_navigation_checks.json) and
[v20-to-v21 comparison](v20_v21_exact_carry.json). The p107 raster difference
is the planned paragraph spacing. All 669 internal links and 357 outline
destinations are in range; these checks establish bounds, not universal
semantic reference correctness.

The reader knows elementary calculus, probability and macroeconomics. The
chapter should let that reader reconstruct household valuation, bank capacity,
purchase settlement and the conditional yield inference without searching
forward for definitions. Production and policy must then explain how the
financial mechanism enters the macroeconomic model. All source conventions,
local corrections, examples and historical-evidence limits must remain visible.

## Correction to the inherited review record

An earlier version of this note compressed the page observations inaccurately.
V18 pages 101–106 concern leverage, sector aggregation and purchase arithmetic;
107–112 concern household direct holdings and yields. Production begins on
113. The former claim that production/policy appeared on 107–112 was wrong.

The actual saved reader handoffs for v18 pages 89–106 are in
[ch6_v18_review_reader_states.json](ch6_v18_review_reader_states.json).
The predecessor also opened v18 pages 107–125 individually, but complete literal
handoffs for those segments were not retained. The following are recovered
observations, not a newly performed continuous read:

| V18 physical pages | Recovered observations |
|---|---|
| 89–94 | Household objective, FOCs and dated returns need definitions before use; preserve the internal-habit derivative. |
| 95–100 | Bank objective, survival and incentive constraint lead into the solution. Define survival/divertibility, require finite optimized value and distinguish next-date Omega valuation from Lambda discounting. |
| 101–106 | Leverage and aggregation lead to the 110-to-90/100 purchase example. P108 depicts a later BGS dispute instead of the GK survivor-plus-entry law. State positive lagged net worth and the purchase's fixed-price settlement. |
| 107–112 | Household substitution and coupon pricing remain useful recurrence. The yield prose incorrectly upgrades an expected spread decline to a pathwise return-ratio ordering. |
| 113–118 | Production, capital investment and Calvo pricing need local definitions. The claim that GK equation (37) prints minus is false. Preserve the two-group price-index derivation and policy qualifications. |
| 119–125 | Resource closure, notation, timing, answerability table and BGS bridge retrieve distinct dependencies. Keep them, including the sparse ending. |

V19's actual saved handoffs for pages 90–119 are in
[ch6_v19_review_reader_states.json](ch6_v19_review_reader_states.json).
The predecessor's final summary also records individual inspection of 120–121:
resource/market clearing and the reference table were legible; closure
qualifications remained. This recovered observation is not a saved literal
handoff. V19 contents 8–15 were not inspected. V19 therefore remains an
intermediate build, not a completed regression.

## Source checks and resulting repairs

The captured official source is `../../source_evidence/gk2013_current_official.pdf`.
Physical page 27 / journal p. 31 prints plus in equation (37). V19 corrected
the false attribution. V20 replaces speculation about later code with that
exact source fact and shows how raising the printed price index to the power
1−epsilon gives the chapter's expression. Source physical pages 23–28 were
also inspected for the yield discussion and production/policy notation.
GK section 2.5, journal p. 27 explicitly allows rising frictionless nominal
rates to offset the financing effect on yields.

V20's local changes in `bgs_mathematical_economic_teaching_reconstruction.tex`:

- Stage habit domains, total marginal utility, price level, depreciation,
  bank funding, survival, diversion and finite optimized value before use.
- Clarify that Omega values next-date net worth and Lambda discounts it to
  today. Preserve the homogeneity, KKT and envelope algebra.
- Derive the conditional capital-price link with discounted future payoff
  and funding valuation fixed. Keep the bad-return example and sign table.
- Introduce positive lagged aggregate net worth before leverage ratios.
- State fixed prices, equity and capacity plus deposit retirement before the
  110-to-90/100 purchase arithmetic; define kappa before discussing substitution.
- Distinguish realized return ratios from discounted expected excess values.
  Replace the unsupported yield implication by a deterministic fixed-path
  comparison. Keep all coupon identities and two-coupon arithmetic.
- Supply production, investment, retail, policy and closure definitions locally.
  Keep the dated-coupon, tax/coupon and first-order-closure qualifications.

In `visual_master_catalog.tex`, P108 now shows surviving earnings plus entrant
transfer leading to aggregate net worth. P106 retrieves marginal rather than
average bank valuation; P107 labels the actual loss sequence. P109/P110 compare
purchase states and household adjustment cases. P111 distinguishes holding
return from yield; P113 orders marginal product before rental payoff; P114 uses
capital Q; P115 contrasts resetters with nonresetters. Aggregation and production
openings are grouped with their diagrams. No visual or worked case was deleted.

## Mathematical and preservation evidence

[ch6_local_algebra_checks.json](ch6_local_algebra_checks.json) records seven
bounded checks: the fixed-payoff price derivative; purchase arithmetic; the
two-coupon prices and yields; a logical two-state counterexample showing why
an expected excess decline does not order realized ratios; and preservation
of labels/citations in both edited files. All passed. The counterexample is
an algebraic illustration, not a new model simulation or empirical result.

[v18_v20_source.diff](v18_v20_source.diff) and
[v19_v20_source.diff](v19_v20_source.diff) preserve the exact source deltas.
Only two active TeX files changed. Removed text consists of the false sign
attribution, repeated adjacent coupon-correction wording, the misleading
five-line label, unsupported unconditional yield implications and displaced
symbol introductions. Their valid content is retained in the expanded local
explanation. The yield arrow is replaced with its explicit assumptions;
all numbered equations, citations, full derivations and numerical cases remain.
Searches/counts locate preservation risks; these passage dispositions supply
the semantic reasons.

## Four ledgers

| Ledger | Current bounded verdict |
|---|---|
| Reader comprehension | The actual TeX stages definitions, conditional inference and the purchase/yield examples. V20's ordered read and v21's affected-page regression are complete at the scopes recorded in their reader-state files. A human reader has not accepted its voice or comprehension. |
| Mathematical integrity | The changed conditional algebra and teaching arithmetic passed the scoped checks. This is not a full rederivation of Chapter 6 or the model. |
| Source fidelity | GK's plus sign and first-order yield qualification were checked against the captured primary text. Source conventions and local corrections remain distinct. Broader source-version/errata work remains open. |
| Typography | V20 and v21 built with unchanged inputs, zero overfull boxes or LaTeX warnings and 16 underfull diagnostics. V20 physical7–15 and89–129 were inspected; v21's changed contents/114–124 and p107 were checked individually. Production, retail and reference headings stay with their visuals. Carry and navigation checks are separately bound above. |

Chapter7's expansion follows this closed bounded regression. Neither chapter
repair nor a clean build establishes release readiness.
