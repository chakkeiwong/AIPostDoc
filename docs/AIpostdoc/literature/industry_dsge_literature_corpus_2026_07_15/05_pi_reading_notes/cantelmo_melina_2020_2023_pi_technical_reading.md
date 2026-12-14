# Cantelmo And Melina (2020/2023) PI Technical Reading

Date: 2026-07-16

Status: `L2_SOURCE_NOTE_COMPLETE_ARXIV_V2_TECHNICALLY_READ_FINAL_JOURNAL_METADATA_ONLY`

## Source Identity And Reading Boundary

The technically read source is the 54-page arXiv v2 manuscript dated 3 November
2020, *Sectoral Labor Mobility and Optimal Monetary Policy*, arXiv:2010.14668.
Its SHA-256 is
`d4f026cd9ff403bd3d81bdff15fa28a423a938d0558f701d97f713f5461da88e`.
The complete main text, symmetric-equilibrium appendix, Ramsey Lagrangian and
first-order conditions, steady-state procedure, stylized robustness, data and
measurement equations, Bayesian technology-shock responses, durability
derivation, and fully fledged robustness tables were inspected.

Crossref verifies DOI `10.1017/S1365100520000577`: Cambridge published the
article online on 12 November 2021 and in *Macroeconomic Dynamics* 27(1), 1--26,
in January 2023. The final abstract preserves the manuscript's central result and
the “up to 10%” welfare framing. The Cambridge route reached an abstract page but
the final content endpoint later became DNS-unreachable; OpenAlex reported no
open final PDF. The final 26-page article and any publication-specific supplement
were not technically read. Technical claims here therefore refer to the arXiv v2
unless explicitly labeled as final metadata.

The source states that the Ramsey system is solved to second order with Dynare,
but no model files or replication package were located in the bounded publisher,
index, and exact-title repository checks. The paper reports that impulse responses
for shocks other than the displayed technology shock are available on request.
Nothing was requested, downloaded, or executed. Exact code fidelity, numerical
reproduction, and the final-publication delta remain unresolved.

## Evidence Contract And Answer

The discriminating question is:

> Does limited sectoral labor mobility explain positive industry adjustment, or
> does it instead change wage and relative-price incidence and the optimal
> aggregation of sectoral inflation?

The primary comparator is the paper's otherwise symmetric two-sector New
Keynesian model as the labor substitution elasticity changes from perfect
mobility to limited and quasi-immobile labor. The primary criterion is the sign
and mechanism of the mobility effect on sectoral wage differentials, relative
prices, output gaps, and the optimal inflation weight. Optimized-rule welfare
numbers are secondary and are vetoed as general policy magnitudes if their
denominator, shock process, comparator allocation, policy bounds, or posterior
inputs are omitted.

The answer is more limited than a general positive industry-response theory:

- in a symmetric economy, mobility does not change the optimal 50--50 inflation
  weight; sectoral shocks are exchangeable and cancel on average;
- under asymmetric sector price rigidity, size, or durability, lower mobility
  prevents adjustment through labor reallocation, enlarges sectoral wage
  differentials, and increases relative-price volatility;
- the central bank then puts more weight on inflation in the sector that would
  otherwise receive less weight;
- durability magnifies the mechanism because small service-stock changes require
  large durable-investment flows and the user cost depends on expected relative
  prices; and
- this does not show that labor immobility by itself generates the positive
  durable comovement missing in BHK. It can enlarge output gaps and inefficient
  price movements; positive quantity incidence remains shock-, rigidity-, and
  policy-dependent.

The robust paper-level result is the inverse relation between labor mobility and
the optimal weight on the otherwise downweighted sector. The estimated numerical
weight, welfare magnitude, and positive industry responses are substantially more
conditional.

## Stylized Two-Sector Environment

Households consume a Cobb--Douglas aggregate of goods `C` and `D`, initially both
nondurable, and supply sectoral labor through a CES aggregator. Parameter
`lambda>0` is the intratemporal elasticity of substitution between sectoral
labor services. Perfect mobility is `lambda -> infinity`; small `lambda` makes
labor nearly non-substitutable. This is a representative-household reduced form,
not a worker-flow model with occupations, switching costs, unemployment, entry,
or worker heterogeneity.

The two labor-supply schedules imply source equation (8):

```text
w_Ct / w_Dt
  = [chi_C/(1-chi_C)]^(-1/lambda)
    [N_Ct/N_Dt]^(1/lambda).
```

After log-linearization,

```text
w_hat_Ct - w_hat_Dt = (1/lambda)(N_hat_Ct-N_hat_Dt).   [eq. (23)]
```

Thus a given relative-hours movement requires a larger relative-wage movement
when labor is less mobile. The friction is neutral at the deterministic steady
state; its effects appear during asymmetric reallocation.

Each sector contains monopolistically competitive firms with linear labor-only
production and Rotemberg price adjustment costs. Aggregate and sector-specific
labor-productivity shocks follow AR(1) processes. There are no input-output
linkages, capital, borrowing constraints, firm entry, or inventories in the
stylized model.

The interest-rate rule responds to its lag, a sectoral inflation composite, the
output gap, and output-gap growth. The composite is

```text
Pi_tilde_t = Pi_Ct^(1-tau) Pi_Dt^tau,
```

where `tau` is the policy weight on sector-D inflation. The output gap is relative
to a flexible-price allocation that retains the same labor-mobility friction.
Policy therefore targets a constrained-efficient allocation, not an allocation
in which the labor friction has been removed.

## Relative-Price Mechanism

Combining relative labor supply, the relative-price identity, and the two sector
Phillips curves under equal markups and price adjustment costs gives source
equation (27), schematically:

```text
Q_hat_t
 = omega_1 (1/lambda)(N_hat_Dt-N_hat_Ct)
   - omega_1(A_hat_Dt-A_hat_Ct)
   + omega_2 beta E_t(Pi_hat_D,t+1-Pi_hat_C,t+1)
   + omega_2 Q_hat_t-1.
```

Perfect mobility removes the first term. Lower mobility scales up the wage-cost
pressure associated with sectoral reallocation, while price stickiness prevents
immediate absorption. Relative prices and output gaps therefore become more
volatile after asymmetric shocks. Mobility has little role for a symmetric
aggregate shock that makes the sectors comove and requires little reallocation.

Figure 1 uses heterogeneous price rigidity with flexible sector-D prices and a
standard, non-optimized Taylor rule. Lower mobility produces larger output gaps
and different interest-rate and sector-inflation responses, mostly on impact;
the simple model's paths converge after roughly one year. These are calibrated
structural responses to one-standard-deviation model shocks, not identified U.S.
industry IRFs.

## Durability Extension And BHK Comparison

When sector D becomes durable, the stock evolves as

```text
D_t+1 = (1-delta)D_t + I_Dt,                              [eq. (19)]
```

and the purchase condition becomes

```text
Q_t = UD_t/UC_t + (1-delta) E_t[Lambda_t,t+1 Q_t+1].     [eq. (21)]
```

The paper's relative-price expression is

```text
Q_hat_t
 = (C_hat_t-D_hat_t)[1-(1-delta)beta]
   + (1-delta)beta E_t[R_hat_real,t-Q_hat_t+1].           [eq. (28)]
```

Long service life lowers the weight on the current marginal-rate-of-substitution
term and increases the role of the real rate and expected relative price. Small
stock changes require large investment-flow changes, so durability magnifies the
reallocation and policy tradeoff created by limited mobility.

This extends but does not overturn BHK. Cantelmo--Melina places price stickiness
in both sectors for its stylized durability experiment and later adds sticky
wages and durable investment adjustment costs. Limited mobility magnifies wage
and relative-price dispersion; it is not presented as a standalone mechanism
that makes a flexible-price durable expand with the aggregate economy. In the
fully fledged counterfactual with flexible durable prices, the optimal durable
inflation weight is zero at the estimated mobility level and becomes positive
only under much stronger immobility, largely through sticky wages.

## Stylized Calibration And Comparator Ladder

The quarterly baseline uses `beta=0.99`, inverse Frisch elasticity `0.5`, equal
sector expenditure shares, a 20% gross markup, price duration of four quarters,
and symmetric shock persistence `0.90` and standard deviation `0.01`. The
mobility ladder is `lambda={infinity,1,0.10}`. Heterogeneity is then introduced
one dimension at a time:

- flexible sector-D prices versus sector-C Rotemberg parameter 60 or 120;
- sector-D expenditure share 0.30; or
- sector-D quarterly depreciation 0.010, approximately 4% annually.

The stylized values are illustrative convenience choices. The paper says
`lambda=1` is consistent with prior macro estimates and calibrations, but this is
not target-specific evidence for every industry pair. The equal shock processes
also make the symmetric result mechanical by construction.

The optimized sector-D inflation weights from Table 1 are:

| Asymmetry | `lambda=infinity` | `lambda=1` | `lambda=0.10` |
| --- | ---: | ---: | ---: |
| symmetric economy | 0.5000 | 0.5000 | 0.5000 |
| sector D flexible prices, sector C rigidity 60 | 0.0000 | 0.0373 | 0.0709 |
| sector D share 0.30 | 0.2842 | 0.3195 | 0.3390 |
| sector D durable | 0.0538 | 0.0638 | 0.2232 |

In the durability case, the quasi-immobile relative price is reported as 1.3 and
1.8 times as volatile as under limited and perfect mobility. Most non-durable
stylized optimizations put the interest-smoothing coefficient exactly at its
upper bound of one, turning the rule into a price-level rule. This supports the
comparative-static pattern but warns against treating the optimized coefficient
vector as an interior empirical policy recommendation.

## Welfare And Determinacy Contract

The Ramsey planner maximizes household utility subject to the model equilibrium
and a penalty on deviations of the nominal rate from steady state. The penalty
weight is chosen to keep the per-period probability of the nominal rate falling
below one under 0.01. Consumption-equivalent welfare losses exclude this penalty.
The model and welfare are approximated to second order around the numerically
computed Ramsey steady state.

The optimized simple rule restricts `rho_r` and `tau` to `[0,1]` and inflation,
output-gap, and output-growth coefficients to `[0,5]`. These implementability
bounds are part of the result; several reported optima hit zero, one, or five.
The welfare comparator retains the same labor mobility in Ramsey and the simple
rule, so reported losses measure policy-rule approximation conditional on the
labor friction, not the social cost of labor immobility itself.

The source reports determinacy because price-level rules with positive feedback
are determinate under cited results, while interior inertial rules satisfy the
reparameterized Taylor principle. It states that the fully fledged cases are also
determinate. The tractable paper does not report an independent eigenvalue table
or executable determinacy check.

## Fully Fledged Estimated Model

The medium-scale extension adds external habits in nondurables, quadratic
durable-investment adjustment costs, sectoral Rotemberg wage rigidity, sectoral
price- and wage-markup shocks, government purchases of nondurables, and a
monetary shock. Sector-specific productivity shocks are removed. Aggregate GDP
is used to identify aggregate technology, while sector inflation is used to
identify cost-push shocks and sector price rigidity within the model. This is a
structural Bayesian decomposition, not external-instrument identification.

The estimation sample is 1969Q2--2007Q4, deliberately excluding the Great
Recession and ZLB regime. Ten observables are aggregate GDP, durable and
nondurable consumption growth, sector real-wage growth, sector hours, sector
inflation, and the federal funds rate. “Durables” combine consumer durables and
residential investment; “nondurables” combine nondurable goods and services.
Those are two broad aggregates, not detailed production industries.

Calibrated parameters include quarterly `beta=0.99`, durable depreciation
`delta=0.010`, durable expenditure share `0.20`, 20% price markups, 5% wage
markup, steady-state hours `0.33`, and government-output share `0.20`. Two
Metropolis--Hastings chains of 150,000 draws are reported. The tractable paper
does not report acceptance rates, retained draws, burn-in, thinning, trace or
rank diagnostics, Monte Carlo standard errors, or a convergence statistic.
Posterior validity and exact numerical replication therefore remain unverified.

The mobility prior is Normal with mean 1 and standard deviation 0.1. Its
posterior is

```text
lambda = 1.2250, 90% interval [1.0966, 1.3591].
```

The posterior moves away from the informative prior but remains conditional on
the two-sector aggregation, measurement system, shocks, habits, adjustment
costs, and nominal frictions. The estimated policy inflation weight is `0.2264`
with interval `[0.1400,0.3080]`, near but not equal to the calibrated durable
expenditure share 0.20. Price and wage rigidity point estimates are higher in
durables but their intervals overlap across sectors.

## Estimated-Model Policy Results

Using posterior means and calibrated parameters, Table 4 reports:

| Durable-price regime | Mobility | Optimal durable-inflation weight | Consumption-equivalent loss vs Ramsey |
| --- | ---: | ---: | ---: |
| sticky | infinity | 0.0187 | 0.0888% |
| sticky | 1.2250 | 0.1500 | 0.1364% |
| sticky | 0.10 | 0.7724 | 0.2754% |
| flexible | infinity | 0.0000 | 0.0877% |
| flexible | 1.2250 | 0.0000 | 0.1092% |
| flexible | 0.10 | 0.5883 | 0.2255% |

Thus the inverse mobility--weight relationship survives the medium-scale
extension. With flexible durable prices it does not produce a positive durable
inflation weight at the estimated mobility level; the large positive weight at
`lambda=0.10` is mainly driven by sticky durable-sector wages. Appendix G shows
that when both durable wages and prices are flexible, the weight is zero at
`lambda=1.2250` but remains 0.0589 at `lambda=0.10`.

The comparative static persists when individual sector shocks are removed,
nominal or real frictions are changed, depreciation rises even to full quarterly
depreciation, and alternative policy rules include wage inflation, real wage
growth, or relative wage growth. However, the exact weights and welfare losses
move materially, and some rule coefficients hit imposed bounds. “Robust” means
the inverse ordering survives this source's counterfactual set, not that a unique
policy weight or welfare magnitude is empirically stable.

## The “10 Percent” Denominator

Table 5 contains two exercises at estimated mobility:

- holding the estimated rule coefficients fixed and optimizing only `tau` changes
  it from 0.2264 to 0.2988 and reduces the Ramsey-relative consumption loss from
  0.6419% to 0.6375%, a 0.70% reduction in that loss;
- optimizing the other rule coefficients but fixing `tau=0.2264` raises the
  Ramsey-relative loss from 0.1364% to 0.1502%, which is 10.1% of the smaller
  loss.

The headline “welfare loss up to 10 percent” is therefore not a 10% permanent
consumption loss. It is a 10.1% proportional increase in an already small
Ramsey-relative consumption-equivalent loss. The absolute increment is 0.0138
percentage points of permanent consumption under the source normalization.
This denominator must accompany any later citation.

## Default And Assumption Audit

| Choice | Provenance | Why used | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| two sectors | Aoki/Erceg--Levin lineage | isolates mobility and policy weights | hides industry-pair and network heterogeneity | detailed-industry source comparison | analytical convenience |
| CES labor aggregator | Horvath lineage | one mobility parameter in representative-agent model | conflates occupations, skills, switching costs, and geography | compare direct reallocation evidence before empirical question | reduced-form hypothesis |
| constrained-efficient comparator keeps mobility | source welfare contract | isolates nominal-policy loss | can be misread as welfare cost of labor friction | state comparator with every welfare claim | reviewed comparator |
| symmetric equal shock laws | stylized baseline | makes clean null case | mobility irrelevance follows partly by construction | activate one asymmetry at a time | analytical control |
| `lambda={infinity,1,0.10}` | prior literature and illustration | spans mobility regimes | 0.10 may be far outside target industry evidence | posterior and intermediate-grid checks | comparator ladder |
| quarterly durable depreciation 0.010 | Monacelli lineage | structures/housing-like service life | one rate pools consumer durables and housing | Appendix G depreciation ladder | calibrated hypothesis |
| Rotemberg-to-Calvo duration mapping | cited convention | interpretable nominal baseline | local equivalence need not hold dynamically/welfare-wise | flexible-price and alternative rigidity cases | convenience mapping |
| second-order Ramsey with rate penalty | source method | nonlinear welfare and approximate ZLB control | penalty is not an occasionally binding solution | report loss without penalty and ZLB probability target | method boundary |
| bounded rule search | implementability argument | avoids extreme coefficients | boundary solutions obscure the unconstrained optimum | record coefficients at bounds | material numerical default |
| posterior means in policy exercise | source convention | tractable quantitative policy | ignores posterior uncertainty and parameter covariance | no posterior policy distribution reported | plug-in estimate |
| mobility Normal prior `1,0.1` | Iacoviello--Neri lineage | prior empirical discipline | informative prior can shape estimate | compare prior and posterior; convergence still missing | inherited prior hypothesis |
| pre-2008 sample | avoids ZLB regime | matches linear policy rule | limits current external validity and crisis behavior | do not generalize to ZLB/current policy | sample restriction |

## Mapping To The Industry-Response Mission

Cantelmo--Melina establishes that factor mobility is part of the estimand, not a
minor calibration. Industry wage, hours, and relative-price responses to a
sectoral disturbance cannot be compared across models that silently move from
one labor market to segmented labor. The source also supplies a useful nested
test: mobility should matter much more for asymmetric sectoral shocks than for
aggregate shocks that induce comovement.

It does not yet make optimal sectoral inflation weighting the best project
question. The empirical object is two broad consumption/investment aggregates,
the shocks are model-identified, the principal contribution is normative, and
the exact final article/code are uninspected. For a positive industry-response
question, a later design would need direct industry labor reallocation or wage
exposure data and a named external shock. For a policy question, the relevant
candidate would be whether empirically measured mobility changes a defensible
industry inflation aggregator beyond size, rigidity, durability, and network
position.

## Evidence Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| mobility mechanism enters L2 | pass: complete arXiv model and appendices inspected | final-version/code gap blocks exact fidelity | publication revisions | retain mobility as model-choice dimension | final replication |
| lower mobility raises relative-price volatility under asymmetry | pass analytically and across source calibrations | two-sector CES labor structure limits transfer | direct industry mobility evidence | compare with identified response sources | universal empirical magnitude |
| lower mobility repairs BHK positive comovement | fail: source shows wage/price pressure and policy tradeoff, not a standalone sign repair | sticky wages/prices and shocks determine signs | joint quantity evidence | preserve BHK veto separately | positive durable response explanation |
| inverse mobility--optimal-weight relation is source-robust | pass across reported counterfactuals | bounded optimization and missing code remain | numerical/global optimum fidelity | use as normative candidate mechanism only | unique optimal weight |
| headline implies 10% consumption loss | fail: it is 10.1% of a 0.1364% comparator loss | denominator resolved | final-version wording | cite absolute and relative loss together | large absolute welfare loss |
| source selects project question | fail | broad aggregation, model identification, and normative scope | remaining shock families | continue frozen L2 with fiscal evidence | benchmark or L4 selection |

## Post-Reading Red Team

The strongest alternative explanation for the estimated mobility result is that
`lambda` absorbs omitted heterogeneity in sector wage setting, occupational mix,
hours measurement, sector aggregation, and shocks inside a two-sector model. The
tight prior and absence of reported MCMC convergence diagnostics make the
posterior interval less decisive than its precision suggests.

Evidence that would overturn the transferable mechanism would be a correctly
specified asymmetric-sector model or identified event in which lower measured
mobility systematically reduces wage differentials and relative-price pressure,
or a reproduced optimization showing the inverse weight ordering is a local or
boundary-search artifact. The weakest evidence is the exact optimized policy and
welfare magnitude. The strongest evidence is the transparent relative labor-
supply equation plus the repeated qualitative ordering across asymmetries and
reported robustness cases.

Nothing in this note authorizes a model, benchmark, calibration, simulation,
estimation, policy recommendation, or research-question selection.
