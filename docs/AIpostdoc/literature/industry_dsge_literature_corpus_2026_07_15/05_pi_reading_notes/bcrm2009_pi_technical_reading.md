# Bouakez-Cardia-Ruge-Murcia (2009) PI Technical Reading

Date: 2026-07-15

Status: `L2_SOURCE_NOTE_COMPLETE_WITH_VERSION_CODE_AND_VALIDATION_LIMITS`

## Source And Reading Boundary

This note reads the 46-page July 2005 CIREQ working-paper version of *The
Transmission of Monetary Policy in a Multi-Sector Economy*, later published by
Bouakez, Cardia, and Ruge-Murcia in 2009. The durable PDF has SHA-256
`b0437912867ceb5b4a48169373765f1410038e6d954f685f5b9b234f2deef6c3`.

The reading covers Sections 2-5, equations (1)-(30), Tables 1-6, and the figure
descriptions. This version has no separate technical appendix. The published
article, unpublished Taylor-rule calculations, data, estimation code, and any
replication package have not been inspected. Equation and section references
below therefore refer to the working paper. This is one completed source note;
it does not pass L2 or select BCRM as a benchmark.

## Scientific Question And Answer

The paper asks whether heterogeneous production sectors change monetary-policy
transmission relative to a symmetric sticky-price DSGE model, and whether a
single structural model can explain different industry responses. Its answer
has two parts:

1. sectoral heterogeneity matters greatly for the composition of responses;
   price stickiness in services and durable manufacturing creates real effects,
   while material-input and capital-flow linkages transmit them to other
   sectors; and
2. with moderate labor and capital reallocation, the aggregate responses are
   close to those of a symmetric model.

This is an important separation for the present lane. A model can add genuine
industry-level explanatory content while adding little aggregate forecasting
content. Aggregate fit is therefore not a sufficient test of an industry model.

## Agents, Markets, And Timing

The economy has a representative, infinitely lived household, one
monopolistically competitive representative firm in each of `J` sectors, and a
government combining fiscal and monetary authorities. Population and the time
endowment are normalized to one.

The household chooses sectoral consumption and labor, money, a one-period
nominal bond, and equity in every sector. It enters period `t` with lagged money,
bonds, and shares, receives wages, interest, dividends, and a lump-sum transfer,
then buys consumption and next-period assets. Consumption is CES across sectoral
goods. Labor is a differentiated CES-like aggregate across sectors; finite
`varsigma` permits sectoral wages and hours to differ even with one household.
Money enters utility directly.

Each sector owns beginning-of-period capital, hires its sectoral labor, and
combines them with a CES material-input bundle. Current investment creates
`k_(t+1)` through a sector-specific investment bundle. Firms choose labor,
bilateral material and investment purchases, next capital, and the current
nominal price. Households own firms, so profits are discounted with the
household marginal-utility kernel.

Private bonds net to zero in equilibrium and sectoral shares sum to one.
Relative prices, real wages, and allocations are not symmetric. This creates
`J` capital and `J` relative-price states and a steady-state system of
`2 J^2 + J` nonlinear equations.

## Core Mathematical Structure

The household block is defined by expected discounted utility in equation (1),
the sectoral consumption aggregator and price index in (2)-(3), the sectoral
labor aggregator in (4), log utility in consumption, real money, and leisure in
(5), and the real budget constraint in (6). Sectoral consumption demand in (7)
has elasticity `-theta`.

Sector `j` produces gross output according to equation (8):

```text
y_jt = k_jt^(alpha_j) (z_t n_jt)^(nu_j) H_jt^(gamma_j),
alpha_j + nu_j + gamma_j = 1.
```

The material bundle and its price index are equations (9)-(10), with
supplier-by-user weights `zeta_ij` taken from a BEA Use Table. Capital evolves
through (11), while equations (12)-(13) define a sector-specific CES investment
bundle with Capital Flow Table weights `kappa_ij`. Equation (14) imposes a
quadratic capital-adjustment cost centered on sectoral depreciation.

Equation (15) is a sector-specific Rotemberg price-adjustment cost. The cost is
per unit of all sales, so it applies to final, investment, and material-input
transactions. The firm profit and valuation problems are equations (16)-(17).
One common substitution elasticity `theta` governs household consumption,
material inputs, and investment inputs. This forces the same producer price and
price elasticity across uses of a good.

Fiscal transfers equal seigniorage in equation (18). Money supply follows
`M_t = mu_t M_(t-1)`. Preference/money-demand `eta_t`, aggregate
labor-augmenting productivity `z_t`, and money growth `mu_t` each follow
independent Gaussian AR(1) processes. There are no sector-specific productivity
shocks in this version; the authors report that an earlier version could not
identify their process parameters without arbitrary restrictions.

Equations (19)-(23) close household, firm, and government accounts. Sectoral
value added is gross output less material-input expenditure in (22), while
aggregate output equals consumption, sectoral investment, and adjustment costs
in (23). This gross-output/value-added distinction later matters for both model
comparison and empirical measurement.

The model is log-linearized around a deterministic steady state and solved as a
linear rational-expectations system using Blanchard-Kahn. This establishes the
method class, not local determinacy or numerical correctness: neither code nor a
model file is available in the current corpus.

## Heterogeneity And Propagation Mechanisms

Sectors differ in five dimensions:

- capital, labor, and material input shares;
- depreciation;
- capital-adjustment costs in the general model, although estimation later
  restricts them to a common value;
- Rotemberg price-adjustment costs; and
- supplier composition of material and investment bundles.

The monetary mechanism is demand-led. A positive money-growth innovation raises
aggregate demand. Sticky-price sectors accommodate more through quantities.
Flexible-price sectors can still expand because they sell material or
investment inputs to expanding sectors. Construction responds especially
through investment demand; durable manufacturing combines relative stickiness
and capital-goods demand; services respond through high estimated stickiness;
agriculture, mining, and nondurables respond through intermediate demand.

Capital is only sector-specific in composition. Its input bundle can be
unbundled and sold across sectors subject to adjustment costs. Labor is also
reallocatable because the household supplies differentiated labor to every
sector. These mobility margins are the paper's explanation for why large
sectoral differences do not create large aggregate differences.

## Data And Observable Contract

The quarterly sample is 1959:1-2002:4. The six SIC divisions are agriculture,
mining, construction, durable manufacturing, nondurable manufacturing, and
services. They aggregate to privately produced U.S. GDP, but they are very
broad and uneven. Services includes trade, transportation, communications,
finance, health, and rental housing.

Six sectors are partly a computational choice: the steady-state system has 78
equations at this level versus 1,830 at about 30 two-digit SIC sectors. The
paper also notes that treating each broad sector as atomistic is strained when
services has a large aggregate weight.

Sectoral inputs and observables come from several non-identical systems:

- annual Jorgenson labor, capital, and material expenditures for 1958-1996;
- commodity PPIs for agriculture, durable manufacturing, and nondurable
  manufacturing, seasonally adjusted by the authors;
- the 1992 BEA benchmark Use Table for material weights;
- the 1992 Capital Flow Table for investment weights; and
- aggregate CPI, M2, Treasury-bill, NIPA consumption/investment, and population
  series.

The paper equates commodities and industries and treats the Make Table as
diagonal. It reports diagonal production shares from 0.988 to 1 at this broad
aggregation, supporting that approximation for its object but not for a later,
more disaggregated NAICS model. Sectoral output is gross output; aggregate
output is value added. Empirical hours and wages are average weekly hours and
earnings of production workers, whereas the model uses a labor index and a
model wage. Some sectoral PPI series are unavailable for the full sample.

All non-rate series are logged and quadratically detrended. Inflation, money
growth, and nominal interest are logged and demeaned. The SIC-to-NAICS break
after 2003 is explicitly cited as a comparability problem. These choices make
the reported moments historical objects, not plug-in targets for current BEA or
BLS data.

## Estimation, Moments, And Inherited Defaults

Equations (24)-(26) define SMM. The loss matches empirical and simulated
unconditional moments with a Newey-West optimal weighting matrix. Numerical
derivatives use a simulation of length `lambda T`, with `lambda = 5`, a
100-observation burn-in, and fixed common random draws. Fixed draws make the
numerical objective differentiable enough for optimization; they do not remove
finite-simulation uncertainty.

The SMM moments are variances, autocovariances, and covariances between the
nominal interest rate and other variables one quarter ahead. The last group is
intended to bring monetary-real interactions into the loss. The paper reports
sensitivity to other moments but the current corpus contains no result surface
for that claim.

Many parameters are fixed or pre-estimated before SMM because recomputing the
nonlinear steady state at every iteration is costly:

- consumption weights, depreciation, and labor substitution `varsigma = 1`
  come from Horvath (2000);
- `beta = 0.997` comes from the average inverse ex-post gross real rate;
- the common CES elasticity is set to `theta = 2` from the range used in prior
  multisector work and an LM check;
- production shares are inferred from annual expenditure ratios using
  equations (27)-(29);
- the mean technology level is a scale calibration; and
- the estimated model restricts agriculture, mining, and construction to one
  price-cost parameter and all sectors to one capital-adjustment parameter.

The last two cross-sector restrictions have reported LM p-values of 0.096 and
0.106. The first is marginally rejected at 10 percent. Failure to reject at 5
percent is not evidence that sectors are truly equal.

## Results And Veto Diagnostics

Table 2 reports a Wald rejection of common price rigidity (`p < 0.01`). Price
flexibility is rejected for services and durable manufacturing but not for the
other sectors. The estimated Rotemberg coefficients are 98.55 for services,
13.51 for durables, 2.47 for nondurables, and 0.65 for agriculture, mining, and
construction jointly. These are structural estimates conditional on the entire
model and moment set, not direct price-duration measurements.

Following a one-percent unexpected increase in money growth, initial output
rises about 4 percent in construction, 3 percent in durables, 2.1 percent in
services, and about 1 percent elsewhere. Services inflation moves least but is
most persistent. The nominal interest rate rises slightly rather than falling:
the model fails to produce a liquidity effect because persistent money growth
raises expected inflation by slightly more than the real rate falls.

Table 3 assigns sizable long-run variance shares to monetary shocks for some
objects, including 36 percent of aggregate output, 40 percent of aggregate
consumption, 44 percent of service output, and 41 percent of durable-sector
wages. These are model-based decompositions conditional on independent shocks,
the money-growth rule, estimated parameters, and the linear solution. They are
not external-instrument causal estimates.

The multisector and symmetric comparators have similar aggregate volatility,
persistence, and monetary IRFs, but only the multisector model generates
heterogeneous sectoral dynamics. Important failures remain:

- the model predicts nondurable consumption to be more volatile than durable
  consumption because consumption durability is absent;
- hours, especially services hours, are much too volatile and aggregate hours
  and wages have poor volatility/persistence fit;
- model and data definitions of hours and wages differ;
- the model fails to produce a liquidity effect; and
- the SMM overidentifying restrictions are rejected with `p < 0.001`.

The authors warn that the J-test overrejects in small samples. That warning
weakens a categorical rejection but does not turn the failed specification test
into acceptance. Under this lane's veto-first discipline, BCRM is useful
mechanism evidence but not an empirically accepted benchmark.

## What Is Claimed, Derived, And Unchecked

Source-supported claims are the model structure above, the reported SMM
estimates, the model-generated impulse responses and decompositions, the
similarity of aggregate predictions, and the listed empirical misfits.

The following inference follows from comparing the source's own blocks: BCRM
identifies industry propagation jointly through a fully specified model and a
selected moment set; it does not separately identify a causal contribution of
price rigidity, IO position, investment demand, and factor mobility from an
external monetary shock. The conclusion is therefore model-conditional even
when individual mechanisms are economically interpretable.

Unchecked questions include final-article changes, derivation details omitted
from the working-paper body, determinacy, optimizer behavior, local or global
parameter identification, reproducibility of the SMM estimates, current-vintage
data concordance, and whether a modern identified interest-rate shock preserves
the sectoral rankings.

## Default And Assumption Audit

| Choice | Provenance | Why reasonable for BCRM | Failure mode for this lane | Earliest later diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| six SIC sectors | data and 2005 compute limits | exhaustive privately produced GDP and estimable system | broad aggregation hides within-sector heterogeneity and predates NAICS | repeat measurement map at several aggregation levels before model choice | source convenience, not inherited default |
| money-growth policy shock | source Sections 2.3-2.4 | stable parsimonious policy process for the historical estimation | differs from modern identified rate shocks and fails liquidity-effect sign | compare with identification papers and a rate-rule model family in L2/L3 | source baseline only |
| common `theta = 2` across three uses | prior multisector range and LM check | reduces dimension and maintains one price per good | conflates final, material, and capital substitution | compare source families with nested CES or use-specific elasticities | source restriction |
| diagonal Make Table | 1992 broad-sector shares | reported diagonal shares are 0.988-1 | may fail at finer industry resolution or current classifications | official BEA make/use mapping at candidate unit | aggregation-specific approximation |
| common capital adjustment cost | LM restriction | econometric dimension reduction | suppresses a candidate source of industry response | compare unrestricted or externally measured adjustment evidence | weakly reviewed source restriction |
| selected SMM moments | source estimation design | uses volatility, persistence, and monetary covariation | different parameters can match moments for different mechanisms | identification/sensitivity audit if BCRM becomes serious candidate | estimation hypothesis |
| fixed common simulation draws | numerical SMM practice | stabilizes numerical derivatives | one draw can influence finite-simulation objective | multi-draw replication and optimizer diagnostics | implementation choice |
| quadratic detrending | source data treatment | maps data to stationary deviations | removes low-frequency sectoral change and can alter persistence | filter/detrending sensitivity in empirical-design stage | source transformation |

## Three Evidence Ledgers

- Engineering correctness: the PDF and text extract are durable and hash-bound;
  equations and tables are readable. No code, data package, or executable model
  has been located, so implementation correctness is unassessed.
- Numerical validity: not established. No local steady state, Blanchard-Kahn,
  SMM, optimizer, rank, or simulation diagnostic was run.
- Scientific interpretation: the joint price-rigidity, IO, investment-demand,
  and mobility mechanism is source-supported. Quantitative attribution remains
  conditional on the historical model, shock process, moments, and measurement.

## Strongest Alternative Explanation And Falsifier

The strongest alternative explanation is that the apparent industry pattern is
driven less by structural price rigidity and IO propagation than by durability,
financial exposure, omitted labor frictions, sector-specific shocks, or the
chosen money-growth identification and detrending. The model's durable
consumption and labor failures make this alternative substantive.

A modern external-instrument industry IRF design showing that BCRM's predicted
sector rankings or signs disappear after controlling for durability, finance,
and final-demand exposure would overturn the broad empirical interpretation.
Within the model family, a source-faithful implementation that cannot reproduce
the reported moments and IRFs, or that reveals weak/non-identification of the
heterogeneity parameters, would overturn the quantitative result.

## L2 Contribution And Nonclaims

BCRM establishes a serious candidate architecture for connecting nominal
heterogeneity, material and capital networks, sectoral factor intensities, and
industry responses in one DSGE system. It also supplies three design warnings:
industry observables need an explicit gross-output/value-added contract;
monetary-shock identification cannot be inherited from money growth; and
mechanism-rich sectoral results can coexist with aggregate equivalence and
formal model rejection.

This note does not establish final-publication identity, exact replication,
empirical acceptance, causal monetary identification, current-data relevance,
benchmark superiority, a selected research question, L2 completion, or
authorization to derive or build a model.
