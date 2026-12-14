# Root manuscript repairs

Status: source repairs applied; independent review and final rendered regression
pending. These dispositions do not close the release gate. The protected August
source and PDF remain unchanged. All named files below are in `../source/`.

## Chapter 1 and the opening

F01/ROOT-C3-03: replaced the infeasible soft pressure equation by a hard-cap
complementarity problem. Market clearing now gives the positive-part spread;
the allocations are bank80/household40 before and bank80/household20 after a
purchase20. Chapter3's repeated example now states the same conditions.
Historical BGS simulations are unaffected: these are separate teaching numbers.

F02–F04 and the PI's (1.23)→(1.24) complaint: the profit derivative shows both
the direct margin and demand terms, followed by the multiplication producing
the markup-error FOC. Nominal marginal cost and nominal discounting are defined
explicitly. The reset-price linearization shows why first-order weight changes
drop out, then evaluates the geometric weights and derives the recursion and
Phillips curve. The source is Calvo; the richer SW derivation is separate.

F05–F07/F09–F14: the scarcity spread excludes ordinary risk compensation;
asset FOCs specify marginal/interior holdings; borrowing boundaries distinguish
strict from weak binding. The square-root investment example alone establishes
its finite optimum. The dated capital payoff and conditional rental-cost link
are explicit. Log-product additivity is exact; log-sum weighting is first order.
CRRA parameters, natural consumption gap, output=consumption simplification,
and the perfect-foresight terminal boundary precede the NK calculation. Separate
illustrations are no longer claimed to be a jointly solved DSGE model.

F15/ROOT-INTRO-01–03: headline magnitudes are dated extrema of the cross-draw
mean. The opening figure now defines its three distinct baseline-minus-
counterfactual comparisons, quantity/inflation units, median/mean difference,
and pointwise stored-draw bands. Source witnesses are in
`../source_evidence/intro_figure_semantics.json`. A posterior ridge is evidence
consistent with weak identification; incomplete exploration remains possible.

F08/F16 and ROOT visual issues: isoquant/isocost and function/tangent pictures
are generated from matching equations. Budget axes and multiplier meaning are
explicit; Calvo expectations affect the current reset and current aggregation.
The shared comparison arrow no longer carries overlapping text. Captions for
bank discounting and entrants now match the conditional-Euler and distinct-law
interpretations. These changes require final rendered inspection.

## Chapters 2–5

ROOT-C2-01–04: expectation conditioning and payoff dates are separated;
GDP-scaled physical asset quantities include their price; filter examples state
conditional/noise/Gaussian assumptions. The suspected predictive subscript in
original(2.11) was a false alarm and is retained.

ROOT-C3-01–02: the transition no longer promises a return to the already finished
equation-grammar chapter. Reconstruction, reproduction, and structural testing
have distinct requirements, not an automatic ascending order.

ROOT-C4-01–04: finite capacity needs a positive denominator and finite optimum.
The continuation value is optimized, homogeneous in the sole individual state
net worth, and therefore proportional to net worth. Portfolio equalities need
interior holdings; weak binding does not force a positive multiplier. Household
quadratic holding costs are differentiated before subtraction of the safe FOC.

ROOT-C4-05: iterating the realized consol return gives an expectation of
reciprocal products subject to a terminal condition. GK's literal reciprocal
expectation is identified as different outside certainty/first order.

ROOT-C5-01–08: utilization's resource coefficient is marginal utilization cost,
not its zero steady expenditure share. Nominally safe returns are random in
real goods; expected returns enter only after the declared approximation.
External-habit utility, its derivative, and the MRS rather than marked-up wage
are explicit. Capital pricing specifies Qbar, utilization and payoff units.
Raw investment growth expands S at gamma; primitive and divided efficiency
shocks have distinct symbols and coefficients. The capital law states its
first-order status and efficiency coefficient. Fixed-cost marginal products
use gross output Y+Phi, leading to y/phi_p in the intermediate cost equation.
The scene's cost-minimization substitution is now displayed.

ROOT-C5-09–10: simple Calvo assumptions precede its geometric formula. Indexed
prices accumulate lagged inflation; the indexed reset/aggregation recursions
are shown before collection, with Kimball pass-through and its later source
derivation identified. Investment at t creates end-t capital for services at
t+1. The scene's start-of-period clock is explicitly translated.

## Chapters 12–13

ROOT-C12-01–03: toy investment disturbances have distinct units and are not
an exhaustive choice of BGS shock mechanisms. A multiplicative efficiency
primitive affects both accumulation and installation. Nominal liquidity is
converted to real funding and then GDP shares. Rates use steady-state log
deviations with floor log(Rmin/Rbar); net-rate measurements show the Rbar
Jacobian. Conditional filter moments, positive variance, ensemble rank,
perturbed observations, and approximation scope are explicit.

ROOT-C12-04–09: installed-capital rental payoff is net of utilization. Bank
value and portfolio conditions retain the optimized-state/interiority caveats.
The uncollected net-worth equation now includes liquidity in the deposit base
and separately repays the liquidity loan. Literal C.38's steady multiplier
ratio and funding spread yield their own fixed point; historical YAML has
another bY-weighted fixed point. The formulas are not called equivalent.
Convergence requires the absolute continuation multiplier below one. Zero
current QE shortfall does not erase lagged feedback. Capital clearing states
log versus total-stock-scaled coordinates and the zero-reference assumption.

ROOT-C12-10–15: closure ordering is an explanatory route rather than a recursive
solution algorithm. The auxiliary household display is a period contribution
to the full discounted objective. Unit efficiency is required for one-for-one
installation. Firm factor FOCs use gross output and explicit nominal/real
prices. General equilibrium linearization starts from E[F], not F(E), with
fixed parameters separated from exogenous states. The C.58/C.59 and C.25/C.77
source inconsistencies are preserved explicitly. The next-chapter promise now
describes the transaction chain actually provided. Forced breaks in the two
confirmed sparse locations were removed.

ROOT-C13-01–05: realized versus expected Fisher relations, funding return,
household SDF, optimized continuation, and net installed rental are defined.
Household pricing is a frictionless benchmark; constrained banks have their
wedge. An installation FOC explains when q changes investment. The generic
OBC continuation is imposed unless derived, with nonzero denominator, terminal
rank/stability, and complete regime tests required. EnKF noise belongs in the
member innovations as well as gain; shock and observation families are distinct.

## Validation so far

`../verification/check_release_algebra.py` checks twelve conditional algebraic
relations and examples, including the PI's price FOC, indexed Calvo collection,
bank funding identity, separate liquidity fixed points, investment collection,
fixed-cost derivative, hard-cap allocations, and the corrected common scalar
continuation. All pass with SymPy1.14.0. The JSON lists assumptions and limits.
These calculations do not replace source review or a read of the revised PDF.

## Independent review corrections before integrated freeze

The math reviewer identified five substantive exposition gaps in Chapters4,5,12,13. The indexed Calvo derivation now derives the no-shock equation before explicitly adding the stochastic markup assumption; spread compression raises the installed price for a given payoff; liquidity support reduces diversion rather than being diverted; bank sales hold supplies and household holdings fixed; and settlement proceeds retire deposit funding consistently with the declared transaction. Attached-number typos were corrected. The reviewer confirmed the first four changes, and will inspect the last in the integrated PDF.

Central self-review identified first-row references pointing to second/third-row equation labels. The capital-FOC and fiscal-budget rows now have their own labels, while the shadow-value reference names the capital relation directly. Residual claims that the candidate family is finite were replaced by a bounded source comparison with separate consistency obligations; the investment composite is correctly identified as source bar-beta. These changes require current rendered regression.

## Corrections following the continuous integrated_v4 review

These changes are frozen in integrated_v5, SHA256
`9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`,
548 pages. The source remained unchanged during its 27.49-second build.
Independent source/algebra adjudication preceded the build; rendered checks
are recorded separately against the actual frozen PDF.

RC01–04: the outside-spell test now uses OR; the ensemble-anomaly
introduction sits beside its matrix update; anticipated zero-innovation paths
are explicitly certainty-equivalent; and the private funding return is
contracted today rather than paid today.

RC05–06: summary spreads use the gross-return ratio multiplying the
steady-holding/log-deviation product. The wage objective now defines its
trend-normalized wage and inflation/indexation product. The added trend factor
is disclosed as a local completion of the printed C.19–21 convention.
The independent reviewer checked that wage growth and marginal-utility
discounting produce beta*gamma^(1−sigma_c). Interior portfolio restrictions
are stated where the equalities are used. The early C.57 discussion now
explains the source h*gamma versus derived h/gamma discrepancy. RC07 was
withdrawn: beta^(i+1) was already present and was not changed.

RC08–12: zero-reference central-bank capital uses an absolute change scaled
by total capital, not an undefined log. Stale section and capital-FOC
references are corrected. SW source equations2/4 contain +epsilon_b inside
a negatively signed bracket, so the executed Pfeifer +b convention requires
b=−c3*epsilon_b; the corrected prose preserves that negative mapping.
The exact expected real payoff uses E(1/Pi), while the source reciprocal of
E(Pi) is distinguished as a convention agreeing at first order. Resource
shares use inherited detrended K/gamma, so utilization's coefficient is
a'(U)*U*K/(gamma*Y); the same timing propagates through the repeated ladder
and net operating payoff. YAML's K_Y is interpreted with its inspected I_K
identity rather than silently equating beginning- and end-period stocks.

RC13–18: the exact conditional Euler equation now replaces provisional
sign-convention language. Higher diversion lowers the multiplier at fixed
shadow value; the equilibrium capacity effect is described separately.
Dropping an investment coefficient while holding the shock law fixed changes
the model; an equivalent rescaling transforms every coefficient and its
innovation scale. Future-return helper rows carry conditional expectations.
Repeated observation rows state percentage coordinates and distinguish the
exact exponential net-rate map from the historical code proxy. The flex
labor coefficient is defined locally. Only the matching AR(1) exogenous
rule is nested; the earlier AR(2) also needs a zero second-lag coefficient.

RC19–22: equation15.25's extra M was removed from the historical YAML
liquidity helper, preserving the distinct source C.38. Chapter16's map now
points to GK6, SW7, OccBin8/10, Boehl9/11 and BS14.1. Investment's i alias
and positivity/interiority conditions are consistent. The candidate-family
heading reflects bounded source evidence, and the forced break before17.5
was removed without deleting content.

RR03–07: the common tangent diagram separates its labels; introductory
date/number spacing is corrected; the investment FOC explicitly assumes an
interior optimum and states the corner inequality; the rental comparison
distinguishes a known current payment from an uncertain future payoff; and
the pointwise Fisher inverse uses realized inflation before its expected
first-order version.

Shared visuals now label the reported BGS sign pattern at its respective
headline dates (IR7-04), and central financial/shock/closure diagrams describe
their actual sections. Eq7.39's installed and service-capital definitions
occupy separate aligned rows. RL13's three inherited PartV references now
point to PartVI. The late editor also narrowed the two active RL02 repeats:
B16/D286 failures do not describe D140 author output, and the reviewed finite
D294 routes do not exhaust all possible reconstructions.

The independent reviewer rejected the proposed sigma_c addition to the BGS
wage MRS: differentiating its inspected nonseparable utility gives
W_h=(C−h*C_lag)*L^sigma_l, so coefficient1 is correct. Likewise the Boehl
M-hat plus sign and toy +.10c margin were correct. These withdrawn findings
remain visible in the review history; no erroneous repair is carried forward.
