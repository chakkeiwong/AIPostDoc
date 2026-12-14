# Aguilar, Dominguez-Diaz, Gallegos, And Quintana (2026): L4 Neighbor Technical Reading

Date: 2026-07-17

Status: `SUPPLEMENTARY_L4_FOREIGN_PRICE_NETWORK_NEIGHBOR_TECHNICALLY_READ_WITH_CALIBRATION_CODE_AND_IDENTIFICATION_LIMITS`

## Identity And Role

- Pablo Aguilar, Ruben Dominguez-Diaz, Jose-Elias Gallegos, and Javier
  Quintana, *The Transmission of Foreign Shocks in a Networked Economy*.
- Banco de Espana Working Paper 2607, February 2026.
- DOI `10.53479/42526`.
- Local 92-page PDF:
  `02_citation_closure/source_papers/aguilar_dominguez_diaz_gallegos_quintana_2026_foreign_shocks_networked_economy_bde2607.pdf`.
- SHA-256:
  `03ec2e115ae6391dfeeaa1877b9113c5332030ec3f7646471c6e84f76c82151c`.

The Banco de Espana series states that its papers are anonymously refereed. This
is a post-freeze L4 closest-neighbor unit, not a sixteenth frozen L2 unit. It is
the closest technically readable source found for foreign-price shocks in an
open-economy New Keynesian production network and their monetary-policy
trade-off.

## Research Intent And Evidence Contract

The source asks how domestic and international input-output linkages transmit
an exogenous increase in import prices and whether multisector trade imbalances
create an inflation-output trade-off absent from a one-sector small open
economy.

The mechanism under test is not "foreign shocks" generically. It is a sectoral
import-price wedge whose direct and indirect cost effects interact with Calvo
pricing, sectoral terms of trade, trade imbalances, wages, and monetary policy.

The relevant comparator ladder is:

1. one-sector small open economy with intermediate goods;
2. multisector closed economy with a production network;
3. multisector open economy without non-energy IO links;
4. economies retaining only domestic or only international non-energy IO;
5. the fully calibrated domestic and international network.

The primary source criterion is whether the analytical Phillips curve contains
additional sectoral terms-of-trade and trade-imbalance wedges and whether the
calibrated network counterfactuals materially change cumulative inflation and
the policy trade-off. The promotion veto is empirical identification: the paper
does not estimate a causal foreign-price or foreign-demand shock by receiving
industry. Calibration fit and impulse-response differences are explanatory
model evidence, not identified incidence.

The unit does not conclude that its price wedge is the primitive cause of an
observed episode, that its calibrated shares or elasticities are project
defaults, that the model is estimated, or that its policy ranking transfers to
another country, shock, inflation index, or welfare objective.

## General Open-Economy Network

The general environment contains `K` countries and `I` sectors per country.
Households consume nested sector-country-variety bundles, supply labor, and
trade domestic and international bonds. Firms are monopolistically competitive,
use labor and domestic and foreign intermediate goods under constant returns,
and reset prices with sector-country Calvo probabilities. Import price wedges
enter the prices paid by domestic consumers and firms without requiring a
contemporaneous change in exporter activity.

For domestic sector `i`, nominal marginal cost depends on wages, domestic
supplier prices, and foreign prices plus the wedge:

```text
mc_t = alpha w_t + Omega_H p_H,t + Omega_F (tau_t + p_F,t).
```

Thus a foreign price change can affect a sector directly through `Omega_F` and
indirectly when the prices of domestic suppliers respond through `Omega_H`.
Exchange rates and aggregate labor supply provide additional general-equilibrium
channels.

## Analytical Small Open Economy

The tractable analytical version imposes log utility, unit elasticities across
goods and between labor and intermediates, complete international financial
markets, producer-currency pricing, and production subsidies that remove
steady-state monopolistic distortions. These assumptions make the flexible-
price allocation efficient and are relaxed selectively in the quantitative
model.

The sectoral New Keynesian Phillips curves are

```text
pi_H,t = kappa (mc_t - p_H,t) + beta E_t pi_H,t+1.          [eq. 27]
```

Under flexible prices, the domestic price response to the foreign price wedge
is

```text
p_H,n,t = (I - Omega_H)^(-1) Omega_F tau_t,                 [eq. 34]
```

and natural GDP is unchanged, `y_n,t = 0` [eq. (35)]. The latter is a result of
this efficient, unit-elastic analytical environment, not a generic prediction
that foreign price shocks cannot affect potential output.

In the one-sector small open economy, source equation (36) is

```text
pi_H,t = kappa (1 + phi) (1 - omega_H) y_gap,t
         + beta E_t pi_H,t+1.
```

Closing the output gap stabilizes domestic inflation. Openness does not alter
the slope under the analytical restrictions, so the divine coincidence holds.

In the multisector open economy, source equation (37) adds three objects:

- sectoral terms-of-trade gaps;
- a wedge between lagged domestic prices and their efficient response to the
  import-price shock;
- sectoral trade imbalances that affect labor supply, wages, marginal costs,
  and inflation.

The source proves that international production networks steepen the output-gap
slope relative to its closed-economy counterpart. Higher domestic production
requires imported intermediates, so consumption rises less than output; the
larger labor response raises real wages, marginal costs, and inflation. A second
result shows that the trade-imbalance matrix is hollow: the mechanism requires
cross-sector production relationships and disappears in the one-sector or
diagonal-network limit.

The important result is therefore not merely that imported inputs raise costs.
Even when the aggregate output gap is closed, inefficient sectoral terms of
trade and trade imbalances can keep domestic sectoral inflation away from its
target. A constant-weight domestic-inflation index generally cannot restore the
one-sector divine coincidence.

## Quantitative Model And Data Mapping

The quarterly quantitative model has 44 sectors in each of six regions: Spain,
France, Italy, Germany, the rest of the euro area, and the rest of the world. It
adds CRRA utility, incomplete financial markets with a small debt-elastic
premium, nominal wage rigidity, general CES production and consumption nests,
energy/non-energy aggregation, heterogeneous country-sector Calvo prices, and a
monetary union.

The principal data mappings are:

- 2019 OECD ICIO consumption and domestic/international intermediate shares;
- Eurostat FIGARO labor shares and implied markups;
- Gautier et al. CPI micro price frequencies mapped from COICOP to NACE;
- Dhyne et al. price frequencies for energy categories missing from the newer
  micro-price source;
- Brent crude-oil dynamics for the imported-energy price-wedge persistence.

The calibrated foreign-price process is AR(2), with printed coefficients `1.17`
and `-0.2`. The experiment is defined directly as a 10 percent increase in the
price wedge between rest-of-world energy mining and euro-area firms, so the
unit innovation variance is a normalization rather than the reported treatment
size.

Material calibrated defaults include inverse Frisch elasticity `1`, wage Calvo
probability `0.75`, labor-intermediate elasticity `0.5`, energy/non-energy
elasticity `0.4`, within-energy and within-non-energy production elasticities
`0.2`, short-run trade elasticities `1`, interest smoothing `0.7`, inflation
response `1.5`, and output response `0.125`. These are source choices with mixed
provenance, not estimated joint parameters or reviewed project defaults.

## Baseline Responses

The 10 percent imported-energy price wedge lowers euro-area GDP and consumption.
Consumption falls more because the wedge is also a negative wealth transfer.
Headline inflation rises immediately as flexible energy prices pass through;
core and wage inflation respond more persistently as higher selling prices feed
back into intermediate costs. The monetary-union policy rate rises, and the euro
appreciates under the source's exchange-rate convention.

These are model impulse responses. No observed foreign shock, industry local
projection, or estimated causal response is used to discipline their dynamic
magnitudes.

## Network Counterfactuals

The main counterfactuals do not remove energy as an input. They set non-energy
IO coefficients to zero while preserving the baseline direct use of energy by
households and firms:

- no domestic or international non-energy production network;
- no domestic non-energy network, with international links retained;
- no international non-energy network, with domestic links retained.

This definition matters. The "no network" path is not a no-intermediate-input
economy and does not remove the direct energy treatment. Impact headline
inflation is therefore similar across arms.

At the end of the reported horizon, cumulative headline inflation without
non-energy IO links is about 60 percent of the full-network baseline. The source
attributes roughly 20 percent of the total headline response to the
international network, with a material interaction between domestic and
international links: adding their separate marginal effects recovers only about
85 percent of the full baseline response. These are calibrated nonlinear
counterfactual contributions, not an empirical variance decomposition.

The appendix reports that a same-sized semiconductor price wedge produces a
smaller but more persistent inflation episode. Cross-country paths also differ
under the common energy shock because IO structure, consumption shares, and
price rigidity differ. Equalizing those objects sequentially narrows the
dispersion. These are useful mechanism falsifiers against a representative
country-sector model.

## Monetary-Policy Trade-Off

The policy comparison holds the price-wedge shock fixed and contrasts:

- looking through: inflation coefficient `1.5`, output-gap coefficient `0`;
- leaning against the wind: inflation coefficient `10`, output-gap coefficient
  `0`.

The source then compares the full model with a common-parameter one-sector limit
and with a closed-economy limit that removes foreign IO and consumption shares.
In the plotted IRFs, the output-gap trade-off appears roughly three-fourths
smaller in the one-sector limit and about one-third smaller in the closed
economy. These statements concern path differences between the two rules.

Source equation (49) defines a separate differential sacrifice ratio using
discounted cumulative output-gap and inflation differences between the two
policy stances. Under that metric, the ratio is `21.31` percent lower in the
one-sector economy and `7.30` percent lower in the closed economy than in the
full network. These percentages are not inconsistent with the larger visual
path reductions because they are different computed objects. They must not be
silently pooled.

The policy exercise does not solve an optimal Ramsey problem. It compares two
Taylor-rule coefficients and a constructed sacrifice ratio. Welfare, central-
bank loss weights, shock uncertainty, and parameter uncertainty do not enter
the ranking.

## Defaults And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| 2019 OECD ICIO network | source calibration | crisis-era or later trade structure differs | repeat with alternative vintage only after question selection | calibration baseline |
| FIGARO labor shares and implied markups | source calibration | accounting/markup mapping confounds technology | compare direct labor-share and alternative markup treatment | calibration baseline |
| COICOP-to-NACE price mapping | source plus concordance | consumption-price frequency mismeasures producer-price rigidity | inspect mapping and energy exceptions | measurement hypothesis |
| Atalay substitution elasticities | transferred estimates | source/target sectors and horizon differ | elasticity sensitivity before mechanism promotion | imported hypothesis |
| AR(2) Brent price wedge | source time-series fit | oil price mixes supply, demand, geopolitical, and financial forces | compare with an externally identified energy shock | treatment-shape hypothesis |
| no-network counterfactual retains energy inputs | source experiment | reader interprets it as removal of all intermediates | state the retained direct treatment in every comparison | reviewed comparator definition |
| Taylor rules `1.5` versus `10` | source policy experiment | extreme rule difference drives trade-off | report rule definition and avoid optimal-policy language | policy comparison only |
| one-sector and closed limits | source counterfactuals | each changes several structures at once | distinguish common parameters from removal of foreign shares | nested comparators with limits |

## Code And Replication Boundary

The Banco de Espana source PDF and full embedded appendices are durably captured.
No public code or replication package was located on the checked official and
exact-title repository routes. No OECD/FIGARO data transformation, price-
frequency concordance, calibration, log-linear solution, impulse response, or
policy counterfactual was reproduced.

## L4 Consequence

The generic question "how do foreign input-price shocks propagate through
domestic and international production networks, and how do networks alter the
inflation-output trade-off?" is substantially answered at the theoretical and
calibrated-model level. The source already supplies:

- a multisector open-economy New Keynesian derivation;
- explicit domestic and international IO channels;
- one-sector, closed-economy, and network shutdown comparators;
- heterogeneous euro-area sector/country calibration;
- a foreign-energy price-wedge experiment;
- monetary-rule and sacrifice-ratio comparisons.

It does not supply identified empirical foreign-shock incidence by receiving
industry. That gap is scientifically real but crowded: HLPN already disciplines
global transmission versus recovered-shock covariance, and Dhyne et al. (2022)
is an exact-title metadata neighbor for foreign-demand shocks, firm responses,
and worker impacts. Until the Dhyne source is technically accessible, a generic
foreign-demand or foreign-price candidate is not novelty-safe.

A surviving external branch would need a clearly different treatment and
estimand, such as an externally dated foreign shock crossed with predetermined
industry exposure and a response vector that can discriminate terms-of-trade,
labor, nominal-rigidity, and substitution mechanisms. That is a research-gap
description, not a selected question.

## Technical Verdict

`GENERIC_FOREIGN_PRICE_NETWORK_POLICY_QUESTION_SUBSTANTIALLY_ANSWERED_EMPIRICAL_INCIDENCE_DELTA_REMAINS_CROWDED_AND_ACCESS_LIMITED`

## Nonclaims

This reading does not establish an identified primitive foreign or energy
shock, empirical industry incidence, exact replication, code fidelity, optimal
monetary policy, transferable sacrifice ratios, a selected external-shock
question, a primary benchmark, or authorization to construct a model.
