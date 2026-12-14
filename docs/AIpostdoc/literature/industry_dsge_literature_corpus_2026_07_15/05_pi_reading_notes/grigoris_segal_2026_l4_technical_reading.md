# Grigoris--Segal 2026 L4 Technical Reading

Source identity: Fotis Grigoris and Gill Segal, *Investment Under Upstream and
Downstream Uncertainty*, *Journal of Finance* 81(1), 413--457, DOI
`10.1111/jofi.70010`.

Reading state: `L4_TECHNICAL_READ_COMPLETE_AUTHOR_MAIN_APPENDIX_CORRECTIONS_NO_CODE`

## Why This Source Can Change Candidate 3

The provisional uncertainty candidate asks whether industrial responses reflect
precautionary pricing, non-convex investment/hiring inaction, or supplier
rewiring. Grigoris--Segal is the closest investment neighbor found so far. It
already combines supplier/customer uncertainty, a non-convex real-options
model, investment and employment outcomes, a time-to-build discriminator, and
aggregate response evidence. It therefore makes a generic proposal to "add
real-options investment and hiring" redundant unless the surviving question
uses a common treatment and directly distinguishes mechanisms the source leaves
observationally separate.

## Sources Inspected

- 58-page current author-hosted main paper, SHA-256
  `40bb9bd07d53f9f13a860d158ed6b1c823b64777f8adad3741e0dfa117107bdc`.
- 64-page current author-hosted Internet Appendix, SHA-256
  `a98fd4901e4e969edf3b80c787a839018fd441d705262a69afbbe085bb56c567`.
- 2-page author correction note, SHA-256
  `bec25e099cd30c08750984e9b54ff298f2f08843ca4a8fb0eebef3c16e63559c`.

The publisher PDF/XML were 403-blocked. No public code or data package was
located on the checked author and exact-title routes. Nothing was executed.

## Research Object And Agents

The theory is a focal-firm partial-equilibrium real-options problem. Installed
input capacity `k` produces output with decreasing returns. The focal firm pays
stochastic input prices to a supplier and receives stochastic output prices
from a customer. It may contract immediately or pay a fixed expansion cost and
enter an `H`-period build state. A quadratic adjustment cost applies on both
sides, and disinvestment makes capacity partially reversible.

Supplier and customer firms are symmetric neoclassical supporting objects used
to map their returns to the focal firm's input and output price uncertainty.
They are not connected through a market-clearing multisector economy. There is
no household, labor supply, monetary or fiscal authority, nominal rigidity,
resource constraint, production-network equilibrium, or welfare object. The
source is therefore mechanism evidence for investment, not an industry DSGE
foundation.

## Timing And State Equations

Main equation (1) defines period profit as

```text
pi_t = P_out,t k_t^alpha - omega k_t - P_in,t delta k_t.
```

For each input/output price `j`, equations (2)--(3) impose symmetric stochastic-
volatility laws,

```text
p_j,t+1 = rho_p p_j,t + sigma_p exp(sigma_j,t) epsilon_j,t+1,
sigma_j,t+1 = rho_sigma sigma_j,t + sigma_w eta_j,t+1.
```

The expansion branch of Bellman equation (4) pays the fixed cost `f k`, buys the
first share `w_1(k'-k)`, and enters `V_build`. Equation (5) recursively pays the
remaining input shares until `tau=0`, at which point the larger capacity becomes
productive. Contraction instead sells inputs at the current input price and
moves directly to `k'`. Thus expansion and contraction are structurally
asymmetric even though the two price processes are deliberately symmetric.

The baseline `H=1` is a standard-model convention. The long-build comparison
sets `H=8` quarters using the average construction lag in Bar-Ilan--Strange
(1996). That is a transferred project-level number, not a measured build lag for
the public-firm sample or an estimated industry parameter. The empirical paper
does not observe `H`: inverse depreciation, the Gomes--Kogan--Yogo sector split,
and R&D intensity are proxies that can also capture durability, growth options,
technology, and capital composition.

## Mechanism

Upstream uncertainty increases the option value of waiting for a favorable
input cost, so expansion thresholds rise. Downstream uncertainty has a standard
bad-news option value but also a good-news opportunity-cost channel: with a long
build time, waiting can forfeit high output prices that arrive before new
capacity is ready. In the calibrated long-build case, that opportunity cost can
make downstream uncertainty lower the expansion threshold.

This is a policy-function inaction region. The empirical side never observes
the model's plant or project action thresholds, action spells, or pause--rebound
hazard. Investment rates and related annual outcomes can be consistent with the
mechanism but do not identify inaction as the operative margin.

## Solution And Calibration

The model uses value-function iteration. Appendix VI discretizes each price and
volatility process with Tauchen grids, densifies price grids near free
boundaries, and uses 121 unequal capital points around a stochastic steady
state. Value and build-state functions iterate until a tolerance `epsilon`, but
the inspected source does not give the numerical value of `epsilon`. The
simulation settings are 1,000 burn-in quarters and 10,000 retained quarters for
population and threshold paths.

Quarterly calibration fixes `alpha=0.4`, `beta=0.997`, `delta=0.025`,
`f=0.020`, `b=0.010`, `rho_p=rho_sigma=0.95`, `sigma_p=0.20`, and
`sigma_w=0.10`; operating leverage is shut down in the benchmark. Six price,
volatility, and adjustment parameters are selected against eight annual
investment, sales-growth, and profitability moments. The confidence bands in
the model table are broad, sales-growth volatility is high relative to the data,
and no source code or numerical reproduction is available in this unit. The
quantification illustrates the mechanism; it does not estimate an industry DSGE
or validate `H=8` for the empirical firms.

## Firm Data And Treatment Construction

The sample links CRSP/Compustat public firms to suppliers and customers using
Compustat Segments and FactSet Revere over 1976--2019. Segments records only
material customers, normally at least 10 percent of sales; FactSet is broader
but begins later and supplies no transaction-flow weights. The baseline gives
linked partners equal weight and defines upstream/downstream uncertainty as the
average prior-year realized daily stock-return volatility of suppliers/customers.
Sales and COGS weights are robustness treatments. Own-firm volatility is
controlled separately. Option-implied and idiosyncratic return volatility are
also robustness measures, not the baseline treatment.

These objects differ from Cacciatore--Candian's residualized NAICS4 option
volatility and Berger--Dew-Becker--Giglio's future-variance news innovation.
Realized return volatility may contain first-moment demand, productivity,
financial, and price news. Own volatility and fixed effects do not purge those
components.

## Firm Regression Evidence

Equation (10) is a contemporaneous firm/year fixed-effect regression of
investment or another annual outcome on own and either upstream or downstream
uncertainty plus firm controls. Standard errors are clustered by firm and all
regressors are scaled by unconditional standard deviations. With controls, a
one-standard-deviation upstream increase is associated with about `-0.03` in
the investment rate and a downstream increase with about `+0.03`. Working
capital, hiring, COGS, and intangible investment generally show the same
directional asymmetry, though the downstream associations are weaker.

Equation (11) interacts downstream uncertainty with long/short time-to-build
proxies. Long groups have more positive slopes, but several pairwise Wald tests
are only at the 10 percent level. The grouping variables are not direct build-
time observations and may select other dimensions. Reversibility is proxied by
industry capital redeployability and yields a distinct real-options comparison.
These are informative cross-sectional restrictions, not clean shocks.

## Appendix IV Audit

Appendix VIII.D instruments each firm's 12-month change in realized volatility
using its non-directional exposure to changes in volatility of oil, seven
exchange rates, and economic policy uncertainty, following Alfaro--Bloom--Lin.
The fitted firm volatility is then aggregated across partners into generated
upstream/downstream measures.

The inspected appendix reports the second-stage interaction table but no
first-stage coefficients, partial `F` statistic, weak-instrument-robust
inference, overidentification test, or direct exclusion diagnostic. Aggregate
oil, currency, and policy-volatility changes can affect focal investment through
levels, demand, input costs, finance, and the focal firm's own exposure, so the
exclusion restriction is material rather than automatic. The appendix omits own
uncertainty in this IV table. Several highlighted coefficients themselves are
imprecise: downstream-long is `0.31` with `t=0.38`, and upstream-low-
reversibility is `-1.62` with `t=-1.54`; the reported evidence more clearly
supports differences across some groups than nonzero effects in each named
cell. The authors appropriately call the IV evidence suggestive in the main
text. It does not establish clean causal uncertainty treatment.

## Macro Construction And Local Projections

Monthly macro upstream/downstream portfolios classify industries using BEA
input-output vertical-position scores and aggregate public-firm realized return
volatility within high/low groups. Equation (13) jointly enters contemporaneous
upstream and downstream uncertainty in smooth local projections for quarterly
growth and asset-price outcomes, with four lags of the outcome, both uncertainty
series, market return, term/default spreads, and inflation. Variables are
standardized; bands are 90 percent. Reported upstream responses are
contractionary and downstream responses weaker and expansionary.

These are predictive response functions to constructed contemporaneous
volatility measures, not externally identified structural shocks. Adding
contemporaneous controls or using option-implied volatility does not impose an
equal future-volatility path, purge first-moment news, or resolve reverse
causality. The paper's ex-ante asset-pricing measure is a fitted predictable
component of future realized volatility, not BDG's second-moment news shock.

## Correction And Internal Consistency

The January 2026 author correction note fixes: the input-volatility legend in
Figure 2, a Figure 5/6 reference, and the sign wording for future consumption
growth. It does not address main Section III.F, which says the IV establishes a
positive upstream and negative downstream investment effect. That sentence is
wrong relative to the paper's own tables, hypotheses, appendix prose, and
conclusion, which consistently report upstream negative and downstream positive.
It is classified as a likely unresolved source-reporting typo, not a competing
result.

## Candidate 3 Verdict

| Decision field | Verdict |
| --- | --- |
| Primary criterion | Generic upstream/downstream uncertainty effects on investment, hiring, working capital, COGS, and intangibles are already documented with a time-to-build real-options interpretation. |
| Promotion veto | The treatment is realized partner-return volatility, inaction is latent in a partial-equilibrium policy function, and neither firm regressions nor macro LPs identify a common uncertainty shock. |
| Main uncertainty | Whether a common treatment can distinguish precautionary pricing, observed within-link inaction, and supplier rewiring at one horizon. |
| Next justified action | Retain only a mechanism-discrimination Candidate 3, technically audit the network-GE neighbor, and require direct action/link outcomes plus first-moment and expected-versus-realized volatility controls. |
| Not concluded | The paper is wrong, the real-options channel is causal, inaction is observed, supplier rewiring is absent, or an industry DSGE benchmark is selected. |

The source substantially occupies the investment/hiring half of the old
candidate. A surviving question must use the same industry episode/treatment to
compare mechanisms, not place unrelated CC, Bloom, Grigoris--Segal, and Kopytov
objects side by side and call sign differences discrimination.
