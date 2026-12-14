# Rubbo (2023) PI Technical Reading

Date: 2026-07-15

Status: `L2_SOURCE_NOTE_COMPLETE_MAIN_AND_OFFICIAL_SUPPLEMENT_CODE_UNCAPTURED`

## Source And Reading Boundary

This note reads Elisa Rubbo's published Econometrica article *Networks, Phillips
Curves, and Monetary Policy* and its official supplementary material. The local
hashes are:

- main article: `fbd797365fc92a1d1dd5ec4d7d38155b204e479bc79503f270d74583e11cc835`;
- supplement: `ceb722fd58381dbed36cc320aebbcbd7f0d127135a19ee53348003fbc63a62ce`.

The reading covers the environment, log-linear system, Propositions 1-4,
Lemmas 1-4, simple networks, welfare and policy, quantitative calibration,
Phillips-curve regressions, and the supplement's proofs and alternative
regressions. The approximately 291 MB official data/program bundle identified in
the corpus was not downloaded or executed. This note completes the inseparable
RUBBO2023 plus RUBBO2023-APP L2 unit; it does not reproduce the calculations,
pass L2, or select Rubbo as a benchmark.

## Scientific Question And Answer

The paper asks how a realistic production network changes three pillars of the
New Keynesian model: the IS curve, Phillips curve, and welfare criterion. Its
answer is sharply asymmetric:

- the aggregate IS curve retains the textbook form;
- sectoral and aggregate Phillips curves depend on the input-output network,
  sectoral price flexibility, labor exposure, and the chosen inflation index;
- asymmetric productivity shocks enter most Phillips curves as cost-push
  residuals, even without markup shocks;
- one unique sales-and-rigidity-weighted “divine coincidence” inflation index
  removes that productivity residual under the model's assumptions; and
- welfare includes relative-price misallocation within and across sectors, which
  a single monetary instrument can only weakly correct. Closing the aggregate
  output gap is consequently close to constrained optimal in the calibration.

This is mainly an analytical and calibrated policy framework. It is not an
estimated model of industry quantity IRFs after an identified monetary shock.

## Environment, Agents, And Frictions

An infinitely lived representative household has CRRA consumption utility and
convex labor disutility. It consumes a homothetic aggregate of `N` industry
goods, supplies undifferentiated labor, trades a risk-free bond, owns firms, and
pays lump-sum taxes. Equations (1)-(4) give utility, the budget constraint,
consumption-labor choice, and Euler equation.

Labor is fully mobile across production industries. Wage rigidity is represented
by a separate labor-union sector: workers receive one flexible wage from unions,
while differentiated unions charge sticky labor-service prices to producers.
This device makes wage inflation one sectoral price in the network.

Each production industry contains a unit mass of differentiated firms. An
industry aggregates varieties with CES demand, but its firm technology may be
any constant-returns-to-scale function of labor and intermediate inputs from all
industries. Industry productivity is Hicks neutral. Cost minimization defines
the unit marginal-cost function in equation (5).

Prices follow Calvo timing. A fraction `delta_i` of firms in industry `i` may
reset each period and the remainder keep their nominal price unchanged.
Equations (6)-(7) define the optimal reset price. This is time-dependent pricing:
unlike Nakamura-Steinsson, firms are randomly selected rather than adjusting
when their individual price gap crosses an endogenous threshold.

Industry-specific input subsidies offset monopolistic markups at the efficient
steady state and are financed lump-sum. This normalization removes steady-state
markup correction from monetary policy and is essential to the paper's welfare
benchmark. The central bank sets one nominal interest rate.

## Network Objects And Orientation

The input-output matrix `Omega` has element `omega_ij` equal to the elasticity of
industry `i`'s cost to supplier `j`'s price. Rows are users and columns are
suppliers, opposite to the supplier-by-user storage convention in BCRM's
`zeta_ij`. The Leontief inverse `(I - Omega)^(-1)` sums direct and indirect input
cost exposure.

Final consumption shares are `beta`, direct labor shares are `alpha`, and Domar
sales weights are

```text
lambda' = beta' (I - Omega)^(-1).
```

The paper also defines a rigidity transformation `delta_hat_i(delta_i, rho)` and
uses `Theta = diag(delta_hat_i)`. The rigidity-adjusted inverse
`(I - Omega Theta)^(-1)` discounts propagation through sticky-price suppliers.
Network exposure is therefore not just a Leontief centrality: it is jointly
determined by input shares and price adjustment.

## Natural Allocation And Aggregate Gap

Lemmas 1-3 establish three first-order results, with proofs in the supplement.
Natural output and employment depend on the Domar-sales-weighted sum of sectoral
productivity. The aggregate output and employment gaps coincide. The output gap
is proportional to the negative sales-weighted average markup:

```text
(gamma + phi) y_gap_t = -lambda' mu_t.
```

These results use the efficient flex-price benchmark, constant returns, and
fully mobile labor. They allow the log-linear model to be written in terms of
one aggregate output gap rather than `N` sectoral output gaps. Relative
allocations still matter for welfare through price wedges.

The IS curve in equation (11) is textbook-like: expected future gap minus the
real interest-rate gap. The natural rate depends on sales-weighted aggregate
productivity growth. The central bank's illustrative rule in equation (12)
targets an aggregate inflation index.

## Sectoral And Aggregate Phillips Curves

Equations (13)-(18) link sectoral prices, Calvo inflation, marginal costs, the
production network, and the real wage. Marginal cost is

```text
mc_t = alpha w_t + Omega p_t - log A_t.
```

Proposition 2 combines these conditions into the vector sectoral Phillips curve
in equation (22):

```text
pi_t = rho (I - V) E pi_(t+1)
       + B (gamma + phi) y_gap_t
       - V chi_t,
```

where `B` is the vector of sector slopes, `V` maps cross-sector expectations and
productivity wedges, and `chi_t` is inherited price distortion relative to
network-adjusted productivity. Both `B` and `V` contain the rigidity-adjusted
Leontief inverse. A sector's current inflation can consequently depend on
expected inflation in every sector.

An arbitrary weighted inflation index inherits a weighted slope and generally a
productivity-driven residual. Consumer-price inflation is a special case, but
consumption weights need not align with total sales, input exposure, labor
content, or rigidity. The same productivity shock can therefore generate
different residuals in CPI, PPI, wage, and other aggregate Phillips curves.

## Divine Coincidence Index

Definition 2 weights sectoral inflation by normalized

```text
lambda_i (1 - delta_hat_i) / delta_hat_i.
```

Thus large-sales, sticky sectors receive high weight; flexible sectors are
discounted. Wage inflation is included through the union sector. Proposition 1
shows that the resulting index satisfies equation (20):

```text
pi_DC,t = rho E pi_DC,t+1 + kappa_DC y_gap_t,
```

with no sectoral-productivity residual. If at least one price is sticky and no
sector is fully rigid, the paper proves uniqueness within the class of linear
inflation indexes. This is a theorem inside the stated Calvo, efficient-steady-
state, constant-returns, mobile-labor model. It does not prove that a constructed
empirical DC series exactly measures the true output gap in an economy with
capital, changing markups, state-dependent prices, or labor immobility.

Intermediate inputs flatten every sectoral and aggregate Phillips curve in this
framework by reducing wage pass-through through direct and indirect supplier
prices. For the DC curve, higher sales-to-GDP ratios enlarge its slope
denominator. The detailed network affects other indexes through more than sales
shares because their weights and residuals depend on the full input structure.

## Welfare And Policy

Proposition 3 derives a second-order welfare loss around the efficient steady
state. Equation (27) has three components:

1. the squared aggregate output gap;
2. within-industry price dispersion, weighted by Domar sales and variety
   substitution; and
3. relative-price wedges across industries, evaluated through production and
   consumption substitution operators.

The third term is absent in a one-sector model. It makes input and consumption
elasticities central for welfare, not only input shares. The paper explicitly
warns that a Cobb-Douglas roundabout approximation can overstate welfare losses
when important inputs are complementary, especially if high-sales inputs such
as energy are unusually essential.

Proposition 4 solves the commitment problem. The central bank trades off the
output gap against price misallocation, but it has only one instrument and can
move the vector of sectoral prices only along the sectoral-slope vector `B`.
Because calibrated slopes are small and need not align with efficient relative-
price changes, changing the output gap has little power to repair misallocation.
The constrained optimum is therefore close to zero output gap, despite large
remaining welfare losses.

Lemma 4 shows that with AR(1) sectoral productivity, the zero-gap path can be
implemented by a Taylor rule targeting the DC index. This is implementation of
the model's zero-gap allocation, not a generic proof that observed DC inflation
is the correct real-time policy target.

## Data And Calibration

The baseline calibration uses 2012 BEA input-output accounts at 405-sector
resolution. Non-labor value added is removed from total costs when constructing
labor and input shares. Historical Phillips-curve slopes use 1947-2017 accounts
at 46-71 industries. Price-adjustment probabilities come from Pasten, Schoenle,
and Weber's firm-level BLS PPI estimates; missing probabilities for personal
services, repair/maintenance, and government are set to the mean. Those missing
sectors account for about 10 percent of sales. Quarterly wage adjustment is set
to 0.25.

The preference parameters are `gamma = 1`, inverse Frisch elasticity `phi = 2`,
and quarterly discount factor `rho = 0.9975`. Substitution elasticities are
calibrated to `0.9` across consumption goods, `0.5` between labor and
intermediates, `0.1` across intermediate inputs, and `8` across varieties within
an industry. Sectoral productivity growth and covariance use BEA integrated
industry MFP for 1988-2016. These values are literature-based calibrations, not
estimated jointly from the paper's Phillips regressions.

The constructed empirical DC index aggregates sectoral PPI and wage inflation
using Domar weights and price-adjustment probabilities. CPI/PCE and gap series
come from public macro data. The regression sample is 1984-2018.

## Quantitative Results And Vetoes

Table III reports a consumer-price Phillips slope of 1.16 in the textbook model,
0.09 in the full network model, 0.32 with flexible wages, 0.22 without IO links,
and 0.08 with common adjustment frequency. The one-order-of-magnitude reduction
is jointly produced by inputs and sticky wages. It is sensitive to how nonlinear
adjustment probabilities are averaged: applying the transformation after rather
than before averaging would give 0.03. This is a strong aggregation warning.

Historical IO change lowers the model-implied CPI and DC slopes by about 30
percent from 1947 to 2017, but both were already flat in 1947. The network change
therefore cannot by itself explain a discrete historical regime change from a
steep to flat Phillips curve. The exercise assumes sectoral price adjustment
probabilities were constant because earlier data are absent. Treating non-labor
value added as fixed-factor payments also makes the baseline an upper bound on
flattening.

For a negative 10 percent oil productivity shock, the full calibration produces
0.25 percent consumer inflation. Sticky wages, flexible oil prices, and the
correlation between price flexibility and oil shares are all important. Optimal
policy raises the output gap only 0.08 percent against a 0.69 percent fall in
natural output: partial accommodation is small relative to the supply loss.
Kilian and Lee-Ni remain blocked in the corpus, so this calibrated oil example
cannot complete the lane's empirical energy identification branch.

The calibrated expected welfare loss under optimal policy is reported as 2.9
percent of per-period GDP, versus 3.7 percent under CPI targeting; zero-gap
targeting adds negligible loss over the optimum. These are second-order,
calibrated model welfare numbers and were not locally reproduced. Their scale is
sensitive to productivity covariance, substitution elasticities, price
rigidities, and the efficient-steady-state normalization.

Full-sample and 20-year rolling regressions give the constructed DC index higher
`R^2`, more stable slopes, and more frequent significance than CPI/PCE indexes.
Alternative gap and expectation controls in the supplement preserve much of
this pattern. This is supportive specification evidence, not causal validation:
the index weights are model-derived, gap measurement is uncertain, the sample
is short, and better in-sample fit cannot certify welfare optimality or the
policy rule.

## Comparison With BCRM2009 And NS2010

| Dimension | BCRM2009 | NS2010 | Rubbo2023 |
| --- | --- | --- | --- |
| sector | six SIC production divisions | CPI price-frequency groups | 405 BEA production industries plus wage sector |
| price setting | Rotemberg | menu cost / CalvoPlus | Calvo |
| network | detailed material and capital weights | symmetric roundabout input bundle | detailed BEA material network |
| factors | mobile differentiated labor, dynamic capital | aggregate labor, no dynamic capital | fully mobile labor, sticky union prices, no capital state |
| shocks | money growth, aggregate productivity, money demand | nominal demand and idiosyncratic desired-price shocks | monetary rate and sector productivity shocks |
| outcome | sectoral quantity/price IRFs and SMM moments | value-added variance and sector comovement | Phillips slopes/residuals, welfare, policy index |
| discipline | SMM sector/aggregate macro moments | CPI price frequency and size | BEA/PPI calibration plus index regressions |

All three sources support intermediate inputs as an important nominal
propagation mechanism. They disagree, or answer different questions, about the
adjustment margin, sector unit, relevant output, strength of heterogeneity, and
empirical target. Rubbo cannot replace BCRM for industry quantity responses or
NS for state-dependent selection; BCRM and NS cannot supply Rubbo's welfare and
index derivations.

## Default And Assumption Audit

| Choice | Provenance | Why reasonable for Rubbo | Failure mode for this lane | Earliest later diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Calvo price setting | New Keynesian analytical benchmark | tractable sectoral Phillips curves and welfare | omits state-dependent selection shown material by NS | keep pricing regime as a research-question dimension through L4 | source baseline |
| fully mobile labor | model assumption | collapses sector gaps to one aggregate gap | suppresses employment/wage heterogeneity | compare Cantelmo-Melina before labor/policy question | source restriction |
| input subsidies | efficient steady-state convention | isolates dynamic price distortions | removes markup and fiscal distortions relevant in data | compare BF/BFS and non-efficient steady states if policy survives | normative normalization |
| no capital state | scope | isolates production prices and network | cannot explain investment or durability | compare BHK, OW, and BCRM | scope restriction |
| 405-sector 2012 IO table | current quantitative cross-section | detailed network exposure | single vintage and concordance choices may drive weights | read BEA methods and inspect vintage sensitivity before model use | source calibration |
| missing rigidity set to mean | paper's data completion | retains full IO coverage | 10 percent of sales receive an imputed key parameter | exclude/impute sensitivity, reported as qualitatively stable | convenience imputation |
| literature elasticities | cited empirical literature | permits welfare calculation | welfare scale highly sensitive to substitution, especially `theta = 0.1` | source-by-source elasticity and welfare sensitivity audit | calibration hypotheses |
| DC regression fit | Section 7 | tests model-implied measurement against standard indexes | generated weights and short sample overstate validation | out-of-sample/stability and alternative weight tests if empirical index becomes central | explanatory evidence only |

## Three Evidence Ledgers

- Engineering correctness: published article and official supplement are
  durable and hash-bound. The official code/data bundle is identified but not
  captured, so equation-to-code alignment is unavailable.
- Numerical validity: analytical proofs were inspected, but calibrations,
  welfare calculations, index construction, and regressions were not locally
  reproduced. Numerical validity remains source-reported.
- Scientific interpretation: the network Phillips-curve and welfare mechanisms
  follow under explicit assumptions. Quantitative policy and empirical-index
  conclusions remain conditional on calibration, measurement, and model class.

## Strongest Alternative Explanation And Falsifier

The strongest alternative explanation is that the DC index's empirical advantage
comes from model-chosen PPI, wage, Domar, and rigidity weights that happen to fit
the 1984-2018 gap proxy, while omitted capital, labor immobility, markups,
state-dependent pricing, and measurement error change the true welfare-relevant
index. The 2.9 percent welfare loss may likewise be driven by low substitution
elasticities and the calibrated sectoral productivity covariance rather than a
general network fact.

The broad empirical interpretation would be weakened if the official code could
not reproduce the reported slopes/welfare/index regressions, if the DC advantage
failed out of sample or under plausible weight uncertainty, or if a model with
state-dependent pricing and less mobile factors produced materially different
policy weights. The analytical propositions would remain valid within their
stated assumptions unless a derivation error were found.

## L2 Contribution And Nonclaims

Rubbo establishes that a detailed production network changes which inflation
measure corresponds to the aggregate gap, flattens Phillips curves through wage
pass-through, and creates welfare losses from relative-price misallocation that
one monetary instrument cannot remove. It also shows that IO accounting,
rigidity transformation, and inflation-index choice are structural parts of the
question, not calibration details to choose after building.

This note does not establish code fidelity, numerical replication, causal
industry responses, energy-shock identification, robustness outside the Calvo
efficient-steady-state model, optimality of an operational DC target,
benchmark superiority, a selected research question, L2 completion, or
authorization to build a model.
