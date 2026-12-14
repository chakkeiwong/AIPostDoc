# V26–v27 regression and Chapter 12 diagnosis

Author review only. V26 PDF SHA256:
70ac640423462c491a578fe930fe59ddffe1f39923c58fc445e5e36ad9c95b00.
V27 PDF SHA256:
6e7c29a65786ed4190057289b29364f192dcead7cc033d419fd5b0a320a7a828.
These records preserve local evidence; independent and human acceptance remain
pending. Physical pages are used throughout.

## Chapter 11 layout regression

The preceding continuation inspected v26 contents9–15, page190, context197,
and contiguous198–203 at120dpi. It found that the intact11.6 opening pushed
the11.7 heading/diagram to the foot of202, with first prose on203. This was
reconfirmed directly on202 before editing. V27 adds only a minipage around
11.7's heading, diagram and first paragraph. The exact source diff is
v26_v27_layout.diff. No equation or prose was removed.

V27 pages202–207 were then read individually at120dpi as one ordered group.
Entry: the affine recursion constructs controls and next states for a proposed
spell, but its rate signs still require checking.
Observations:202 retains the full numeric calculation and its first-exit-only
qualification;203 keeps11.7 together and distinguishes six failure modes;
11.8 begins with its first paragraph and continues on204. Page204 is a sparse
ending but the consequence is intact. PartIV205–206 distinguishes paper,
code and derivation;207 starts Chapter12 with the purchase chain and the
notional/actual-rate distinction.
Exit: a solved candidate path still needs economically defined rate, bank,
purchase and observation equations before any filtering or empirical claim.

V27 contents9–14 were inspected as a six-page navigation group, followed by15.
Labels and page numbers are legible; the changed11.7 and PartIV/chapter
entries agree with actual destinations. Navigation diagnostics are saved in
v26_navigation_checks.json and v27_navigation_checks.json:671 resolved internal
links,362 contents links,357 outline destinations, no out-of-range destination,
and unchanged outline title/level sequence. Both logs have zero LaTeX warnings,
zero overfull boxes and16 underfull diagnostics.

V26-to-v27 has535 exact body-text matches; all535 also match body rasters at
72dpi,194 match full rasters. These carry earlier evidence only. The earlier
v24p197 to v26p199 exception was compared visually: content and equations are
retained, with minipage spacing/indentation differences. It is fresh page
inspection, not an exact raster match. See v24_v26_exact_carry.json and
v26_v27_exact_carry.json for the unmodified comparison results.

## Chapter 12 baseline diagnosis

The previous continuation read v25 pages204–209 and v26 pages210–215. Its
retained observations cover the PartIV opening, rate coordinates, spell path,
filter, dated household/bank payoffs, liquidity recursion and purchase-rule
entry. That inherited record is not represented as fresh reading here.
V25/v26 body identity in this region supports its relevance. V27 shifts the
same chapter body by one page; the v26-to-v27 body raster comparison supports
that carry.

The remaining v26 pages were read individually at120dpi in these ordered
groups:

- **216–221.** Entry: the purchase rule must be converted into asset units
  before it can affect bank capacity. The20-unit seller comparison connects
  market clearing to the three reported macro signs. The source-family survey
  leads to omitted closure and an auxiliary timing test. At221 the household
  budget introduces too many unretrieved symbols, even though its source
  boundary is explicit. Exit: the auxiliary budget isolates feasible returns
  and tomorrow's installed-capital payoff; its implications must next reach
  firms, prices and the bank without being mistaken for literal BGS equations.
- **222–227.** Entry: the auxiliary budget isolates feasible returns and
  tomorrow's installed-capital payoff; its implications must next reach
  firms, prices and the bank without being mistaken for literal BGS equations.
  The machine example is useful recurrence. The price section's heading is
  detached at222–223; xi_p needs definition and the substitution from12.46 to
  12.47 needs its intermediate price-index steps. The auxiliary bank equations
  reuse theta and lambda without explicit local translation. The liquidity
  diagram ends224 without its explanation, which begins225. The remaining
  level-to-linear, measurement and shock distinctions are substantive and must
  remain. Exit: a linear coefficient or shock name has meaning only through
  its level equation, timing, units and receiving economic relation.
- **228–232.** Entry: a linear coefficient or shock name has meaning only
  through its level equation, timing, units and receiving economic relation.
  The dated machine, bank continuation,170/100 entrant base, shock placement,
  nominal-coupon bond and zero-liquidity examples distinguish different
  consequences and should all remain. Section12.12's diagram is detached
  from first prose at230–231. The seven source-specific questions and final
  synthesis preserve mandatory corrections versus unresolved model differences.
  Exit: Chapter13 can now trace a specified seller transaction through a
  complete candidate, while Chapter14 must establish the detailed source
  equations and unresolved code departures.

The plan records the exact repairs and source preflight. A complete fresh read
of the revised Chapter12 remains due after v28 builds. No baseline page list,
source count, symbolic check or successful compile substitutes for that read.
