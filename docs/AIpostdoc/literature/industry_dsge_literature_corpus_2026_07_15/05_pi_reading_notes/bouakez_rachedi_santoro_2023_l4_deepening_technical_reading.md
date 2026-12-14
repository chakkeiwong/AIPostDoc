# Bouakez, Rachedi, And Santoro (2023): Fiscal L4 Deepening Technical Reading

Date: 2026-07-17

Status: `L4_DEEPENING_TECHNICAL_READ_COMPLETE_FINAL_ARTICLE_AND_OFFICIAL_APPENDIX_REPLICATION_BLOCKED`

## Identity, Versions, And Role

- Hafedh Bouakez, Omar Rachedi, and Emiliano Santoro, *The Government
  Spending Multiplier in a Multisector Economy*, *American Economic Journal:
  Macroeconomics* 15(1), 209--239, 2023, DOI `10.1257/mac.20200213`.
- The local 37-page August 2021 accepted-version PDF has SHA-256
  `a3797eed33bb78042ace429aafc68595a8265c65e1d3c669074ff776423d23d5`.
- The official 30-page AEA supplemental appendix has SHA-256
  `8244464bec397d31c88fb9a1e216fb390c25d8d0a11673d661129dddcf2ff9c7`.
- The final AEA page identifies replication DOI `10.3886/E147524V1`.
  The accepted PDF's reference uses `10.38886/E147524V1`; that identifier is
  wrong. The corrected DOI resolves to an openICPSR Cloudflare challenge in
  the current environment, so neither the file list nor code was inspected.

This is the first completed source unit in the reopened L4 fiscal tree. Its
role is not to become a foundation. It is the closest calibrated multisector
New Keynesian comparator for asking why Barattieri--Cacciatore--Traum (BCT)
find negative downstream incidence after granular recipient procurement while
this paper predicts positive activity throughout the network after an aggregate
composition-preserving purchase shock.

## Question And Treatment

The paper asks how input-output linkages and sectoral heterogeneity change:

1. the aggregate present-value value-added multiplier relative to an average
   one-sector New Keynesian model; and
2. the cross-sector distribution of value-added responses to an aggregate
   government-purchase shock.

The fiscal process is

```text
log G_t = (1-rho) log G + rho log G_t-1 + u_t.
```

The government bundle is Cobb-Douglas across the 57 sector goods. Therefore a
one-percent aggregate innovation raises the *value* of purchases from every
sector by the same percentage and preserves the historical sector composition
of public spending. Lump-sum taxes finance the baseline shock.

This treatment is not BCT's treatment. In BCT, procurement innovations
originate in granular recipient industries, while downstream customers can be
exposed only through suppliers. In BRS, every downstream industry also receives
a direct government-demand increase. The opposing downstream signs are
therefore not, by themselves, evidence that the BRS structural frictions fail.
They reveal a treatment-composition and estimand discontinuity that must be
bridged before structural discrimination.

## Model Primitives, Timing, And Equilibrium

The quarterly economy contains a representative household, fiscal and monetary
authorities, and monopolistically competitive producers in 57 roughly
three-digit NAICS sectors. Financial and real-estate services are excluded.

The household values a CES aggregate of private consumption and government
services and supplies labor through a CES aggregator across sectors. Capital
services are aggregated in the same way. The substitution elasticities
`nu_N` and `nu_K` govern intersectoral factor mobility: finite elasticities
permit sector wage and rental-rate differences after shocks. Aggregate capital
is subject to convex investment adjustment costs.

Sector gross output is constant returns Cobb-Douglas in labor, capital, and an
intermediate-input bundle. Producers use sector-specific Calvo probabilities.
Competitive retailers construct private-consumption and investment CES bundles,
the government Cobb-Douglas bundle, and sector-specific CES intermediate-input
bundles. The sector resource constraint includes consumption, investment,
government demand, and sales to every intermediate-input user.

The monetary authority follows a smoothed Taylor rule in GDP-deflator inflation
and the output gap. The model is log-linearized around a zero-inflation steady
state and solved at first order. Present-value multipliers are then computed
after backing the variables into levels.

## Calibration And Default Audit

| Choice | Provenance | Why consequential | Failure mode for this lane | Status |
| --- | --- | --- | --- | --- |
| 57 sectors, 1997--2015 average BEA IO matrix | paper's quantitative design | determines shares, centrality, and government composition | differs from BCT's fixed 2007 NAICS4 requirements network and 2001--2019 procurement sample | reviewed source default, not project default |
| intermediate-input substitution `nu_H=0.1` | Barrot--Sauvagnat, Atalay, and Boehm et al. evidence | creates strong complementarity | may magnify supplier-cost incidence but is not estimated for BCT's recipient/customer treatment | transferred calibration hypothesis |
| labor and capital mobility `nu_N=nu_K=1` | Horvath for labor; capital assigned similarly | permits relative wage/rental movements | does not identify BCT's wage channel or sector capacity | source baseline hypothesis |
| consumption/investment substitution `nu_C=nu_I=2` | Hobijn--Nechio for consumption; investment assigned similarly | determines final-demand reallocation | investment value is transferred rather than estimated | mixed evidence and convenience |
| government persistence `rho=0.90` | source calibration | changes present-value multiplier materially | not BCT's empirical contract-duration/outflow timing | source baseline hypothesis |
| adjustment cost `Omega=20` | chosen to match eight-quarter investment trough after fiscal shock | disciplines crowd-out dynamics | target is aggregate Blanchard--Perotti evidence, not granular procurement investment | calibrated-to-response default |
| Calvo probabilities | matched from Nakamura--Steinsson and BCRM sector durations | drives real rigidity and centrality slope | mapping price spells to sectors differs from BCT PPI coverage | reviewed but measurement-sensitive |
| `mu=0.3` private-public consumption substitution | earlier empirical/model estimates | makes private and public consumption Edgeworth complements | can raise consumption response without bearing on downstream customer contraction | consequential preference default |
| Taylor coefficients `(0.8,1.5,0.2)` | Clarida--Gali--Gertler | maps flatter Phillips curve into real-rate response | monetary-regime dependence can reverse amplification at the ZLB | reviewed policy baseline |

The official appendix varies monetary rules, shock persistence, complementarity,
tax finance, sticky wages, factor mobility, investment substitution, and the
one-sector price-duration calibration. It supports robustness of the claim that
intermediate inputs amplify the *aggregate* multiplier relative to the specified
one-sector comparator. It does not test granular recipient shocks or isolate the
source of BCT's negative downstream response.

## Comparator Ladder And Quantitative Evidence

The baseline present-value multipliers are:

| Object | Average one-sector | Multisector |
| --- | ---: | ---: |
| value added | 0.4247 | 0.7444 |
| consumption | -0.0854 | 0.0453 |
| investment | -0.4899 | -0.3009 |

Relative to the multisector baseline, removing intermediate inputs reduces the
value-added multiplier from 0.7444 to 0.2372; imposing homogeneous price
rigidity reduces it to 0.5691. A diagonal roundabout-production matrix instead
raises it to 0.8703. Thus the presence of intermediate inputs drives aggregate
amplification, whereas the detailed off-diagonal network is essential for
cross-sector heterogeneity but not for a larger aggregate multiplier.

The stripped-down model explains the aggregate result through a flatter
economy-wide Phillips curve. Intermediate inputs reduce marginal-cost
sensitivity, and sectoral price-rigidity heterogeneity lowers the effective
intercept. Under an active Taylor rule, weaker inflation means a smaller real-
rate increase and a larger private-spending/output response. At an eight-quarter
ZLB episode the same logic reverses the comparison: the multisector multiplier
is 1.07 versus 1.98 in the one-sector model because muted expected inflation
delivers a smaller real-rate decline.

Sensitivity does not license a generic mechanism claim. For example, with
distortionary labor taxation the one-sector multiplier is -0.2465 and the
multisector multiplier 0.0804; with flexible prices they are 0.3363 and 0.4057.
The aggregate amplification survives, but its magnitude and transmission are
conditional on fiscal finance, nominal structure, and policy.

## Sectoral Prediction And Empirical Design

Because government demand rises proportionally in every sector, both upstream
and downstream sectors expand in the model. Upstream industries expand more
because they meet direct public demand and the increased intermediate-input
demand of customers. The correlation between the sectoral value-added
multiplier and Katz-Bonacich upstream centrality is about 0.7. Some individual
sector multipliers are negative, but the claimed cross-sectional result is an
upstreamness slope, not a universal positive response for every named sector.

The empirical exercise uses an annual 1963--2015 panel for 53 comparable
industries. It scales cumulative sector value added and aggregate government
purchases by aggregate potential output, interacts aggregate spending with
sector centrality, and instruments spending and the interaction with both the
Blanchard--Perotti innovation and Ramey news measure. At a ten-year horizon the
centrality interaction is about 1.7--1.8 across the reported controls. The source
states that first-stage statistics exceed conventional and Olea--Pflueger
thresholds.

This validates, at most, a positive relationship between centrality and the
long-horizon sector response to aggregate spending under the design. It does
not identify recipient/upstream/downstream local incidence, estimate a
procurement award shock, or determine whether price rigidity, mobility, returns,
capacity, or substitution produces BCT's downstream sign.

## Code And Replication Evidence

The final AEA page publicly exposes the final article identity, official
supplemental appendix, and replication DOI `10.3886/E147524V1`. The appendix is
durably captured and read. The corrected replication DOI and openICPSR project
route return a Cloudflare challenge in this environment. No file list, archive
size, Dynare file, empirical program, data, or README was inspected, and nothing
was executed. Package existence is verified by the AEA record; code fidelity
and feasibility remain not checked.

## Candidate-Changing Implication

BRS sharpens but does not close the fiscal candidate. The earlier question,
"which structural friction causes BCT's downstream contraction?", assumes too
quickly that BCT and a standard multisector fiscal model apply the same shock.
They do not. The defensible reordered question is:

> Why do aggregate, composition-preserving fiscal shocks generate a positive
> upstreamness gradient while granular recipient procurement produces a
> downstream contraction, and how much of this sign difference is due to direct
> treatment composition and information timing before any extra structural
> friction is required?

The smallest future discriminator, still outside the current no-build lane, is
a common-observable comparison that first holds the fiscal treatment fixed:

1. aggregate composition-preserving purchases;
2. granular recipient-only purchases under the same baseline structure;
3. the same granular treatment with award/news timing aligned; and only then
4. nested substitution, factor-mobility, nominal, returns/capacity, and markup
   margins.

If treatment composition alone flips the downstream sign, Candidate 1 becomes
a fiscal-treatment reconciliation problem rather than discovery of a missing
friction. If it does not, the mechanism ladder remains live. BRS supplies no
evidence for choosing among those branches now.

## Direct Verdict And Nonclaims

| Claimed target | Quantity actually inspected | Verdict |
| --- | --- | --- |
| aggregate multisector fiscal amplification | first-order present-value multipliers and nested source counterfactuals | supported within the calibrated model and printed sensitivity set |
| upstream sectors respond more to aggregate spending | model centrality slope and annual IV interaction | supported with long-horizon identification and source-default limits |
| BRS explains BCT's negative downstream response | different treatment, frequency, outcomes, and estimand | wrong relative to that claim |
| one named structural friction explains BCT | no common-treatment mechanism comparison | unsupported |
| executable replication is available locally | AEA package link exists but repository is blocked | not checked |

This unit does not select a research question or benchmark, authorize model
construction, validate either empirical design, establish novelty, or show that
BRS and BCT estimates should have the same sign.
