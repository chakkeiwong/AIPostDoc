# Flynn, Patterson, And Sturm (2024): Fiscal L4 Deepening Technical Reading

Date: 2026-07-17

Status: `L4_DEEPENING_TECHNICAL_READ_COMPLETE_REVISED_WORKING_PAPER_CODE_NOT_LOCATED`

## Identity, Version, And Role

- Joel P. Flynn, Christina Patterson, and John Sturm, *Fiscal Policy in a
  Networked Economy*.
- NBER Working Paper 29619, DOI `10.3386/w29619`.
- The hash-bound source is dated December 2021 and explicitly says "Revised
  June 2024." It is therefore cited here as the 2024 revision, not silently as
  the first 2021 version suggested by the local filename.
- Local 93-page PDF SHA-256:
  `7796a575694e1fa722275eb1f1dced38330e9a2b69f5e125ce6dcde7271b3104`.
- NBER labels the source a non-peer-reviewed working paper.

This is the second completed source unit in the reopened L4 fiscal tree. It was
prioritized because the paper uses the word *rationing*, develops granular
industry-region purchase multipliers, and might therefore have supplied the
capacity mechanism missing from the Barattieri--Cacciatore--Traum (BCT)
downstream result. Technical reading rejects that interpretation. The main
paper rations household labor income under deficient aggregate labor demand;
it does not ration product supply, intermediate inputs, firm capacity, or
customer access to suppliers.

## Question And Equilibrium Object

The paper asks how government purchases and transfers propagate through four
overlapping structures:

1. input-output requirements;
2. regional trade;
3. heterogeneous employment and labor-income incidence; and
4. heterogeneous marginal propensities to consume (MPCs) and consumption
   directions.

Its central policy question is where purchases or transfers should be targeted
to generate the largest aggregate private-plus-public-consumption response or
the greatest welfare relief under underemployment. This is an allocation and
incidence question. It is not a dynamic DSGE estimate of recipient, supplier,
and customer impulse responses.

The baseline is a two-period competitive economy. First-period nominal wages
and wage inflation are fixed by downward rigidity, while the nominal interest
rate is fixed at a binding lower bound. Firms maximize profits using constant-
returns-to-scale (CRS) technology in labor and intermediate inputs. Their labor
demand is unconstrained. Because desired aggregate labor supply exceeds labor
demand, households take their realized first-period labor as assigned by a
rationing function and can be involuntarily underemployed. Second-period labor
clears normally.

Prices are pinned down by technology and fixed wages under the paper's
non-substitution theorem. They are independent of government demand in the
comparative statics. Thus the paper deliberately excludes the producer-price,
wage-bidding, substitution, and capacity mechanisms that BCT invokes to explain
downstream customer contraction.

## Labor Rationing Is Not Capacity Rationing

The source's baseline equations make the distinction exact:

```text
firm i:     choose inputs and labor to maximize p_i F_i(X_i,L_i)-p'X_i-L_i,
household n realized labor: mu_n l_1n = R_n(L_1),
firm labor demand: unconstrained,
household labor: demand-determined.
```

Appendix B first writes a more general non-price labor-assignment mechanism in
which either workers or firms could be quantity-rationed. Under free disposal,
allocative efficiency, deficient aggregate labor demand, and GHH preferences,
Proposition 6 reduces that general labor-market object to the main-text case:
firms receive their preferred labor demand and households are rationed on the
supply side. Even this broader appendix concerns labor-market matching. It does
not impose a production ceiling or ration intermediate/product deliveries.

It would therefore be wrong relative to the paper to read "rationing" as the
supplier congestion, capacity utilization, decreasing returns, or product
shortage mechanism that could raise BCT customers' input costs. FPS instead
assumes exactly the slack-labor environment in which a positive final-demand
shock can call forth more CRS production at fixed prices.

## Generalized Multiplier

For a partial-equilibrium first-period final-demand change `dY_bar`, source
equations (9)--(11) give the local general-equilibrium final-output response as

```text
dY = [I - C_hat m R_L L_hat (I-X_hat)^(-1)]^(-1) dY_bar.
```

Reading from right to left:

- the Leontief inverse maps final demand into gross production;
- unit labor requirements map production into labor demand;
- the marginal rationing matrix maps labor demand into household income;
- total MPCs map income into consumption expenditure; and
- directed consumption shares map expenditure back into goods demand.

The outer inverse repeats this income-spending loop. The formula is a local
fixed-price generalized Keynesian multiplier, not a nonlinear capacity or price
response. The maintained spectral-radius conditions make the inverse well
defined. Proposition 9 gives local comparative statics in this generalized MPC
matrix; Proposition 10 shows that, when bias and homophily effects vanish,
adding IO links compresses the range of purchase multipliers across origins.

The paper decomposes multiplier differences into:

- **incidence:** whether direct and supplier-side revenues reach high-MPC
  households;
- **bias:** whether initially affected households spend toward industries whose
  workers have high MPCs; and
- **homophily:** whether high-MPC households disproportionately buy from other
  high-MPC households.

These are distributional propagation margins. None creates higher supplier
prices or a negative customer quantity under the baseline.

## Data, Calibration, And Defaults

The 2012 U.S. calibration has 51 regions (50 states plus Washington, D.C.), 55
industries, and 2,805 state-industry pairs. It uses:

- BEA 2012 make, use, imports, compensation, output, and operating-surplus
  data;
- Commodity Flow Survey microdata for interstate sourcing;
- PSID income and consumption changes;
- CEX consumption baskets and CPI deflation;
- ACS demographic employment and earnings; and
- IRS Statistics of Income dividend-income shares.

There are 80 baseline household demographic groups plus shareholders and
foreigners. The regional IO matrix additionally imputes capital expenditure as
an input. Nontradables are assumed locally sourced. Directed MPCs impose linear
Engel curves and use unemployment transitions as an instrument for earnings.
The shareholder MPC is set to 0.028, foreign recipients have zero U.S. MPC,
and the rationing matrix imports an MPC--earnings-elasticity correlation of
1.332 from Patterson (2019).

These choices are calibrated or imputed sufficient statistics, not jointly
estimated primitive parameters. In particular, treating capital as an input,
assuming common investment composition, assigning nontradables locally, and
using CFS shipment shares for household sourcing can affect network paths. The
paper reports robustness exercises, but these assumptions cannot be transferred
as project defaults.

## Quantitative Findings And Statistical Boundary

The calibrated GDP-proportional purchases multiplier is 1.30. Purchase
multipliers targeted to individual state-industry pairs range approximately
from 1.1 to 1.6. Transfer multipliers are more dispersed and can be slightly
negative for household types with estimated negative MPCs. Consequently, no
unqualified algebraic claim that every possible multiplier or marginal response
is positive is warranted.

For the calibrated purchase policies, however, the relevant result is direct:
all reported state-industry purchase multipliers are positive. More than 99
percent of their variance is attributed to initial incidence; the combined
bias and homophily contribution is below 0.6 percent in the baseline. Removing
IO inputs leaves the GDP-proportional purchase multiplier at 1.30 but widens
the distribution across targeted origins. Rich IO structure matters for where
income and consumption land, while household consumption direction contributes
little to the aggregate multiplier in this calibration.

These are deterministic model/calibration outputs and decompositions, not a
stochastic ranking with sampling uncertainty. The MPC, trade, and labor-income
objects are estimated with uncertainty that is not propagated into uncertainty
intervals for the full multiplier distribution in the inspected headline
results.

## Empirical Validation Is Inconclusive

Appendix F applies the generalized multiplier to Nakamura--Steinsson state
military-spending variation over 1966--2006. With two-year state GDP growth as
the outcome, Table A1 reports:

| Predictor | Coefficient | Standard error |
| --- | ---: | ---: |
| full model prediction | 1.176 | 0.278 |
| diagonal/within-state component | 1.301 | 0.360 |
| off-diagonal spillover component | 0.062 | 1.705 |

The full-model coefficient is closer to the strict model prediction of one
than the simple state-spending coefficient, and the reported R-squared rises
from 0.316 to 0.322. Those differences are descriptive. The source itself says
the estimates are noisy and largely inconclusive; the spillover coefficient is
far too imprecise to validate the predicted cross-state/industry propagation.
The empirical appendix therefore cannot turn the calibrated generalized
multiplier into an identified explanation of BCT's downstream result.

## Code And Replication Evidence

The bounded official-access audit checked the NBER record, author/institutional
surfaces, and an exact-title public GitHub repository query. These routes
exposed the paper but no verified public code or replication package. This is a
route-specific negative result, not proof that no package exists. No data,
matrix construction, calibration, regression, or counterfactual was executed.

## Candidate-Changing Implication

FPS removes one tempting but false mechanism bridge:

> Labor rationing in a fixed-price underemployment model is not evidence that
> supplier capacity rationing explains a downstream customer contraction.

The paper remains valuable for a different purpose. It supplies a granular
state-industry fiscal-allocation comparator showing how purchase origins map
through IO requirements into heterogeneous household income and MPCs. Its
initial-incidence result warns that a fiscal question focused only on sector
centrality may miss the household distribution receiving labor income.

For the revised fiscal candidate, FPS therefore has two effects:

1. remove "labor rationing" from the list of candidate supply-capacity
   explanations for BCT; and
2. retain household-income incidence as an orthogonal mechanism that could
   matter for aggregate amplification and welfare, but does not reproduce the
   BCT customer-price/quantity sequence.

The fiscal branch still needs sources with actual factor congestion,
decreasing returns, product/supplier capacity, or post-award capacity expansion,
and a treatment clock comparable to BCT. Ferraz--Finan--Szerman is the next
shared capacity/timing unit.

## Direct Verdict And Nonclaims

| Claimed target | Quantity actually inspected | Verdict |
| --- | --- | --- |
| FPS supplies a network Keynesian fiscal multiplier | fixed-price local generalized multiplier plus 2012 calibrated matrices | correct within the source assumptions |
| FPS "rationing" is supplier or product capacity rationing | demand-deficient labor assignment with unconstrained firm labor demand | wrong relative to the source |
| FPS can generate BCT's supplier-price/customer-contraction mechanism | prices fixed by technology and wages; CRS production; no product scarcity | wrong relative to the claimed mechanism |
| targeted purchase multipliers are positive in the calibration | reported 1.1--1.6 state-industry range | supported as a calibrated source result |
| network spillovers are empirically validated | off-diagonal coefficient `0.062 (1.705)` | unsupported; source calls evidence inconclusive |
| executable replication is available | no package located on checked routes | not checked |

This unit does not select a research question or benchmark, authorize model
construction, establish causal validation of the generalized multiplier, rank
candidate frictions, or show that household incidence is irrelevant to welfare
or distributional outcomes.

