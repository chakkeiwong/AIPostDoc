# Nakamura-Steinsson (2010) PI Technical Reading

Date: 2026-07-15

Status: `L2_SOURCE_NOTE_COMPLETE_WITH_VERSION_CODE_AND_NUMERICAL_LIMITS`

## Source And Reading Boundary

This note reads the 60-page NBER Working Paper 14001, dated May 2008 and revised
August 2009, for *Monetary Non-Neutrality in a Multi-Sector Menu Cost Model* by
Emi Nakamura and Jon Steinsson, published in 2010. The durable PDF has SHA-256
`2eeb6598d48966817f5182d0556c15c1887dbd8601d176e4c893a79c9522c3fa`.

The reading covers Sections 2-8, equations (1)-(24), Tables 1-10, figure
descriptions, and Appendices A-C on profits, the stationary distribution, and
capital. The final journal version, underlying CPI/PPI microdata, numerical
code, and any replication package have not been inspected. References below
therefore identify the working-paper version. This note completes one active
source only; it does not pass L2 or select a pricing model.

## Scientific Question And Evidence Class

The paper asks why a micro-calibrated state-dependent pricing model can produce
more monetary non-neutrality than the small, transient response in a
single-sector Golosov-Lucas menu-cost model. It adds two empirically motivated
features:

1. cross-sector heterogeneity in the frequency and size of consumer price
   changes; and
2. intermediate inputs that make firms' desired prices depend on other firms'
   prices.

The paper reports that sectoral price-change heterogeneity roughly triples the
variance of real value-added output relative to a single-sector model calibrated
to the *mean* frequency of price change, and an intermediate-input share of 0.7
roughly triples it again. The resulting model generates nominal-shock-driven
output variance equal to about 23 percent of HP-filtered U.S. GDP variance.

This is a calibrated mechanism and magnitude exercise. It is not an estimated
industry-IRF model and it does not identify a monetary-policy shock from data.
Its “sectors” are price-setting groups constructed from CPI micro statistics,
not the six SIC production industries in BCRM2009.

## Agents, Markets, And Timing

A representative household has CRRA utility over a Dixit-Stiglitz composite of
a continuum of products and disutility from aggregate labor. It trades complete
Arrow-Debreu claims and owns firms. Equations (1)-(7) define preferences,
product demand, the price index, the stochastic discount factor, and labor
supply. There is one aggregate wage and labor market in the benchmark.

A continuum of monopolistically competitive firms belongs to `J` price-setting
sectors. Firm `z` produces with labor and a roundabout bundle of all products:

```text
y_t(z) = A_t(z) L_t(z)^(1-sm) M_t(z)^sm.
```

The same differentiated products are final consumption goods and intermediate
inputs. All firms use the same product mix and the same intermediate cost share
`sm` in the baseline. This is an aggregate roundabout-production mechanism, not
a detailed input-output network.

Firm productivity follows a sector-specific-variance AR(1). A firm pays a fixed
labor menu cost `chi_j` when it changes its nominal price. At each monthly date,
it observes current idiosyncratic productivity and aggregate conditions and
chooses whether and where to reset its price. Price adjustment is therefore
state dependent at both the extensive and intensive margins.

Nominal value-added output `S_t = P_t C_t` follows a log random walk with drift
and an innovation. The paper calls this nominal aggregate demand and motivates
it either through money growth or an interest-rate policy that attains the
target. A permanent one-percent increase in `S_t` is the impulse experiment.
This object is broader than a separately identified monetary-policy innovation.

## Output, Prices, And Accounting

Equations (8)-(12) define production, profits, intermediate demand, and total
product demand. Gross output is

```text
Y_t = C_t + integral M_t(z) dz,
```

while `C_t` is real value added and the paper's GDP counterpart. The monetary
non-neutrality metric in Table 6 is `Var(C_t)` under purely nominal aggregate
shocks. This distinction prevents the response of double-counted gross
production from being compared directly with value-added GDP.

Intermediate inputs generate strategic complementarity because a firm's
marginal cost depends partly on the aggregate price of inputs. With the paper's
preferences,

```text
MC_t(z) = omega S_t^(1-sm) P_t^sm / A_t(z).
```

When other prices respond slowly, marginal cost and the desired reset price
respond by less than nominal demand. This is the paper's main propagation
channel.

## State-Dependent, Time-Dependent, And CalvoPlus Pricing

The benchmark has a constant sector-specific menu cost. The model's selection
effect means firms furthest from their desired prices are most likely to adjust,
so a price-change frequency alone does not determine non-neutrality. The same
frequency can result from a large menu cost or small idiosyncratic shocks, with
different output implications. Matching both frequency and absolute size is
therefore essential to the calibration.

Section 2.3 defines CalvoPlus: the menu cost is low with probability `1-alpha`
and high otherwise. It nests constant menu costs and approximates Calvo timing
without making adjustment literally free or impossible. The paper finds that a
small state-dependent component sharply reduces the high non-neutrality of a
pure time-dependent model, while heterogeneity still provides similar relative
amplification.

Product substitution is treated separately. Some product changes occur because
of seasons or model cycles rather than a desire to correct a mispriced existing
item. The CalvoPlus product-turnover experiment makes those arrivals exogenous.
It changes the level of flexibility less than treating every substitution as an
optimally timed regular price change and has little effect on the heterogeneity
amplification factor.

## Solution Method And Numerical Diagnostics

The aggregate state is the distribution of firm productivity and relative
prices. The paper uses a Krusell-Smith approximation in which firms forecast
inflation from real aggregate demand `S_t/P_t`. Equations (13)-(16) define the
idiosyncratic process, nominal-demand process, perceived inflation law, and
Bellman problem. Firm policy is solved by value-function iteration on finite
grids; Tauchen chains approximate the exogenous processes. The perceived law
and policy are iterated to consistency with the stationary distribution.

Appendix B gives the distribution-transition algorithm. The paper reports that
the perceived inflation law differs from actual inflation by less than one grid
point in over 99 percent of a 1,000-month simulation, a perceived-versus-actual
inflation regression has `R^2 > 0.99`, and Den Haan-style multi-period RMSEs for
inflation and output are below one grid point. It also reports grid and initial-
belief robustness.

These are relevant numerical diagnostics, but they are reported source claims.
No code is available in the corpus and none was run. The authors explicitly
note that uniqueness is difficult to prove. Large idiosyncratic shocks reduce
the suspected multiplicity, and alternative initial beliefs reportedly lead to
the same approximate fixed point, but this is not a uniqueness theorem.

## Calibration And Data Mapping

The model is monthly. Table 1 fixes `beta = 0.96^(1/12)`, log consumption utility
(`gamma = 1`), linear labor disutility (`psi = 0`), steady labor of one third,
elasticity of demand `theta = 4`, idiosyncratic persistence `rho = 0.7`, mean
nominal-demand growth `mu = 0.0028`, shock standard deviation `0.0065`, and
baseline intermediate cost share `sm = 0.7`.

The 6-, 9-, and 14-sector groupings are constructed from 1998-2005 U.S. CPI
microdata excluding sales. Products are grouped by their price-change
characteristics; service categories are subdivided by frequency. Each sector's
menu cost and idiosyncratic shock variance match its weighted mean frequency and
mean absolute size of price changes. The frequency distribution is strongly
right skewed: the paper reports a weighted mean of 21.1 percent per month and a
median of 8.7 percent.

Calibrated idiosyncratic innovations have standard deviations of roughly 3-11
percent, much larger than aggregate nominal innovations and larger than direct
plant-productivity evidence. The paper therefore interprets them as stand-ins
for broader idiosyncratic desired-price disturbances, not literal productivity
shocks.

The baseline `sm = 0.7` is not the observed revenue share. The paper combines an
approximately 52 percent CPI-weighted intermediate revenue share from the 2002
BEA Use Table with the markup implied by `theta = 4`. Gross-output weighting
would imply 0.63; `theta = 7` would imply 0.60. Tables report sensitivity from
0.5 through 0.9. The baseline assumes the same `sm` and same input mix across
sectors. An extension allows heterogeneous shares, but different bilateral
input mixes are declared computationally difficult because every sectoral
inflation rate would enter the state.

The benchmark omits capital. Appendix C studies a fixed aggregate capital stock
and derives an upper-bound marginal-cost elasticity. With capital share one
third and `sm = 0.7`, capital raises that elasticity from 0.30 to 0.38; replacing
the model's unit wage elasticity with an empirical 0.6 lowers it to 0.28. The
paper argues that these two changes approximately offset. This is a derivation-
based robustness argument, not a simulated capital model with industry
investment responses.

## Quantitative Findings And Their Conditions

Table 6 reports real value-added variance multiplied by `10^4`. For menu costs
with `sm = 0.7`, the mean-frequency single-sector model produces 0.182 and the
14-sector model 0.627. A single-sector model calibrated to the median frequency
produces 0.658, close to the multisector result. The famous “factor of three” is
therefore relative to a mean-frequency representative sector; the median is a
stronger one-sector comparator for this skewed distribution.

The amplification from heterogeneity is not universal. It is large under the
U.S. calibration because average inflation is low, price changes are large with
weak size-frequency correlation, and average adjustment frequency is low. A
counterfactual with 12 percent inflation and much smaller idiosyncratic shocks
makes the response-frequency relationship almost linear and leaves little
heterogeneity amplification.

Table 8 shows that raising `sm` from zero to 0.7 increases non-neutrality by
about a factor of three. In the menu-cost model the heterogeneity and
intermediate-input amplification channels are approximately independent; in
the time-dependent model they interact more strongly because low-frequency
sectors are exogenous non-responders.

Figures 8-9 provide the central sectoral result. Without intermediate inputs,
sticky-price sectors expand strongly after an aggregate demand shock while
flexible-price sectors can contract as relative expenditure shifts. With
intermediate inputs, desired prices become mutually dependent, relative-price
movements shrink, and all plotted sectors expand with much closer responses.
Thus intermediate inputs alter sectoral signs and comovement, not merely the
aggregate variance.

Table 10 compares the model's 0.63 `x 10^-4` value-added variance with 2.72
`x 10^-4` for HP-filtered U.S. real GDP in 1947-2005 and labels the ratio 23
percent. The model has no aggregate real shocks and is not fitted to real-output
dynamics. The paper itself states that a richer model with joint real and
nominal shocks would provide a preferable attribution exercise. The 23 percent
is therefore a scale comparison, not a causal business-cycle decomposition.

## Comparison With BCRM2009

| Dimension | BCRM2009 | Nakamura-Steinsson |
| --- | --- | --- |
| sector object | six SIC production divisions | 6/9/14 CPI price-characteristic groups |
| nominal friction | smooth sectoral Rotemberg cost | fixed state-dependent menu cost; CalvoPlus robustness |
| network | observed material and capital supplier weights | symmetric roundabout bundle and common `sm` baseline |
| capital | dynamic sector-specific capital bundles | absent baseline; fixed-capital analytical appendix |
| shock | estimated persistent money growth | calibrated nominal value-added demand process |
| empirical discipline | SMM aggregate/sector moments | micro price frequency and absolute size calibration |
| main output | industry IRFs and model moments | nominal-shock-induced value-added variance and comovement |
| main veto | J-test failure and model/data misfits | no causal shock identification, approximate numerical solution, sector groups are not production industries |

The papers agree that intermediate transactions can transmit nominal rigidity
and improve sectoral comovement. They do not establish that BCRM's estimated
industry rankings follow from Nakamura-Steinsson's price microdata or that the
menu-cost amplification survives a detailed capital-flow network and identified
interest-rate shock.

## Default And Assumption Audit

| Choice | Provenance | Why reasonable for the source | Failure mode for this lane | Earliest later diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| CPI price groups as sectors | Nakamura-Steinsson microdata | targets the distribution relevant to pricing selection | not an industry production or exposure unit | map price products to industries and compare weights before any empirical question | source-specific object |
| random-walk nominal value added | monetary menu-cost literature | simple permanent nominal experiment | conflates policy and broader nominal demand | compare with identified monetary shocks and alternative growth process | mechanism baseline |
| `sm = 0.7` | 2002 BEA revenue share times model markup | plausible marginal-cost share with sensitivity table | markup and weighting choices jointly create high share | preserve 0.5-0.9 sensitivity and inspect BEA definitions | reviewed source calibration, not default |
| common input mix | computational tractability | keeps aggregate price as the input price | removes actual network position | compare detailed-network models before any industry claim | convenience restriction |
| `theta = 4` | IO/trade elasticity range | plausible markup and demand elasticity | jointly changes markup and inferred `sm` | separate demand elasticity from intermediate-share evidence | source calibration |
| idiosyncratic shocks as productivity | match price frequency and size | supplies dispersion needed for observed price changes | shocks are much larger than direct productivity evidence | compare alternative desired-price shocks and micro evidence | acknowledged stand-in |
| no capital benchmark | computational focus | isolates pricing and inputs | cannot answer investment or durable-industry responses | use BHK/OW and dynamic-capital models for those questions | scope restriction |
| `Var(C_t)` as non-neutrality | menu-cost literature | summarizes total real response to nominal shocks | loses sign, horizon, industry, welfare, and causal-identification detail | compare IRFs, cumulative responses, and identified moments | source outcome metric |

## Three Evidence Ledgers

- Engineering correctness: the NBER PDF and extract are durable and hash-bound;
  body and appendices are readable. No source code or data package was located.
- Numerical validity: source-reported grid, forecast-law, and multi-period
  approximation checks are favorable, but no local solution or replication was
  run and uniqueness is not proved.
- Scientific interpretation: heterogeneity and roundabout-input amplification
  are supported within the calibrated menu-cost mechanism. Their quantitative
  magnitude is conditional on price groups, low inflation, frequency/size
  targets, the nominal-demand process, `sm`, and the output metric.

## Strongest Alternative Explanation And Falsifier

The strongest alternative explanation is that the large aggregate variance is
generated by using consumer-price frequency groups and a high common
intermediate cost share, while actual industry responses are governed by
durability, detailed supplier position, capital, labor, finance, and the
identified shock. The fact that a median-frequency one-sector model nearly
matches the multisector variance also weakens any claim that sector count alone
is essential.

The mechanism would be weakened if a source-faithful replication failed the
reported fixed point or variance results, or if a detailed industry network
calibrated to the same price micro moments did not preserve the positive
comovement and amplification. An empirical design showing no relation between
industry responses and price rigidity after accounting for network and demand
exposures would overturn the broad industry interpretation, while leaving the
internal menu-cost result intact.

## L2 Contribution And Nonclaims

Nakamura-Steinsson establishes that price-setting regime, the joint distribution
of price frequency and size, intermediate-input real rigidity, and the choice of
representative-sector statistic can materially change conclusions about nominal
non-neutrality. It also demonstrates why a model without intermediate inputs can
produce the wrong cross-sector comovement sign.

This note does not establish exact final-publication identity, code fidelity,
numerical reproducibility, unique equilibrium or identification, causal
monetary effects, production-industry IRFs, benchmark superiority, a selected
research question, L2 completion, or authorization to build a model.
