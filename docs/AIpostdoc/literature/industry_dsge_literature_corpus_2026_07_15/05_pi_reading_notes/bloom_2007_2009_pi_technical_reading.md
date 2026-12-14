# Bloom (2007/2009) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_2007_NBER_PRECURSOR_FINAL_ARTICLE_CLOSED_NO_CODE_EXECUTION`

## Source Identity And Evidence Contract

The technical source is Nicholas Bloom, *The Impact of Uncertainty Shocks*,
NBER Working Paper 13385, September 2007. The 63-page local PDF has SHA-256
`1354a7c3357ecd3d5be55ecdf5aff99b82e6930c24e667c02871d392fc5f4191`.
The final article is *Econometrica* 77(3), 623--685 (2009), DOI
`10.3982/ECTA6248`. Crossref and OpenAlex verify the final identity; the Wiley
PDF is closed and the checked LSE/author routes did not yield a tractable final
copy. Exact final-version table, equation, and appendix changes are therefore
unchecked. The final abstract agrees with the working paper's central mechanism.

The source-unit question is:

> Can a temporary second-moment shock, interacting with estimated non-convex
> capital and labor adjustment, generate a pause, rebound, and overshoot that
> could otherwise be mistaken for the response to a first-moment macro shock?

The primary mechanism criterion is the nested simulation comparison across
estimated non-convex and purely quadratic adjustment costs. The aggregate VAR
and model-data response resemblance are supporting diagnostics, not causal or
structural validation. The unit is vetoed as an industry-response design because
the model pools firms across industries, the empirical response is aggregate
manufacturing, and the shock indicator mixes wars, oil, policy, financial, and
terror events.

Under that contract, the qualitative mechanism is supported within the source:
non-convex adjustment creates a sharp pause and rebound after a temporary rise
in variance, whereas the purely quadratic-cost model produces essentially no
response. The paper does not establish that uncertainty is the causal primitive
behind the historical episodes or that this partial-equilibrium firm economy is
an industry DSGE model.

## Volatility Evidence And Aggregate Timing

The baseline uncertainty proxy splices realized monthly S&P 500 return
volatility before 1986 to the VXO implied-volatility index afterward, normalizing
the overlapping series to the same mean and variance. The overlap correlation is
`0.874`. Sixteen episodes are selected when HP-detrended volatility exceeds
`1.65` standard deviations above its mean. This threshold treats monthly
observations as independent and dates each episode at peak volatility.

Stock-market volatility is positively associated with four cross-sectional
dispersion measures in Table 1. With each series standardized, coefficients are
`0.532` for public-firm profit growth, `0.537` for firm stock returns, `0.425`
for four-digit manufacturing TFP growth, and `0.615` for professional GDP
forecasts. These correlations support volatility as a broad uncertainty proxy.
They do not show which direction causality runs, distinguish uncertainty from
realized heterogeneity, or identify a single structural disturbance.

The monthly VAR uses manufacturing industrial production, manufacturing
employment, hours, CPI, manufacturing earnings, the federal-funds rate, the
volatility indicator, and the S&P 500 level over 1963--2005, with 12 lags and
monthly HP detrending at `lambda=129600`. The stated Cholesky logic lets stock
levels and volatility react contemporaneously, then prices, then quantities.
The paper text and figure notes differ in the exact printed variable order for
wages/CPI and in their verbal description of the ordering; the source's core
claim is robust to bivariate, trivariate, reversed, continuous-volatility,
alternative-date, terror/war/oil-only, and alternative-detrending exercises.

Industrial production falls roughly 1 percent within four months, recovers
after about six to seven months, and later overshoots. Employment has a similar
profile. A federal-funds-rate or stock-level first-moment comparator produces a
more persistent two-to-three-year response. One-standard-error bands are
reported; the paper describes the drop and rebound as significant at 5 percent.

This is not a clean uncertainty instrument. Many selected episodes contain
simultaneous first-moment disturbances: oil supply/demand, monetary-policy,
financial, war, disaster, accounting, and stock-price shocks. Controlling for
the S&P 500 level and restricting to ten war, terror, and oil events helps but
does not isolate uncertainty from the event's direct economic content. Peak
dating can also occur after information arrival, paralleling the fiscal-timing
warning in Ramey.

## Firm Environment And State Process

Each firm owns many independently optimizing production units. A unit combines
capital, labor, and hours in a Cobb-Douglas technology and faces isoelastic
demand. Productivity and demand are combined into one homogeneous revenue index
called business conditions [eqs. (3.1)--(3.3)]. This composite deliberately
avoids a long-run Jensen/Hartman-Abel output effect, focusing the experiment on
real-option adjustment.

Business conditions are the product of macro, firm, and unit random walks
[eqs. (3.4)--(3.6)]. Their innovation variance is governed by two-state Markov
processes for aggregate and firm uncertainty [eqs. (3.7)--(3.8)]. The baseline
assumes macro, firm, and unit uncertainty move together. Direct evidence exists
for macro-firm comovement, not unit uncertainty. If unit uncertainty moves less
than one-for-one with macro uncertainty, the quantitative aggregate response is
smaller.

The baseline random walk is a tractability choice supporting homogeneity. An
appendix AR(1) business-conditions experiment preserves the qualitative result.
Macro, firm, and unit innovations are mutually independent conditional on the
volatility state. The source shock is therefore a change in the variance of the
composite demand/productivity process, not a named technology, demand, policy,
or financial primitive.

## Capital, Labor, And Aggregation

Both factors have three possible adjustment-cost components:

- partial irreversibility: capital resale losses and per-worker hiring/firing
  costs;
- fixed disruption costs: a share of annual sales whenever capital or labor
  adjusts;
- quadratic costs: increasing in the adjustment rate.

New capital and labor enter production one month later; capital depreciates and
labor attrits after production. Hours are freely adjustable. Fixed and
irreversibility costs create a region of inaction with investment/disinvestment
and hiring/firing thresholds. Higher uncertainty pushes all thresholds outward,
so a unit waits unless business conditions move far enough to justify adjustment.

The firm is risk neutral; the mechanism is real-option waiting rather than risk
aversion. The model omits entry and exit. Units have no material-input network,
credit constraint, inventories, nominal rigidity, or industry-specific demand.
There is no representative household, market clearing, monetary policy rule, or
general-equilibrium closure.

Cross-sectional and temporal aggregation are structural parts of the estimator.
The baseline firm owns 250 units, each optimizing independently except for
common shocks. Monthly unit flows are aggregated to annual firm accounts. The
250-unit value is selected because simulation results cease changing, not
estimated from establishments. Robustness specifications use 25 and one unit.
This matters because aggregation and convex adjustment both smooth annual firm
data and can substitute for one another in estimation.

## Dynamic Program And Numerical Solution

The firm maximizes discounted revenue net of wages and adjustment costs. Hours
are optimized out because capital and labor are predetermined within the month.
Homogeneity permits normalization by capital, reducing the state space to
business conditions per unit of capital, labor-capital ratio, and aggregate and
firm volatility states. The normalized Bellman problem is source eq. (3.9).

Appendix B uses value-function iteration on a `100 x 100 x 2 x 2` grid. The
source reports policy thresholds stable with at least roughly 60 grid points in
each continuous dimension. It fixes 250 accelerated iterations, stopping after
policy functions have converged even if the value function has not fully
converged. Off-grid extrapolation is exact for the asserted log-linear region
under non-convex costs but approximate under quadratic costs.

The printed appendix describes the algorithm, but the historical Stanford code
URL no longer appears on the current author research page and exact-title GitHub
search returns no repository. No source code, grid calculation, value function,
policy function, or simulated path was executed here.

## SMM Estimation And Identification

Ten parameters are estimated and thirteen are fixed because the nested dynamic
solution is costly. The SMM criterion [eq. (5.1)] matches annual investment,
employment-growth, and sales-growth dispersions, skewness, and second- and
fourth-order cross-variable correlations. Joint factor and sales moments are
intended to distinguish adjustment costs from a smooth driving process;
longer-lag correlations distinguish persistent firm growth heterogeneity from
adjustment dynamics.

The sample has 2,548 public Compustat firms and 22,950 annual observations over
1981--2000. Firms average at least 500 employees and $10 million real sales;
extreme growth and major acquisitions are trimmed. This is a large-public-firm
sample. The paper explicitly pools industries to estimate average parameters and
leaves industry-specific estimation for future work.

Simulated firms are constructed like accounts: monthly flows are summed over the
year and capital/employment stocks use year-end levels. Employment receives
lognormal measurement error based on a wage-employment auxiliary regression.
The estimated log-employment error standard deviation is `0.105`, averaging
source estimates of 8 and 13 percent.

The preferred estimates in working-paper Table 3 are:

| Cost | Capital | Labor |
| --- | ---: | ---: |
| partial irreversibility | `33.9%` resale loss | `1.8%` annual wages |
| fixed adjustment | `1.5%` annual sales | `2.1%` annual sales |
| quadratic parameter | `0` | `0` |

The baseline uncertainty standard deviation is `0.443` in the source's business-
conditions units. Estimated costs and uncertainty change materially when labor
or capital adjustment blocks, unit count, time aggregation, or attrition are
changed. The preferred criterion is `404`; capital-only is `625`, labor-only
`3618`, quadratic-only `2798`, and no costs `6922`. The source notes that the
preferred specification itself is rejected as a literal representation of all
moments, while nested restrictions are much worse. This is relative model
evidence, not empirical acceptance of the full parameterization.

Several fixed defaults are consequential: revenue returns to scale `a+b=0.75`
is chosen partly for computational speed and implies a 33 percent markup;
uncertainty doubles on impact; its expected arrival is once every three years;
its baseline half-life is two months; capital depreciation and labor attrition
are both 10 percent annually; and the discount rate is 6.5 percent. The paper
checks a 20 percent markup, 20 percent labor attrition, alternate aggregation,
annual solution, and different shock size/duration, but these remain source
sensitivity exercises rather than reviewed industry defaults.

## Pause, Rebound, Overshoot, And Productivity

The baseline simulation uses 1,000 units for 15 years, repeats the experiment
25,000 times, and imposes high uncertainty in month one while drawing other
shocks. Estimated non-convex costs widen action thresholds sharply. Hiring and
investment collapse because few units cross the new thresholds; attrition and
depreciation lower stocks. As uncertainty recedes, thresholds contract and
pent-up adjustment produces a rebound.

The medium-run overshoot is a separate volatility effect. The pre-shock cross
section has many units near an action threshold. Higher variance makes positive
draws cross hiring/investment thresholds while small negative draws can remain
inside the inaction region. Locally convex adjustment therefore raises average
factor demand after the immediate real-option pause. Fixed-cost and partial-
irreversibility-only variants both show a drop and rebound. The quadratic-only
variant shows essentially no response because it has no kink and no value of
inaction. This nested comparison is the source's strongest mechanism evidence.

Reallocation drives the measured productivity response. When adjustment pauses,
productive units expand less and unproductive units contract less; both the
source's size-weighted business-conditions measure and an aggregate Solow
residual fall, rebound, and overshoot. This is model-generated productivity
measurement, not a directly estimated causal industry reallocation response.
Entry and exit, which are important components of empirical reallocation, are
absent.

Baseline simulated output falls about 1.8 percent, returns toward trend around
six months, and later overshoots. A one-unit aggregation calibration gives a
smaller drop around 1 percent; 20 percent labor attrition gives about 2.25
percent. Longer-lived uncertainty produces a larger and more persistent
recession. Shock size changes the initial drop less than proportionally because
real-option thresholds are concave in uncertainty and even the smaller shock
nearly freezes adjustment.

The resemblance between the simulated path and VAR response is suggestive but
not a promotion criterion. Model parameters are estimated on annual public-firm
moments, not on the aggregate IRF; nevertheless the same volatility episode
construction calibrates shock size, arrival, and duration. The model also lacks
the direct first-moment channels present in the historical events.

## Pseudo-General-Equilibrium And Policy Boundary

The baseline holds factor and output prices fixed. The source feeds VAR-implied
falls in the federal-funds rate (up to 1.1 percentage points), CPI (0.5 percent),
and wages (0.3 percent) into the firm problem when uncertainty is high. This
"pseudo-GE" path changes output little on impact because widened thresholds make
firms insensitive to modest price movements; effects arrive as uncertainty
falls.

This is not a general equilibrium. Prices are imported from the same aggregate
VAR, not generated by market clearing or a policy rule, and the exercise does
not account for household behavior, feedback from aggregate quantities, or
joint shock identification. It can show local sensitivity to a specified price
path; it cannot establish GE robustness or the effectiveness/timing of monetary
or fiscal policy.

A combined negative first-moment shock and uncertainty shock retains the sharp
pause-and-rebound superimposed on a more persistent decline. On impact, both
components lower activity and are hard to distinguish. Their later timing and
independent uncertainty proxies are the source's proposed discriminators.

## Mapping To The Industry-DSGE Mission

Bloom supplies a serious omitted-mechanism warning. A temporary pause and rapid
rebound need not be an industry demand, monetary, fiscal, or supply IRF; it can
arise when a common second-moment change interacts with non-convex unit-level
adjustment and reallocation. It also shows that cross-sectional and temporal
aggregation can determine which adjustment technology is inferred from firm or
industry data.

It does not provide an industry mechanism or DSGE spine. The structural model
has no industries, IO network, industry-specific exposure, or equilibrium
closure; parameters pool large public firms; industry TFP dispersion is only a
proxy validation; and the aggregate VAR uses manufacturing totals. A future
uncertainty candidate would need a defensible uncertainty innovation, pre-shock
industry exposure to non-convex adjustment or uncertainty, industry output,
employment, investment, and reallocation responses, and nested first-moment and
second-moment timing tests.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| spliced stock volatility | source Figure 1 | financial leverage/news is mistaken for uncertainty | cross-sectional proxies and later external instruments | proxy only |
| 16 peak-dated events | source Appendix A | endogenous selection and late dating create IRF | continuous/first-date/exogenous-subset variants | narrative indicator, not instrument |
| monthly HP filter `129600` | source VAR | detrending creates reversal | linear and flexible filter variants | source default |
| Cholesky timing | source sec. 2.2 | contemporaneous macro reactions are misordered | reversed and low-dimensional VARs | weak identification |
| composite business conditions | source eq. (3.3) | demand and productivity cannot be distinguished | separate primitive shock design | tractability object |
| common macro/firm/unit uncertainty | source sec. 3.2 | micro variance overreacts to aggregate proxy | imperfect-correlation sensitivity | unsupported unit-level default |
| 250 independent units per firm | source aggregation | smoothing substitutes for adjustment costs | `N=25` and `N=1` re-estimation | computational aggregation hypothesis |
| no entry/exit | source model | reallocation response is understated or mis-timed | establishment entry/exit data | hard mechanism omission |
| `a+b=0.75` | source Table 2 | high markup and curvature drive thresholds | 20 percent markup variant | convenience/literature baseline |
| two-month uncertainty half-life | source event data | duration mechanically controls recession length | one- and six-month variants | calibrated hypothesis |
| non-convex cost estimates | source SMM Table 3 | pooled public firms and misspecification overstate inaction | restricted models, aggregation variants, industry estimation | conditional estimates |
| pseudo-GE price paths | source sec. 7.4 | same-VAR prices masquerade as equilibrium feedback | solved household/market model | explanatory sensitivity only |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| non-convex adjustment creates pause and rebound | fixed/irreversibility variants respond; quadratic-only does not | conditional on estimated pooled firm model | cost shape and aggregation | retain as competing mechanism | uncertainty caused historical recessions |
| volatility events precede a rapid aggregate reversal | VAR and robustness paths show 1% fall/rebound | shock proxy mixes direct first-moment events and peak timing | causal shock identity | use as timing diagnostic only | identified uncertainty IRF |
| reallocation can make measured productivity fall | simulated within/reallocation decomposition and Solow measure | no entry/exit and productivity is composite business conditions | empirical industry reallocation | retain falsifiable prediction | observed TFP fall is allocative |
| capital adjustment cannot be ignored in joint estimation | labor-only criterion is much worse; capital-only is closer | preferred model itself is rejected and parameters are pooled | model misspecification | preserve joint-factor comparator | final cost parameters are universal |
| pseudo-GE price movements do not undo impact pause | imported VAR price paths have little immediate effect | no market clearing or endogenous price determination | actual GE feedback | label sensitivity only | GE robustness or policy ineffectiveness |
| source unit complete for L2 | model, SMM, simulation, data and numerical appendices inspected | final article/code unavailable; nothing executed | final-version delta and reproducibility | proceed to BEA methods | industry uncertainty mechanism established |

## Post-Reading Red Team

The strongest alternative explanation is that the event indicator bundles
uncertainty with negative first-moment news and financial disruption. A sharp
aggregate fall and rebound can then be attributed to uncertainty because the
structural simulation was designed to generate that profile, while the true
events contain transient direct effects. Robust VAR orderings do not solve this
primitive-shock problem.

A second explanation is that the SMM uses large public firms and an assumed
250-unit internal aggregation structure to infer micro inaction. The preferred
model is rejected as a literal fit, and non-convex costs, aggregation, the
driving process, and measurement error can partially substitute. Industry-
specific cost distributions could therefore yield very different incidence.

The mechanism would be weakened by an externally identified uncertainty shock
that does not reduce adjustment near estimated inaction margins, or by a
micro-founded equilibrium model with independently disciplined adjustment costs
that eliminates the pause. It would be strengthened by pre-shock industry
exposure predicting a sharp, temporary, non-monotone response after a clean
second-moment innovation while first-moment controls do not. The correct state
is `uncertainty_pause_rebound_mechanism_supported_conditionally_industry_causal_design_open`.
