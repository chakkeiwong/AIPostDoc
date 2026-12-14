# Cacciatore And Candian (2025): L4 Neighbor Technical Reading

Date: 2026-07-16

Status: `SUPPLEMENTARY_L4_UNCERTAINTY_NETWORK_NEIGHBOR_TECHNICALLY_READ_WITH_DATA_CODE_AND_IDENTIFICATION_LIMITS`

## Identity And Role

- Matteo Cacciatore and Giacomo Candian, *Uncertainty through the Production
  Network: Sectoral Origins and Macroeconomic Implications*.
- NBER Working Paper 33953, June 2025, DOI `10.3386/w33953`.
- Local 53-page PDF:
  `02_citation_closure/source_papers/cacciatore_candian_2025_uncertainty_through_production_network_nber_w33953.pdf`.
- SHA-256:
  `e63ccc90adb5fb0926b5d41c970bc1d96014dd8f0dcd12bbc1e6266986f74e16`.

This is a post-freeze L4 closest-neighbor unit, not a sixteenth frozen L2 unit.
It was retrieved because it directly occupies the generic uncertainty-network
question that Bloom left open. The source is an unrefereed NBER working paper;
no later publication was identified in the bounded search.

## Evidence Contract

The source asks whether industry-specific uncertainty propagates through input-
output linkages, whether its price and employment effects depend on where it
originates, and whether a multisector New Keynesian model with time-varying
sectoral volatility can reproduce those patterns.

The primary empirical criterion is the sign and timing of own, upstream, and
downstream uncertainty, employment, and PPI responses to residualized sectoral
option-implied volatility. The theoretical criterion is whether production
linkages plus precautionary price setting reproduce the asymmetric upstream
deflation/downstream inflation pattern. Model-data path similarity is not
structural identification, and the option residual is not assumed to reveal a
unique primitive supply or demand uncertainty process.

## Data And Industry Object

The paper uses OptionMetrics daily at-the-money 30-day implied volatilities for
NYSE/AMEX/NASDAQ option-issuing firms. It retains firms present for at least ten
years and industries in which covered firms account for at least 20 percent of
total industry employment, yielding measures for 244 NAICS four-digit
industries. Market-capitalization weighted firm implied volatility forms the
baseline daily industry measure. The authors also construct sales-weighted,
balanced-panel, and common-component variants.

The option measure is forward-looking market uncertainty about cash flows,
fundamentals, financing, ownership, or restructuring. It is not a primitive
technology-variance shock. Public listed option issuers may differ from private
firms and establishments, and OptionMetrics is a proprietary data dependency.

Industry employment and producer prices come from BLS data. A 2007 Use Table is
combined into a four-digit industry-by-industry total-requirements network.
Implied volatility is sampled from the final five trading days of a month, while
within-month supplier/customer controls use the first sixteen days to avoid
overlap.

## Shock Construction

For each industry `i`, source equation (2) regresses log square-root implied
volatility on:

- three lags of its own uncertainty;
- current and lagged aggregate implied volatility;
- current and lagged aggregate, own, supplier, and customer realized volatility;
- current and lagged upstream-supplier and downstream-customer implied volatility;
- an industry intercept.

The residual `nu_i,t` is the sectoral uncertainty innovation. The identification
logic assumes that first-moment shocks move realized volatility immediately,
while a symmetric uncertainty innovation has approximately zero mean impact on
squared returns. It also assumes a four-digit sector is too small to move
aggregate uncertainty contemporaneously. Both are substantive restrictions.
Controlling for current aggregate uncertainty can conservatively remove true
aggregate effects of a large sector; controlling for realized volatility does
not guarantee that all first-moment news is removed.

Supplier and customer uncertainty controls use fixed 2007 requirements:

```text
sigma_U_it = sum_k omega_ki sigma_kt,
sigma_D_it = sum_k omega_tilde_ik sigma_kt.
```

The residuals are reported as non-autocorrelated with average cross-industry
correlation 0.15. Large observations align with regulation, mergers,
technological transitions, and trade tensions. Those episodes make the residuals
interpretable, but each event can change expected first moments and financing as
well as uncertainty.

## Industry Local Projections

The monthly panel local projection in source equation (5) regresses cumulative
log changes in uncertainty, employment, or PPI from `t-1` through `t+h` on the
own residual and requirements-weighted residuals originating upstream and
downstream. It includes horizon-industry effects, time effects, and twelve lags
of outcome growth. Ninety-percent intervals are clustered at NAICS four digits.

A one-standard-deviation own shock raises the industry implied-volatility measure
by roughly 8 percent. The reported responses are:

- own uncertainty rises moderately persistently;
- connected-industry uncertainty rises briefly;
- own employment falls by up to about 0.15 percent;
- supplier and customer employment both fall;
- own PPI rises;
- supplier PPI falls, consistent with lower intermediate demand;
- customer PPI rises, consistent with higher input costs;
- downstream employment declines with a delay relative to the own and upstream
  declines.

Alternative option weights, balanced issuer samples, common-component
volatility, and simpler first-stage controls preserve the qualitative pattern.
Because the three exposure innovations have different standard deviations, the
own/upstream/downstream coefficient magnitudes cannot be compared mechanically.

## Aggregate Evidence

The source aggregates sectoral residuals using average industry gross-output
shares and estimates aggregate local projections. Aggregate implied volatility
rises, employment falls persistently, and core CPI is not significant when all
origins are pooled. When shocks are restricted to the top upstreamness decile,
core CPI rises persistently; bottom-decile shocks do not yield that inflationary
pattern. Origin therefore matters for price signs.

This aggregation is a weighted residual index, not an external instrument. The
origin split changes the shock composition and the option-issuer population.
The result is useful evidence against a representative aggregate uncertainty
shock, not a causal ranking of individual sectors.

## Multisector New Keynesian Mechanism

The theoretical model has a representative household, sector-specific labor,
CES labor/intermediate production, sectoral Calvo prices, a Taylor rule, and
sectoral productivity processes with stochastic volatility. Third-order
perturbation is required because first-order dynamics eliminate volatility
shocks. Impulse responses compare two 5,000-period paths with one volatility
innovation at period 4,500.

In the no-network economy, uncertainty about future marginal costs induces
Calvo firms to raise precautionary markups. Own prices rise and own employment
falls. Household precautionary saving produces deflationary general-equilibrium
spillovers elsewhere, which contradict the observed downstream price increase.

With the production network:

- higher own prices raise customer marginal costs and downstream inflation;
- input-price increases reduce downstream input demand;
- labor-input complementarity makes downstream employment fall more;
- reduced own production lowers demand for supplier output, causing upstream
  deflation and employment loss.

The model therefore matches the source's central price-sign pattern. An
aggregate uncertainty shock instead raises prices across all sectors and cannot
produce the asymmetric upstream/downstream response.

## Defaults, Calibration, And Scope

The transparent baseline has three sectors in a linear chain. Monthly defaults
include risk aversion 80, Frisch elasticity 2.25, within-sector elasticity 6
(33-percent markup), Calvo nonadjustment 0.7, Taylor smoothing 0.8, inflation
coefficient 1.5, and labor-input elasticity 0.5. The volatility persistence
`0.80` and scale `0.40` are chosen to match the own employment response relative
to conditional returns volatility. A separate non-fundamental risk shock helps
match returns volatility but does not affect macro quantities.

The empirical-network check collapses 57 NAICS three-digit industries into
three upstreamness groups, averages 1995--2015 BEA networks, and imports sector
price frequencies. Cobb-Douglas production weakens downstream employment
propagation. Demand-side uncertainty in government purchases retains the
qualitative sign pattern.

These are mechanism and sensitivity results, not estimation of the DSGE. The
model has no capital, investment, non-convex adjustment, firm finance, entry,
inventories, or industry-specific labor mobility. It cannot test Bloom's
inaction/reallocation mechanism.

## Code And Replication Boundary

The NBER page and an exact-title GitHub repository query were checked on
2026-07-16. No public replication link or exact-title repository was exposed.
No OptionMetrics data, first stage, network construction, local projection,
third-order solution, or model simulation was executed. The printed empirical
and model results remain source evidence.

## L4 Consequence

The generic question "how does uncertainty propagate through industries and
production networks?" is substantially answered. The source already supplies:

- an industry uncertainty measure;
- a residual identification design;
- own/upstream/downstream quantity and price responses;
- aggregate origin heterogeneity;
- a multisector New Keynesian mechanism.

One narrower mechanism question survives:

> Can Bloom-style non-convex capital and labor inaction explain incremental
> industry investment, employment, and reallocation timing beyond the
> precautionary-pricing network mechanism that Cacciatore--Candian use to match
> the PPI signs?

That candidate is scientifically distinct because the 2025 model contains no
capital or inaction. It is high cost and currently under-supported: industry-
specific non-convex adjustment parameters are absent, the option data are
proprietary, and adding high-dimensional lumpy adjustment to a third-order
network DSGE may be computationally prohibitive. A reduced mechanism comparison
would need to precede any full model.

## Technical Verdict

`GENERIC_UNCERTAINTY_NETWORK_QUESTION_SUBSTANTIALLY_ANSWERED_INACTION_DELTA_SURVIVES_WITH_HIGH_COST`

## Nonclaims

This reading does not establish a primitive uncertainty shock, exact
replication, code fidelity, causal sector-origin rankings, DSGE estimation,
policy optimality, a selected uncertainty question, a primary benchmark, or
authorization to construct a model.
