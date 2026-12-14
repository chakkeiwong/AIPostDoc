# Castelnuovo, Tuzcuoglu, And Uzeda (2025): L4 Partial Technical Reading

Date: 2026-07-17

Status: `L4_UNCERTAINTY_MEASUREMENT_PARTIAL_TECHNICAL_UNIT_MAIN_ARTICLE_CLOSED_OFFICIAL_APPENDIX_AND_CODE_INSPECTED`

## Evidence Contract And Source Boundary

The question for this unit is whether Castelnuovo, Tuzcuoglu, and Uzeda (CTU)
supplies a feasible public industry-uncertainty treatment or otherwise changes
Candidate 3's measurement and identification ladder. The comparator is the
current Cacciatore--Candian (CC) option residual, Berger--Dew-Becker--Giglio
(BDG) realized-volatility/news distinction, and Kopytov et al. endogenous-
network response.

The final 2025 *JBES* article, DOI `10.1080/07350015.2025.2473907`, remained
closed. The technical authorities inspected were the official 53-page online
appendix and official 2.4 MB code/data archive at Figshare DOI
`10.6084/m9.figshare.28580891.v1`. Their hashes and access routes are recorded
in the official-materials README. This is a partial technical reading, not a
full-paper claim.

## Quantity Estimated

The source models disaggregated industrial-production growth as a conditional-
mean component plus heteroskedastic innovations. In the appendix's stacked
notation,

```text
y = X beta + L_Psi L_h e,
h = Lambda v,
L_Phi_v v = eta_v.
```

The latent log-volatility vector `v` contains a common factor and group-
specific factors. In the baseline two-group application, those groups are
durable and nondurable manufacturing. Industry-specific scale mixtures absorb
heavy-tailed/idiosyncratic variation. The code constructs quarterly growth
from monthly Federal Reserve industrial-production indexes, standardizes the
185 series, and spans 1972Q2--2019Q4.

This is a conditional-variance decomposition after the specified mean controls.
It is not itself a structural uncertainty shock. Residual volatility can still
reflect realized first-moment disturbances, measurement error, changing model
fit, or news not separated by the measurement equation.

## Posterior Sampler

The sampler logs squared residuals and uses the Omori et al. ten-component
Gaussian-mixture approximation to the log chi-square error. Conditional on the
mixture indicators, common and sectoral volatility states are drawn with a
precision sampler. Loadings, conditional-mean factors and coefficients,
persistence parameters, innovation variances, idiosyncratic scales, and mixture
indicators are then updated in a fixed Gibbs sequence. The appendix explicitly
warns that the first two and last steps are not interchangeable because the
auxiliary mixture approximates the likelihood.

The baseline normalizes the first loading on each common/durable/nondurable
factor to one. The appendix reports alternative scaling, ordering, and sign
checks and sampler inefficiency factors, but the main article is unavailable
and the sampler was not rerun. The official readme states 60,000 iterations and
10,000 burn-in; the appendix evaluates 50,000 post-burn-in draws and reports
roughly 40 minutes per 10,000 draws on its reference CPU.

## Robustness And Sector Definition

The appendix compares ten mean/volatility specifications using DIC, alternative
VAR dimensions/orderings, alternative two-group partitions, a four-sector
extension, and simpler PCA/PCA--OLS estimators. Several points directly change
Candidate 3:

- common volatility is robust across many group definitions;
- sector-specific volatility is not recovered robustly by the simpler
  PCA/PCA--OLS procedures;
- durables versus nondurables has the lowest reported DIC among five examined
  partitions, but the source explicitly says it did not search all possible
  partitions and chose this split partly for economic relevance;
- a four-group exercise adds energy and utilities, yielding 212 series and
  high correlations for the original factors;
- the released framework can estimate researcher-defined group volatility,
  but that flexibility makes the grouping a scientific hypothesis rather than
  an automatically valid industry treatment.

The data are nested NAICS aggregates, not 185 mutually independent industries.
For example, broad and detailed manufacturing indexes coexist. Cross-sectional
units therefore contain accounting overlap, which matters if a later design
treats each series as an independent industry observation.

## BVAR Responses And Identification

The released BVAR uses production, employment, consumption, prices, durable
orders, manufacturing wages and hours, the federal funds rate, the S&P 500, and
real M2 growth, followed by common or common-plus-sector volatility. Its
baseline uses two lags, a Minnesota prior, and Cholesky identification. The
appendix reports uncertainty-last and uncertainty-first orderings and 67
percent posterior intervals. It describes production and employment responses
after common, durable, nondurable, energy, and utility volatility innovations.

The quantity actually computed is a recursive BVAR innovation to an estimated
volatility factor. It is different from BDG's second-moment news innovation,
which is orthogonal to current realized volatility and normalized to an equal
future-volatility path. It is also different from CC's option-implied NAICS4
residual and Kopytov's productivity-covariance belief object. Cholesky ordering
robustness does not purge contemporaneous first-moment news or turn a volatility
innovation into a primitive shock.

## Static Code Audit And Defaults

The public archive materially improves feasibility because it contains the
measurement code, data, BVAR code, and result workbooks. It also exposes defaults
that cannot be silently inherited:

- measurement: 60,000 draws, 10,000 burn-in, model M1, minimum 15 series per
  group, and up to 5,000 attempts to find an acceptable initialization;
- BVAR: 50 posterior draws, two lags, 25 horizons, fixed Minnesota-prior
  hyperparameters, Cholesky ordering, and wall-clock reseeding inside the
  sampling function;
- computation: `parfor` is used across BVAR variants.

The 50-draw BVAR setting is inadequate for research-grade interval or tail
claims without a target-specific convergence and Monte Carlo error plan. The
clock reseed defeats the apparent top-level fixed seed for exact reproduction.
These are audit findings from source inspection, not demonstrated result errors;
no code was executed.

## Relation To Candidate 3

CTU changes the candidate in two ways.

First, it supplies a public, reproducible measurement alternative when
proprietary OptionMetrics data make the CC residual infeasible. That alternative
is broad group volatility from industrial production, not an equivalent NAICS4
forward-looking option treatment. It can support a measurement robustness arm
or nominate episodes/groups, but it cannot substitute into CC while preserving
the estimand.

Second, it makes the treatment ladder explicit:

1. realized industrial-production volatility or volatility-factor innovation;
2. CTU common and group-specific conditional volatility;
3. CC residualized forward-looking option volatility;
4. BDG-style second-moment news orthogonal to current realization;
5. explicit first-moment demand, productivity, finance, and policy news.

A credible Candidate 3 must say which rung is the treatment and must not infer
that agreement across rungs proves structural uncertainty. CTU does not observe
supplier rewiring or lumpy adjustment, so it cannot select among precautionary
pricing, within-link inaction, and network reorganization.

## Technical Verdict

`PUBLIC_SECTOR_VOLATILITY_MEASUREMENT_IS_FEASIBLE_BUT_RECURSIVE_VOLATILITY_INNOVATION_IS_NOT_AN_IDENTIFIED_INDUSTRY_UNCERTAINTY_SHOCK`

## Nonclaims

This unit does not establish a full final-article reading, code correctness,
posterior convergence, reliable 50-draw BVAR uncertainty, causal industry
responses, equivalence to option-implied uncertainty, first-moment-news
purging, a DSGE mechanism, a selected research question, or authorization to
run or build a model.

