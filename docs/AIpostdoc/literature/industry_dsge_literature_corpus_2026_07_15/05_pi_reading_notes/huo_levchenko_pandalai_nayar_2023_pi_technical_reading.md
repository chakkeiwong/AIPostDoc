# Huo, Levchenko, And Pandalai-Nayar (2023/2025) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_MARCH_2023_NBER_REVISION_FINAL_TEXT_BLOCKED_NO_CODE_EXECUTION`

## Source Identity And Evidence Contract

The technical source is Zhen Huo, Andrei A. Levchenko, and Nitya
Pandalai-Nayar, *International Comovement in the Global Production Network*,
NBER Working Paper 25978, revised March 2023. The 83-page local PDF has SHA-256
`c666a12f9eaf931a148c643170e32e362d7a590083191ba5555f15a7313ecd9f`.

The final article is in the *Review of Economic Studies* 92(1), 365--403,
online 29 March 2024 and print 2025. Its correct DOI is
`10.1093/restud/rdae033`. The previously recorded DOI
`10.1093/restud/rdac056` resolves to an unrelated paper and is rejected. OUP
final- and accepted-manuscript routes returned HTTP 403, so final-version
equation, table, and appendix changes remain unchecked. All technical claims
below are attributed to the March 2023 NBER revision.

The source-unit question is:

> Conditional on the paper's multi-country, multisector network model and
> estimated elasticities, what share of observed international GDP comovement
> is assigned to cross-border production-network transmission rather than
> covariance in recovered shocks?

The primary criterion is the additive model decomposition of G7 GDP
correlations. Parameter and model extensions can support or veto robustness;
fitting total GDP correlation cannot, because shocks are inverted to reproduce
every country-sector value-added path. The unit is vetoed as causal evidence
about an identified foreign shock or a receiving industry's impulse response.

Under that contract, the result is supported: in the preferred G7 calibration,
recovered-shock covariance accounts for `0.290` of mean model GDP correlation
`0.350`; bilateral and multilateral transmission contribute `0.014` and
`0.046`. Thus transmission is economically nonzero but only about 17 percent
of the fitted mean correlation, while recovered-shock covariance supplies about
83 percent.

## Accounting Object And Decomposition

There are `N` countries and `J` sectors. Real GDP is base-year-price value
added, not gross output [eq. (2.1)]. A first-order representation writes country
`n` GDP growth as the sum of elasticities `s_(mi,k)^n` times current and lagged
country-sector shocks [eq. (2.2)]. Those elasticities form a global influence
matrix and include direct input links, higher-order links, relative-price
responses, factor supply, and other general-equilibrium effects.

For a country pair `(n,m)`, the source partitions each GDP movement into:

- `D`: effects of the country's own shocks;
- `P`: effects of the paired partner's shocks;
- `T`: effects of third-country shocks.

Equation (2.4) then separates bilateral GDP correlation into shock correlation
`Cov(D_n,D_m)`, bilateral transmission terms involving `D` and `P`, and
multilateral terms involving `T`. This is an exact covariance bookkeeping
identity once the influence vectors, shock process, and GDP standard deviations
are supplied. It does not identify the primitive shocks or the influence matrix
without a model.

Equations (2.5)--(2.6) separately decompose comovement across current and lagged
shock innovations. Innovations may have an unrestricted contemporaneous
country-sector covariance matrix but are uncorrelated across dates; persistence
and lagged propagation are encoded in the influence vectors. This distinction
matters because "correlated shocks" means covariance in model innovations, not
common observed shock labels.

## Dynamic Multi-Country Network Model

Each country has a representative household with GHH preferences, consumption,
sector-specific labor supply, and sector-specific capital. GHH preferences mute
wealth and interest-rate effects on labor. Labor is neither fixed by sector nor
perfectly mobile: relative sector hours respond to relative real wages with
Frisch elasticity `psi`. Investment becomes usable capital after one annual
period [eqs. (3.1)--(3.3)]. The baseline has financial autarky; complete markets
are an extension.

Final use is Cobb-Douglas across sector bundles and Armington CES across source
countries within a sector, with elasticity `rho` [eqs. (3.4)--(3.5)]. Competitive
constant-returns firms combine sector-specific capital and labor with a CES
bundle of inputs from every country-sector. The intermediate-input Armington
elasticity is `epsilon` [eqs. (3.7)--(3.10)]. Both final and intermediate trade
face iceberg costs. Trade balance closes final expenditure in the baseline
[eqs. (3.11)--(3.12)]. Goods prices are flexible and there are no markups or
goods-price rigidities.

Proposition 3.1 gives the first-order impact solution

```text
ln Y_t = Lambda [ln Z_t + eta (I-alpha) ln K_t],       [eq. (3.13)]
```

where `Lambda` is a nonlinear function of final-use shares, intermediate-use
shares, factor shares, `rho`, `epsilon`, and `psi` [eq. (3.14)]. Capital is
predetermined on impact, so this influence matrix is determined by
intratemporal conditions. It is not the raw IO matrix: substitution and factor
supply can make elements negative even where expenditure shares are positive.

Proposition 3.2 converts gross output to real GDP [eqs. (3.17)--(3.18)]. A
foreign TFP shock has no direct accounting term in domestic value added. It
changes domestic GDP because the induced demand and relative-price movements
change domestic hours. Endogenous factor supply is therefore the operative
cross-border real-GDP transmission channel. With exogenous factors, foreign
shocks cannot change measured domestic GDP in this setup.

Under unit substitution elasticities, Corollary 3.3 expresses the hours
influence matrix as a nonnegative path expansion [eq. (3.19)]. More foreign
input or final demand and a larger Frisch elasticity strengthen international
transmission. Away from unit elasticities, foreign same-sector productivity can
reduce home sector output through substitution.

The impact allocation coincides with the corresponding static network model
conditional on capital and expenditure shares. Dynamics enter through capital
accumulation, expectations, and the shock law [Propositions 3.4--3.5]. This is a
DSGE-type dynamic network model, but its headline comovement is mostly an
intratemporal impact result rather than a capital-propagation result.

## Data, Parameters, And Shock Recovery

The dynamic sample is the G7 over 1978--2007 with 30 harmonized sectors and an
aggregate rest of world. Annual real value added, hours, capital, gross output,
and deflators come mainly from KLEMS 2009. Final and intermediate bilateral
shares come from WIOD 2013. Factor and value-added shares come from KLEMS;
sector depreciation comes from 2001 BEA rates. Network and production shares
are time-averaged, imposing a fixed-network approximation on the main exercise.

The preferred elasticities are:

| Parameter | Estimate | Main source design |
| --- | ---: | --- |
| final-use substitution `rho` | `1.43` | double-differenced share-price IV |
| intermediate substitution `epsilon` | `0.89` | double-differenced share-price IV |
| Frisch labor supply `psi` | `0.723` | pooled model-based nonlinear least squares |

For `rho` and `epsilon`, relative source-country share changes are regressed on
relative prices with source-destination-reference-time fixed effects. The
preferred IV uses relative Solow residuals; the baseline sample uses non-G7
destinations and G7 source/reference countries. Appendix Table A4 reports IV
standard errors `0.09` and `0.17` under preferred weights and strong reported
first stages. The exclusion restriction still requires source TFP not to move
destination tastes or trade costs conditional on those fixed effects.

The Frisch estimate is more structurally demanding. Supplier shocks qualify as
labor-demand shifters when the supplier is in the top 30 percent of input
importance but the bottom 10 percent of final-consumption importance. A pooled
nonlinear least-squares problem then fits hours using the model influence matrix
[eq. (C.4)]. This relies on selected Solow residuals being orthogonal to the
using sector's labor-supply error. The paper acknowledges hours composition,
short time series, pooling, and model nonlinearity as limitations and reports
`psi=0.75` as an external comparator.

The baseline composite shock is recovered by inverting the model so that the
entire country-sector value-added history is matched [eq. (4.1)]. In the static
case this is one matrix inversion. In the dynamic case, policy functions depend
on perceived shock laws, while those laws can be estimated only after recovering
shocks. The authors iterate between recovery and estimation until perceived and
estimated laws coincide.

The shock law permits country-sector persistence, common within-country lagged
cross-sector spillovers, and an unrestricted contemporaneous covariance matrix,
but excludes baseline lagged cross-border spillovers [eq. (4.2)]. Alternative
within-sector cross-border lags are reported as quantitatively similar. The
pre-sample shock history is set to zero. These are material state-law
restrictions, not harmless computational details.

The recovered one-shock object is a composite supply residual. Technology and
primary-factor supply shifts are observationally equivalent for output up to a
scale, and capital deviations not explained by the model are also absorbed.
The residual can therefore contain reduced-form monetary, sentiment, financial,
or other demand mechanisms. Calling it TFP or an externally identified shock
would be wrong.

## Quantitative Result And Robustness

For 21 G7 pairs, Table 2 reports:

| Component | Mean GDP correlation |
| --- | ---: |
| data | `0.358` |
| dynamic model | `0.350` |
| recovered-shock correlation | `0.290` |
| bilateral transmission | `0.014` |
| multilateral transmission | `0.046` |

The small model-data gap reflects model versus data Domar weights and imposed
trade balance. The much larger fact is mechanical fit: recovered shocks target
country-sector value added, so total GDP correlation is not an out-of-sample
model success. What is estimated is how the model allocates that fitted
correlation between covariance and influence.

Transmission is cross-sectionally sensible but too small to match levels under
i.i.d. shocks. Negative country-pair correlations are assigned entirely to
recovered shocks because the preferred model's transmission terms are positive.
The contemporaneous response contributes more than 95 percent of total
comovement. Capital creates rich and persistent individual responses, but
domestic and foreign responses have different magnitudes and peak timing, so
their delayed covariance is small.

Lower `rho` or `epsilon` strengthens complementarity and foreign demand; higher
`psi` strengthens factor response. The paper draws 1,000 elasticity triplets,
re-estimating `psi` and re-recovering shocks for each. Extreme combinations can
assign about half of comovement to transmission, but most mass assigns more than
70 percent to recovered-shock correlation. This is parameter uncertainty
conditional on the model and approximate sampling distributions, not model
uncertainty.

In the trade-autarky comparison [eq. (4.3)], trade raises bilateral and
multilateral transmission but lowers the domestic influence of home shocks.
Because home shocks are positively correlated across countries, that domestic
influence change offsets part of trade's synchronizing effect. Autarky is
constructed by reallocating foreign expenditure to same-sector domestic supply.
It is not generated by literally sending trade costs to infinity: with the
estimated short-run `epsilon<1`, that operation perversely raises import shares.
The source interprets its construction as a limiting long-run case with the
elasticity approaching one from above.

Intermediate-input trade has more than twice the average synchronizing effect
of final-goods trade in the source's partial shutdowns. But the standard
trade-comovement slope is not a transmission estimate: Appendix Table A10
assigns `0.73` of the model slope `0.85` to the relationship between trade
intensity and recovered-shock correlation, and only `0.12` to transmission.

## Static, Multiple-Shock, And Market Extensions

The static G7 model gives nearly the same decomposition: shock correlation
`0.293`, bilateral transmission `0.014`, and multilateral transmission `0.043`.
For 29 countries over the shorter sample, the corresponding means are `0.149`,
`0.005`, and `0.039` around model correlation `0.193`. The relative conclusion
therefore survives broader country coverage without the dynamic shock law.
The first-order and exact static GDP-growth solutions correlate `0.998` for the
recovered sample shocks [Appendix B.3]. That validates this local approximation
for the observed exercise, not for arbitrary large shocks; visible errors arise
under extreme 50--95 percent experiments.

The four-shock business-cycle-accounting extension separately recovers TFP,
labor, intermediate-input, and investment wedges from value added, hours,
capital, and materials. Investment-wedge recovery still requires the dynamic
fixed point. Table 3 assigns `0.288` to shock correlation, `0.052` to bilateral
transmission, and `0.010` to multilateral transmission, leaving the headline
share essentially unchanged.

No single wedge dominates under all metrics. Removing labor lowers mean
correlation by nearly 60 percent. In covariance Shapley shares, labor is `0.426`,
investment `0.316`, TFP `0.287`, and intermediates `-0.028`. Investment and
intermediate wedges alone generate high correlation but too little GDP
volatility; intermediate-driven GDP is nearly uncorrelated with observed GDP.
TFP plus labor generates correlation `0.280`, about 80 percent of observed
correlation, GDP volatility `1.487` versus `1.745`, and correlation `0.903` with
observed GDP. These are accounting-wedge fit statements, not identified causal
shock contributions.

Real wage persistence [eq. (5.5)] makes labor demand determined and behaves on
impact like a higher Frisch elasticity [Proposition 5.1]. Transmission rises,
but recovered-shock covariance remains above half even at `lambda=0.5`. This is
not a full Calvo wage block: the wage rule is backward-looking, rigid in real
terms, and avoids specifying national monetary policies.

Under complete state-contingent markets, positive foreign productivity raises
consumption but tends to lower foreign labor supply and dampen terms-of-trade
movements. Measured GDP transmission weakens relative to financial autarky.
This result applies to real supply shocks in complete markets; it does not show
that observed financial flows or financial shocks are unimportant.

## Sectoral And Shock-Identity Evidence

The appendix attributes larger gross contributions to large service sectors,
including wholesale/retail trade and real estate. Financial intermediation,
health/social work, and transport equipment can contribute negatively. At the
sector level, as at the aggregate level, recovered-shock correlation dominates
transmission. These are contributions to country-pair GDP covariance, not
industry impulse responses or causal sector rankings.

Factor decompositions find detectable global, country, and sector components,
but no dominant common factor except for investment. For the composite shock,
mean variance shares are `0.13` global, `0.20` country, and `0.13` sector. For
investment, the respective shares are `0.28`, `0.54`, and `0.10`; country-time
effects alone have partial `R2=0.91`. Most non-investment residual variation
remains idiosyncratic.

Appendix Table A11 projects U.S. recovered wedges on externally identified TFP,
news, sentiment, monetary, fiscal, oil, financial, and uncertainty series. Only
30 annual observations are available and no category maps cleanly to a recovered
wedge. Joint `R2` ranges from `0.32` for the intermediate wedge to `0.59` for
investment. This exercise confirms broad resemblance, not shock identity or
international causality.

## Mapping To The Industry-DSGE Mission

HLPN supplies four useful disciplines for a future industry-response question:

1. separate primitive shock covariance from transmission through an influence
   matrix;
2. distinguish gross output, sectoral value added, and country GDP before
   comparing responses;
3. treat IO shares and substitution/factor-supply elasticities jointly rather
   than reading propagation directly from a Leontief inverse;
4. compare impact propagation with delayed capital propagation instead of
   presuming dynamics raise comovement.

It does not supply an identified industry response to an observed foreign
shock. Its headline outcome is bilateral country GDP correlation; country-sector
value-added paths are targets; shocks are model residuals; networks and factor
supply are fixed or time-averaged; prices are flexible; and the sectoral appendix
allocates covariance rather than tracing causal IRFs. An external-transmission
candidate would need an externally dated foreign disturbance, predetermined
industry trade/IO exposure, domestic industry outcomes, and nested tests that
separate common shock covariance from direct and higher-order transmission.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| G7 1978--2007 dynamic sample | KLEMS coverage | rich countries and old IO structure do not generalize | 29-country static comparison | source sample limit |
| fixed/time-averaged network shares | source quantification | changing specialization is assigned to shocks | time-varying-share decomposition | convenience assumption |
| `rho=1.43`, `epsilon=0.89` | source IV appendix | exclusion or measurement errors change influence signs and magnitudes | OLS/IV/weights/instrument variants | estimated, model conditional |
| `psi=0.723` | source pooled NLS | selected suppliers shift labor supply or pooling hides heterogeneity | external `0.75` comparator and joint draws | weakly identified structural estimate |
| GHH preferences | source baseline | muted wealth effects overstate labor/GDP transmission | complete-market/non-GHH extension | tractability choice |
| financial autarky | source baseline | omits observed capital-flow propagation | complete-markets polar comparator | baseline, not empirical fact |
| composite shock inversion | source eq. (4.1) | misspecification is labeled a correlated primitive shock | four-shock and external-shock projection exercises | accounting residual |
| unrestricted contemporaneous covariance | source eq. (4.2) | fit is obtained through residual covariance | report i.i.d.-shock transmission level | deliberate decomposition choice |
| restricted lagged spillovers | source eq. (4.2) | delayed foreign propagation is understated | alternative lag structure | parsimonious state law |
| first-order solution | source propositions | nonlinear size/reallocation effects are missed | exact static comparison | supported locally only |
| constructed autarky | source sec. 4.6.2 | reallocation differs from a feasible trade-cost transition | report `epsilon<1` paradox explicitly | illustrative counterfactual |
| real wage rigidity rule | source sec. 5.3 | backward-looking demand-determined labor is not a monetary NK wage block | compare only as sensitivity | polar extension |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| recovered-shock covariance dominates preferred G7 decomposition | `0.290` of model correlation `0.350` versus transmission `0.060` | total fit is mechanical and shocks are residuals | model and elasticity dependence | retain as conditional decomposition | identified common shocks explain 83% |
| transmission is positive but a minority | bilateral plus multilateral components and elasticity draws | can approach half under unlikely elasticities | substitution and labor response | retain nested transmission comparator | networks are unimportant |
| delayed capital propagation adds little comovement | impact contributes over 95% and static G7 is nearly identical | four-shock investment wedge raises delayed role somewhat | shock law and annual timing | keep impact/dynamic separation | capital has no sectoral effect |
| TFP plus labor is the best parsimonious wedge subset in source metrics | correlation, volatility, and data alignment jointly dominate other two-wedge simplifications | wedges are not externally identified | cross-wedge covariance and residual interpretation | treat as hypothesis generator | TFP and labor are true causal shocks |
| trade changes domestic and foreign influence | trade-autarky decomposition has positive transmission and negative domestic-influence term | autarky is constructed under an elasticity limit | long-run network adjustment | preserve whole-network counterfactual warning | observed trade causally sets comovement slope |
| source unit complete for L2 | model, proofs, estimation, recovery, and extensions inspected | final OUP text and code inaccessible; no execution | final-version delta and reproducibility | proceed to uncertainty unit | external industry transmission established |

## Post-Reading Red Team

The strongest alternative explanation is not that the arithmetic decomposition
is wrong, but that model misspecification is concentrated in the recovered
residual covariance. Any omitted common monetary, financial, demand, policy, or
measurement component that moves value added across countries becomes a
"correlated shock." A weak transmission block can therefore mechanically create
large correlated residuals even if the true omitted propagation mechanism is
international.

A second concern is joint identification: elasticities determine the influence
matrix, which determines recovered shocks, which determine the covariance being
decomposed. Re-recovering shocks under parameter draws properly acknowledges
local estimation uncertainty but not alternate preferences, markups, sticky
goods prices, inventories, multinational links, financial networks, or
time-varying trade structure.

The conditional conclusion would be overturned by a comparably disciplined
model with externally measured shocks and a stronger, source-supported
transmission matrix that reproduces the same value-added paths without large
cross-border residual covariance. The industry mission would require positive
evidence, not merely survival of this red team. The correct state is
`international_network_transmission_positive_but_minority_conditional_on_recovered_shocks_industry_causal_irf_open`.
