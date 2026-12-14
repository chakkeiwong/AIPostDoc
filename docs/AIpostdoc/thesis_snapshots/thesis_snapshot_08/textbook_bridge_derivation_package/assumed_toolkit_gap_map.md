# Assumed Toolkit Gap Map

Date: 2026-06-06

Artifact scope:

```text
MS08C2 textbook-bridge derivation package
Snapshot 08 Chapter 1 / GK2013 foundation study copy
```

Verdict:

```text
PASS_FOR_FIRST_TEXTBOOK_BRIDGE_LAYER
BLOCK_FULL_FIRST_YEAR_SELF_CONTAINED_STATUS_PENDING_FULL_BRIDGE_SOURCE_INSPECTION_AND_BGS_EXTENSION_PACKAGE
```

This map records the external economics toolkit that GK2013 assumes. The bridge
standard is not to replace GK2013 with a generic textbook chapter. A row is
valid only when it names a GK2013 equation or transition that uses the toolkit.

| gap_id | GK2013 equation or transition that assumes toolkit | bridge topic | recommended source family | chosen source or local corpus status | derivation module needed in chapter | status | non-padding verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TB-GAP-01 | eqs. (1)--(4), household objective to labor FOC, safe Euler, and SDF | household Lagrangian, marginal utility, Euler pricing, SDF intuition | first-year macro notes; Ljungqvist-Sargent or Stokey-Lucas-Prescott; asset-pricing notes | Ireland Euler, Handbook Expectations, and Wickens local page windows verified in `page_image_anchor_verification.md`; first Ireland citation repair integrated | make clear why marginal rates of substitution price safe and risky payoffs | selected_textbook_page_window_verified_partial_repair_integrated | Needed because GK2013 states FOCs without teaching SDF logic to a math/no-econ reader. |
| TB-GAP-02 | eqs. (9), (11), and (16), banker value and augmented SDF | recursive value notation, envelope logic, continuation values | dynamic programming notes; first-year recursive macro; GK2011 predecessor | local GK2011 text extract/PDF present; Ireland envelope and Heer dynamic-programming page windows verified | explain value function, envelope derivative, and why future net worth has marginal value | selected_textbook_page_window_verified_partial_repair_integrated | Needed because a math reader can follow sums but may not know why the derivative of a continuation value becomes a state price. |
| TB-GAP-03 | eqs. (10)--(15), incentive constraint to spread FOCs and adjusted leverage | Lagrange multipliers as shadow prices of borrowing limits | constrained optimization notes; BGG1999 and GK2011 predecessor agency-friction logic | local BGG1999 and GK2011 corpus sources present | explain how a binding incentive constraint becomes an asset-pricing wedge | patched_in_this_round | Needed because "multiplier creates spread" is a compressed economics step, not just algebra. |
| TB-GAP-04 | eqs. (14)--(18), net worth, leverage, survival, and aggregation | financial accelerator / net-worth amplification predecessor logic | Bernanke-Gertler-Gilchrist 1999; GK2011 | local BGG1999 and GK2011 corpus sources present | identify inherited financial-accelerator logic and separate it from GK2013 asset-purchase variation | patched_in_this_round | Needed to show why bank net worth is a state variable rather than an accounting aside. |
| TB-GAP-05 | eqs. (23)--(25), direct household holdings and LSAP neutrality limits | portfolio arbitrage with transaction costs and limiting cases | asset-pricing notes; Wallace-neutrality/portfolio-balance literature; GK2011/GK2013 | GK2013 local source present; predecessor source family not fully inspected here | explain why low transaction costs drive excess returns toward zero and can neutralize LSAPs | answered_in_chapter | Existing chapter has FOC and limiting-case derivation; this package records it as a bridge obligation. |
| TB-GAP-06 | eqs. (26)--(28), consol pricing and yield-to-maturity conversion | no-arbitrage pricing of coupon streams and yield units | asset-pricing notes; Cochrane-style pricing logic | Ljungqvist-Sargent, Wickens, and Handbook Expectations local page windows verified; not yet integrated beyond existing local coupon-stream derivation | explain price as present value, frictionless/wedge decomposition, and constant-yield equivalence | selected_textbook_page_window_verified_not_yet_integrated | Needed because GK2013 assumes the reader already knows how bond prices become yields. |
| TB-GAP-07 | eqs. (33)--(34), capital producer objective to Tobin-Q FOC | investment adjustment costs, envelope role of Tobin's Q | Christiano-Eichenbaum-Evans, Smets-Wouters, DSGE course notes | Wickens and Heer q/investment page windows verified; SW/CEE predecessor support remains extension/source-led | add intuition that Q is marginal value of installed capital and why the forward term appears | selected_textbook_page_window_verified_not_yet_integrated | Needed because the FOC is easy to differentiate but hard to interpret without Tobin-Q background. |
| TB-GAP-08 | eqs. (35)--(37), CES aggregator to demand, price index, and Calvo reset FOC | CES demand, monopolistic competition, Calvo price setting | Gali/Woodford/Walsh/New Keynesian notes | Galí page windows verified and first citation repair integrated; Romer/Villaverde backup windows verified as background | label current CES/Calvo derivation as textbook bridge and clarify why nominal rigidity matters | selected_textbook_page_window_verified_partial_repair_integrated | Needed because GK2013 compresses the NK retail block heavily. |
| TB-GAP-09 | eqs. (38)--(45), Taylor/Fisher/resource/market-clearing closure | New Keynesian equilibrium closure and safe-rate baseline | Gali/Woodford/Walsh/course notes | Galí NK closure windows verified and first citation repair integrated; Villaverde/Romer backup windows verified as background | explain what it means for a DSGE model to be closed and which equations pin which objects | selected_textbook_page_window_verified_partial_repair_integrated | Needed because otherwise closure equations look like a list instead of a system. |
| TB-GAP-10 | BGS handoff after GK2013 foundation | extension-boundary discipline | GK2013 plus Smets-Wouters, BGG1999, GK2011, OccBin/Sims-Wu where relevant | local BGS corpus, BGS YAML, source-inspection package, textbook support map, and first BGS bank-liquidity derivation slice present | separate installed bridge layer from unresolved BGS habit, lower-bound, liquidity, executable, and estimation derivations | bgs_extension_first_slice_started_separately | Needed to prevent the bridge layer from being overclaimed as thesis or empirical readiness. |

## Follow-Up Source Inspection Status

Date: 2026-06-06

Follow-up package:

```text
source_inspection_2026_06_06/
```

Updated verdict:

```text
LOCAL_PREDECESSOR_AND_EXTENSION_SOURCE_INSPECTION_DONE
TEXTBOOK_COPY_INSPECTION_REOPENED_BY_LOCAL_TEXTBOOK_CORPUS
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED
BGG1999_PRESENT_BUT_TEXT_EXTRACT_UNUSABLE
DO_NOT_CLAIM_FULL_FIRST_YEAR_SOURCE_CLOSURE
```

This follow-up resolves part of the predecessor-paper placeholder problem, especially for GK2011,
SW2007, CEE2005, Curdia-Woodford, BGS, and the BGS YAML code witness. It does not resolve the
full textbook-source closure problem: the later local textbook-corpus pass found and inspected
local Galí, Romer, Heer, Wickens, Ljungqvist-Sargent, Villaverde, Herbst, Ireland, and Handbook
Expectations sources, and rendered page witnesses for `TB-ANCH-001` through `TB-ANCH-018`.
Those selected page windows can support bounded bridge citations and package repair. They do not
certify complete first-year closure, BGS derivation closure, executable alignment, or empirical
validation.

Superseding package:

```text
textbook_corpus_analysis_2026_06_06/page_image_anchor_verification.md
```
