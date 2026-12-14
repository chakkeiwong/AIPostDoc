# Monetary Empirical Comparators: PI Technical Reading

Date: 2026-07-18

Status: `SUBPASS_COMPLETE_FIVE_NEW_SOURCES_READ_NO_COMMON_FULL_VECTOR_FOUND`

## Why These Sources Were Activated

The manual monetary pilot proposed an empirical object that would put industry
prices, quantities, labor, investment, nominal rigidity, and production-network
exposure behind one identified monetary disturbance. The completed L4 decision
packet instead recommends a fiscal-procurement question. This note asks whether
the monetary object is coherent enough to displace that recommendation.

The primary criterion is not whether monetary heterogeneity or network effects
exist. It is whether the inspected literature supplies a defensible common tuple
for the shock, information set, unit, outcome vector, frequency, sample, and
mechanism comparison. A source-specific result cannot fill a different source's
missing cell merely because both use the word "industry."

## Source And Version Boundary

| Source | Technically inspected version | Local SHA-256 | Later identity boundary |
| --- | --- | --- | --- |
| Dedola--Lippi | 2000 working paper, 44 pages | `b8464373...74967` | 2005 *European Economic Review* article not technically compared |
| Peersman--Smets | 2002 ECB Working Paper 165, 38 pages | `dfd23bd5...e0f67` | 2005 *Economic Journal* article not technically compared |
| Boivin--Giannoni--Mihov | 2007 NBER Working Paper 12824, 58 pages | `a38fe82b...1bce0` | 2009 *AER* article not technically compared |
| Ghassibe | 2017 Oxford MPhil thesis precursor, 71 pages | `20696fcc...a078` | 2021 *JME* DOI verified; final article not technically inspected |
| Ozdagli--Weber | 2017 NBER Working Paper 23424, 63 pages | `4ce263a3...b0b` | 2025 online/2026 print *RFS* identity verified; final article not technically inspected |

The version limit matters. Detailed equations, samples, estimates, and caveats
below belong to the locally inspected versions. The later publication records
establish identity, not an unchanged final specification.

## The Estimand Matrix

| Source | Shock and information set | Unit and sample | Outcome actually observed | What it establishes | Why it cannot fill the full vector |
| --- | --- | --- | --- | --- | --- |
| Dedola--Lippi | recursively identified country VAR innovation; monthly 1975--1997 | 21 manufacturing industries in five OECD countries | industrial production index | broad, partly cross-country-robust output heterogeneity; durability, investment intensity, size, leverage, and interest burden correlate with response ranks | no industry prices, labor, wages, or investment; old recursive shock; characteristics do not identify structural contributions |
| Peersman--Smets | contribution of identified euro-area VAR monetary shocks to the short rate | 11 manufacturing industries in seven euro-area countries; quarterly 1980--1998 | production growth in recession and boom states | durable output is much more responsive; recession effects are stronger on average; balance-sheet and firm-size variables partly explain state dependence | production only; VAR and regime classification are model dependent; some finance results weaken under alternative cycle classifications |
| Boivin--Giannoni--Mihov | recursive FAVAR innovation using a large contemporaneous information set | monthly U.S. data, 1976:1--2005:6; 190 matched PCE price/real-consumption pairs and 154 long PPI series | paired price and quantity for PCE categories; producer price only for PPI categories | sector-specific shocks dominate disaggregated inflation variance; common and monetary shocks move prices sluggishly; PCE price and quantity responses can be compared | PCE categories are consumption objects, PPI categories are producer-price objects, and neither is automatically a BEA production industry; the FAVAR shock remains recursively identified |
| Ghassibe | baseline Romer--Romer series; recursive SVAR and monthly high-frequency surprise alternatives | 231 detailed or 58 summary BEA-bridged PCE sectors; chiefly 1987:1--2007:12 | real final PCE by sector | model-guided evidence that network-weighted sectoral consumption dynamics matter and arrive with a delay | final consumption is not gross output/value added; bridge and IO matrices are largely fixed; no labor, wage, or investment outcome; the full-minus-restricted decomposition and timing exclusions carry mechanism content |
| Ozdagli--Weber | federal-funds-futures surprise in a 30-minute FOMC event window | U.S. listed firms aggregated to industries; baseline 1994--2004 | impact stock return; later quarterly sales and operating-income changes | high-frequency industry incidence and a large spatial-network component; pseudo-network and event robustness reject a purely mechanical reading; fundamentals supply a real-side check | impact object is market valuation; later fundamentals are not prices, production, labor, wages, or investment; spatial decomposition is specification- and model-dependent |

Ottonello--Winberry (2020), already read in the corpus, supplies the strongest
firm-investment comparator: a 15-minutes-before/45-minutes-after futures surprise
and within-firm financial-position interactions. Its broad-sector-by-quarter
fixed effects deliberately absorb industry incidence. Its public-firm investment
result therefore cannot be appended to an industry response vector.

## What The Older Industry Evidence Establishes

Dedola--Lippi append each industry's production index to a country VAR and report
the response 24 months after the shock, the maximum response between 12 and 36
months, and the average response from 18 to 24 months. Relative industry rankings
are more stable than absolute response magnitudes across alternative VAR
specifications. The paper explicitly notes that its data do not permit the desired
comparison of industry pricing behavior. Its characteristic regressions support
descriptive channel hypotheses: durable and investment-intensive industries and
industries with smaller or more financially constrained firms respond more. They
do not decompose a causal industry response into interest-rate and credit shares.

Peersman--Smets estimate quarterly industry-output growth interactions with a
common euro-area policy component and smoothed recession probabilities. The
reported response of durable producers is about three times that of nondurable
producers. The average response is more contractionary in recessions, although
20 of the 74 available country-industry observations do not have a larger
recession response. Firm size and balance-sheet indicators partly explain the
asymmetry, but several results are sensitive to the business-cycle classifier.

These papers establish that production-side heterogeneity is a serious empirical
target. They do not provide a modern monetary shock, paired prices, or a common
labor/investment vector. Relabeling their recursive innovations as modern causal
shocks would be wrong relative to the stated identification target.

## What The Data-Rich Price Evidence Repairs

Boivin--Giannoni--Mihov estimate a factor-augmented VAR. The large information
set reduces the small-VAR price puzzle and lets a common shock be propagated to
hundreds of disaggregated series. In the inspected working paper, only about 15
percent of disaggregated inflation variance is attributed to common macro factors
on average: about 17 percent for PCE prices and 13 percent for producer prices.
Sector-specific shocks move prices quickly; common and monetary shocks move them
slowly. Among the paired PCE objects, categories whose prices fall more after a
monetary contraction tend to have smaller quantity declines. Producer-price
dispersion is associated with market power and idiosyncratic-shock properties.

The repair is real but bounded. FAVAR conditioning improves on a small recursive
VAR; it does not become an external instrument. PCE categories pair prices with
real consumption, whereas the PPI panel supplies prices without the same matched
production quantities. Splicing PCE quantities to PPI prices would change the
unit and expenditure concept.

## What The Two Network Neighbors Add

### Ghassibe: a consumption-network object

The inspected precursor constructs monthly real PCE for 231 detailed sectors
from 1987:1 to 2015:12 and 58 summary sectors from 1976:1 to 2015:12, using PCE
Bridge Tables to map NIPA categories to IO accounts. The detailed bridge is
available only for 2007 and is held fixed over the sample. Sectors with little
final consumption are removed from the IO matrix and the remaining rows are
renormalized. The empirical universe therefore tilts toward final-consumption
sectors and is not the full production network.

The source estimates sector-specific dynamic equations of the form

```text
Delta c_(k,t) = own lags + monetary-shock lags
                + lags of sum_r omega_(k,r) Delta c_(r,t) + error_(k,t).
```

Contemporaneous network effects are excluded to avoid simultaneity, and the
shock is also excluded on impact in the baseline timing. A full response is
compared with a response that sets the estimated network-lag coefficients to
zero. In the precursor, the difference accounts for about 33 percent of the
peak aggregate consumption fall under the Romer--Romer series, with a delay of
about 18 months; alternative shock series give roughly 20--45 percent. The
source cannot construct confidence bands for the aggregated decompositions.
Its own model cannot explain all positive sectoral responses to a tightening.

The paper therefore occupies much of the monetary-network-consumption question,
but it does not identify a production-industry price--wage--quantity--investment
vector. Its decomposition is a model-guided empirical counterfactual, not a
nonparametric share of causal transmission.

### Ozdagli--Weber: a high-frequency valuation-network object

The inspected working paper defines the policy surprise from the change in the
current-month federal-funds-futures implied rate around FOMC press releases,
scaled for the fraction of the month remaining. It studies 30-minute industry
stock returns and estimates a spatial autoregression in which an industry's
return depends on the surprise and an IO-weighted average of other industry
returns. The inverse spatial system is decomposed into direct and higher-order
effects.

The working paper reports large indirect shares across IO vintages, event types,
industry- and market-adjusted returns, and a pseudo-network placebo. It also
aggregates surprises to quarters and finds network patterns in later sales and
operating income. Those exercises make a pure risk-premium or mechanically dense
matrix story less persuasive. They do not make the impact stock return a real
industry quantity, and they do not identify whether nominal rigidity, demand
propagation, or another common response generates every spatial coefficient.

## Why The Sources Cannot Be Spliced

Four equalities would be required and none is established:

1. **Shock equality.** A recursively identified VAR/FAVAR innovation, a
   Greenbook-based narrative residual, and an intraday futures surprise condition
   on different information and need not represent the same policy experiment.
2. **Unit equality.** Manufacturing industries, BEA IO industries, PCE
   categories, PPI commodities, and Compustat firms are different statistical
   populations.
3. **Outcome equality.** Industrial production, real PCE, producer prices,
   consumer prices, stock returns, sales, operating income, and capital formation
   are not interchangeable measures of an industry response.
4. **Mechanism equality.** Durability, price rigidity, balance-sheet condition,
   network exposure, market power, and labor mobility covary with industry
   composition. Cross-sectional coefficients in separate samples cannot be added
   into a structural decomposition.

The resulting missing object is not a clerical concordance. Building a
concordance would force choices about producer versus consumer units, aggregation,
vintage, weights, and sample that change the estimand. Those are L5 scientific
design choices and remain outside this no-build subpass.

## Scientific Verdict

The full monetary candidate fails its primary retention criterion. No inspected
source, and no defensible union of inspected sources, supplies one modern common
shock with aligned industry prices, production, labor or wages, investment, and
network/rigidity/real-margin measurements. The three-way identified DSGE
decomposition is therefore unsupported.

Monetary heterogeneity itself is not rejected. The evidence supports three
separate programs:

- a consumption-category price--quantity program, already substantially
  occupied by Boivin--Giannoni--Mihov and Ghassibe;
- a high-frequency network-incidence program in stock returns and cash-flow
  fundamentals, already substantially occupied by Ozdagli--Weber; and
- a firm-investment/financial-position program, occupied by
  Ottonello--Winberry.

The remaining empirical opening is narrower: whether a modern monetary shock can
produce a matched **production-industry real-activity vector** (initially output
and employment, not the full list) whose heterogeneity is evaluated against one
predeclared mechanism exposure at a time. Even that opening requires a later
data-feasibility and novelty check before it can become a project.

Relative to the completed L4 fiscal packet, the decision is:

`NARROW_AND_DEFER_MONETARY_BRANCH_FISCAL_RECOMMENDATION_REMAINS_INCUMBENT`.

This is candidate rejection, not research-direction rejection. It says the
full proposed monetary vector is not coherent under present evidence. It does
not say monetary policy has no heterogeneous industry effects or that network
propagation is unimportant.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Narrow and defer monetary branch | failed: no common shock-unit-outcome-mechanism tuple | full-vector retention veto fired; no source invalidity | final-version deltas and feasibility of a modern production-industry activity panel | keep fiscal L4 recommendation; revisit monetary branch only as a separate, bounded data-feasibility question | no benchmark choice, novelty claim, causal mechanism ranking, data readiness, or model readiness |

## Non-Execution Boundary

No source code, data, VAR/FAVAR, event study, spatial regression, local
projection, concordance, panel, calibration, or DSGE model was executed or
constructed. All numerical statements are source-reported results from the
specified local versions. Retrieval, text extraction, and technical reading do
not replicate them.
