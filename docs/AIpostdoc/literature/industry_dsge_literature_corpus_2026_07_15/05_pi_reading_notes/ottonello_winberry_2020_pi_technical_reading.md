# Ottonello And Winberry (2020) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_FINAL_ARTICLE_AUTHOR_APPENDICES_NO_CODE_EXECUTION_FIRM_TO_INDUSTRY_BRIDGE_OPEN`

## Source Identity And Evidence Contract

The primary source is Pablo Ottonello and Thomas Winberry (2020), *Financial
Heterogeneity and the Investment Channel of Monetary Policy*, *Econometrica*
88(6), 2473--2502, DOI `10.3982/ECTA15949`. The author-hosted final article has
SHA-256 `073c3da7f537cea90fcc8db3fa5cf8a30a8b422d36dffa74fc161f4810f36153`.
The author-hosted submitted version with the online appendix and supplemental
materials has SHA-256
`71a330f65d83ee1d1944d9326a2d78d6edeb553c49e4128447c0ef9d6e2863bb`.
Both were read technically. The June 2020 NBER revision remains a version
witness.

The source-unit question is:

> Among publicly listed firms, does higher default risk amplify or dampen the
> investment response to a high-frequency monetary policy surprise, and what
> mechanism can rationalize the sign?

The primary evidence is the within-firm financial-position interaction with a
high-frequency policy surprise. The calibrated model interprets that result and
illustrates aggregate implications; it is not the primary promotion criterion.
The unit is vetoed as an industry mechanism unless a separate aggregation bridge
maps firm financial distributions into predetermined industry exposure and
identified industry responses.

Under this contract, the empirical sign is supported: a firm invests less after
an expansionary monetary surprise when its default risk is higher than usual.
This is the opposite of a naive cross-firm financial-accelerator ranking, but it
does not contradict the aggregate comparison with a frictionless model.

## Shock, Sample, And Measurement

The policy surprise is the change in the current-month Fed-funds-futures rate
from 15 minutes before to 45 minutes after an announcement, adjusted for the day
of the month [final eq. (1)]. The series has 164 announcements from January 1990
through December 2007, mean approximately zero, and standard deviation 9 basis
points. The baseline quarterly shock weights each announcement by the days firms
have to respond before quarter end. A simple within-quarter sum gives similar
interaction estimates.

Quarterly Compustat supplies public U.S. firms. The broader constructed panel is
1983Q3--2014Q4, but policy identification is bounded by the 1990--2007 shock
window. Finance, real estate, utilities, non-operating establishments, foreign
incorporations, extreme observations, major acquisitions, and investment spells
shorter than 40 quarters are excluded. This is not the population of private or
small firms.

Investment is `Delta log k_(j,t+1)`. Capital is initialized from gross property,
plant, and equipment, then advanced using changes in net PPE; isolated missing
net-PPE observations are linearly interpolated. Leverage is total short- plus
long-term debt divided by total assets. Distance to default is an iterated
Merton-style object using CRSP equity, debt, a 250-day asset-return window, and
the one-year Treasury yield. These are constructed proxies, not observed default
probabilities or industry balance-sheet states.

## Empirical Estimand And Inference

The baseline specification is

```text
Delta log k_(j,t+1) = alpha_j + alpha_(s,t)
  + beta [x_(j,t-1) - E_j(x_jt)] epsilon_t^m
  + Gamma' Z_(j,t-1) + e_jt,                            [eq. (2)]
```

where `x` is leverage or distance to default. Financial position is demeaned
within firm and standardized over the sample; a positive shock is normalized to
mean a rate cut. Firm fixed effects absorb permanent investment differences,
and broad-sector-by-quarter fixed effects absorb sector-specific exposure to
aggregate conditions. Standard errors are two-way clustered by firm and quarter.

The interaction is therefore identified within a broad sector-quarter from the
same firm's unusually high or low default risk. It deliberately does not estimate
a sector response. Appendix A.1 shows consistency in a stylized data-generating
process when permanent responsiveness is proportional to the firm's mean
financial position and the aggregate shock is conditionally homoskedastic. That
is a substantive identifying structure, not a consequence of demeaning alone.

Final Table III reports:

| Interaction | Coefficient | Standard error | Interpretation |
| --- | ---: | ---: | --- |
| leverage times rate-cut shock | `-0.57` | `0.27` | higher-than-usual leverage dampens investment |
| distance-to-default times rate-cut shock | `1.14` | `0.41` | lower-than-usual default risk raises investment |
| both included: leverage | `-0.26` | `0.35` | leverage loses precision conditional on distance to default |
| both included: distance to default | `1.01` | `0.40` | distance to default remains informative |

Removing sector-quarter fixed effects gives an average semielasticity of `2.14
(0.61)`. Relative to that estimate, one standard deviation less leverage implies
roughly one-quarter more response and one standard deviation greater distance to
default roughly one-half more. These are ratios of estimated semielasticities,
not shares of aggregate monetary transmission.

Local projections [eq. (4)] show differential capital responses for up to three
years, but long-horizon estimates have wide error bands. The source therefore
centers its mechanism comparison on impact. The sign survives alternative shock
aggregation, Greenbook information controls, a post-1994 sample, several firm
covariates, debt definitions, and lagged financial-position instruments. The
leverage result weakens when cyclical-sensitivity or lagged-investment controls
change, and expansion/contraction asymmetry is imprecise. A moving-average
leverage specification can reverse long-horizon rankings because permanent
cross-firm heterogeneity re-enters; this is not the same estimand as the baseline.

## Heterogeneous-Firm New Keynesian Model

The model has one undifferentiated production sector, a continuum of sticky-price
retailers, and a representative household. Production firms have decreasing
returns and states for idiosyncratic TFP, capital quality, capital, debt, and net
worth. Firms may exit exogenously or default. They finance investment with
internal funds and one-period debt priced competitively against default; the
nonnegative-dividend constraint rules out new equity issuance. Capital quality
affects both production and lenders' recovery value.

Firm timing is: entry; idiosyncratic shocks; exit shock; default choice; production
and labor hiring; then capital and debt choices. Net worth before finance is
current operating profit plus undepreciated capital value minus real debt and a
fixed operating cost. The Bellman equation is final eq. (5), and the competitive
debt-price schedule is eq. (6).

Proposition 1 partitions firms into defaulting, unconstrained, and constrained
regions by net worth. Constrained firms pay zero dividends. The supplemental
proof establishes the result in steady state for a simplified model without
capital-quality shocks, recovery, or exogenous exit, and says the full and
transition versions follow with more notation. It is a useful mechanism proof,
but the printed appendix does not itself display the full transition proof.

Rotemberg retailers yield a linearized New Keynesian Phillips curve [eq. (7)]. A
capital-good adjustment technology makes the relative capital price increasing
in aggregate investment [eq. (8)]. A Taylor rule supplies the monetary shock.
The quantitative experiment has no stochastic aggregate equilibrium: an
unexpected Taylor-rule innovation is followed along a perfect-foresight path.
This single-sector architecture cannot generate industry-specific financial
exposure or industry IRFs.

## Mechanism: A Slope, Not Merely A Shift

Equations (9)--(11) separate marginal financing cost from expected marginal
product of capital. Low-risk constrained firms borrow at the risk-free rate over
a flat portion of their marginal-cost curve. Risky firms face an upward-sloping
portion because additional debt raises default risk and worsens its price.

An expansion raises revenues and net worth, inflates away nominal debt, and raises
the recovery value of capital. Those indirect effects shift or flatten financing
cost for risky firms. But a lower real rate also raises the marginal benefit of
investment. In the calibrated model the latter movement dominates, so high-risk
firms move less along their steeper marginal-cost curve. Consistent auxiliary
evidence is that low-risk firms obtain more external finance and their measured
borrowing costs rise less after an expansion.

The within-friction ranking and the aggregate frictionless comparison answer
different questions. Among constrained firms, higher risk dampens response. Yet
removing financial frictions entirely produces a representative firm whose
impact investment response is smaller than in the full model, because monetary
expansion raises net worth in the latter. Neither comparison implies that
high-risk industries respond less.

## Calibration, Fit, And Internal Source Checks

Several important parameters are literature choices rather than estimates for
this application: quarterly `beta=0.99`, returns to scale `theta+nu=0.85`, final-
goods elasticity `gamma=10`, Taylor coefficient `1.25`, price-adjustment cost
chosen for a Phillips slope of `0.1`, and aggregate capital-adjustment curvature
`4` chosen partly to match the CEE investment/output peak ratio. The remaining
firm parameters target investment dispersion, default, leverage, debt use,
lifecycle employment, and exit moments from several datasets.

The overidentified fit is informative but imperfect. Model gross leverage is
`0.49` versus `0.34` in the broad target, the debt-use fraction is `0.70` versus
`0.81`, and employment in firms aged 1--10 is `0.36` versus `0.21`. Credit spreads
are not targeted; the model gives `0.7%` annually versus a cited `2.4%` BAA spread.
The model misses the empirical public/private size gap by a wide margin. Its
model-implied standardized leverage interaction is `-1.30` in final Table VII,
compared with `-0.57` in the data, and its regression `R^2` is `0.58` versus
`0.12`. The adjacent final-paper prose says `-1.47`; that conflicts with the
table and appears to reuse the standard error from the unstandardized empirical
column. The table value is retained as the auditable result.

A second printed inconsistency concerns firm classes. The main text reports
`52.8%` risky constrained, `47.5%` risk-free constrained, and `0.6%`
unconstrained, which sums above 100%. Supplemental Figure 18 instead reports
`51.8%`, `47.5%`, and `0.6%`, consistent up to rounding with the paper's claim
that 99.4% are constrained. The 51.8% appendix figure is internally coherent;
neither version is a replicated computation here.

## Aggregate Distribution Exercise

The paper fixes the firm-level semielasticity as a function of firm states and
changes only the initial distribution. A low-net-worth distribution has average
net worth `0.48` of steady state, `1.37` times the risky-constrained share, and a
capital response `0.67` of steady state. A 50--50 mixture gives values `0.75`,
`1.17`, and `0.84`. Thus the source's low-net-worth construction reduces the
average capital response by 33%, approximately the headline 30%.

This is a fixed-response distribution decomposition, not an equilibrium recession,
a nonlinear causal estimate, or evidence at the industry level. The paper states
that aggregate state dependence has not been validated with aggregate time-series
evidence and that equilibrium business-cycle distributions are a next step.

## Mapping To The Industry-DSGE Mission

The source establishes a mechanism dimension that an industry model may need:
the distribution of default risk can alter investment incidence even when all
firms face the same monetary shock. It also supplies unusually direct firm-level
shock evidence and a model-data regression comparison.

It does not supply the required industry bridge. Broad-sector-by-quarter fixed
effects remove sector responses from the primary coefficient; the model has one
production sector; Compustat covers public firms; and no IO, customer-supplier,
capital-supply, or industry balance-sheet aggregation appears. A future monetary-
finance candidate would need predetermined industry financial distributions,
an aggregation rule that includes private firms and within-industry dispersion,
identified industry investment/output/employment responses, and a comparator
that separates financial exposure from durability, capital intensity, and
cyclical demand.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| 15/45-minute futures surprise | source eq. (1) | central-bank information or path news contaminates policy shock | Greenbook and target/path checks | strong source design, not perfect instrument |
| days-remaining quarterly weighting | source construction | timing weights create result | simple-sum comparator | source baseline passes sign check |
| within-firm demeaned risk | source appendix A.1 | permanent heterogeneity removed only under restrictive DGP | compare level/moving-average specifications | estimand choice, not generic FE fact |
| broad-sector-by-quarter FE | source eq. (2) | absorbs industry incidence needed by this mission | state identification variation explicitly | firm effect only |
| Compustat public firms | source data | selection misstates industry distribution | private/public and age comparisons | hard population limit |
| distance to default | source supplement A | option-model inputs and market volatility proxy more than default | leverage, rating, volatility controls | preferred proxy, not observed risk |
| one-period debt/no equity | source model | debt maturity and equity issuance change marginal cost | source's long-debt conjecture; external finance evidence | mechanism simplification |
| perfect-foresight transition | source sections 3--6 | omits aggregate uncertainty and distribution-risk feedback | label aggregate exercise as illustrative | source experiment only |
| fixed calibration parameters | source Tables IV--VI | inherited NK choices drive quantitative response | target-specific sensitivity or re-estimation | literature baselines, not reviewed project defaults |
| fixed-response initial-distribution exercise | source Table VIII | equilibrium policy functions would change in a recession | solve business-cycle distribution in later work | illustrative decomposition |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| higher default risk dampens the within-firm impact response | leverage and distance-to-default interactions pass with two-way clustering | leverage is control-sensitive; risk is measured | shock/risk measurement and public-firm selection | retain firm-finance mechanism | every constrained firm or all horizons |
| direct-rate movement dominates within the calibrated ranking | model reproduces the negative leverage sign and auxiliary finance patterns | quantitative interaction overshoots and model is single-sector | structural uniqueness of mechanism | use as interpretation, not promotion | causal proof of the model channel |
| distribution can matter for aggregate response | fixed-response exercise gives 16--33% reductions | not equilibrium or time-series validated | endogenous recession distribution | retain falsifiable state-dependence hypothesis | established aggregate nonlinearity |
| financial frictions amplify versus frictionless model | source impact comparison passes | comparator changes both distribution and financing block | decomposition and calibration dependence | keep comparator distinction | high-risk firms respond most |
| source unit complete for L2 | final article, online appendix, supplement, and author access surface inspected | replication files/code unavailable; nothing executed | exact numerical reproduction | proceed to international network unit | industry financial mechanism established |

## Post-Reading Red Team

The strongest alternative explanation is that within-firm balance-sheet changes
proxy time-varying investment opportunities or risk not fully removed by sector-
quarter effects and controls. Distance to default partly uses market valuations,
which can respond to policy and expected activity. A second explanation is public-
firm selection: the calibrated private/public bridge misses the observed size gap.
A third is that several calibrated channels can reproduce the interaction sign,
while the model overshoots its magnitude.

The firm-level interpretation would be weakened by an information-robust surprise
whose interaction vanishes, a design with predetermined balance sheets and direct
default outcomes that reverses the sign, or a private-firm panel with the opposite
ranking. The industry mapping would require evidence, not merely fail to be
overturned. The correct state is
`firm_financial_response_supported_industry_aggregation_bridge_open`.
