# PI Technical Reading: Cox--Mueller--Pasten--Schoenle--Weber, *Big G*

Date: 2026-07-18

Status: `L4_DEEPENING_TECHNICAL_READ_COMPLETE_THREE_LAYER_SOURCE_CONTRACT_FINAL_MAIN_TEXT_CLOSED_STATIC_CODE_ONLY_NO_BUILD`

## Question For This Unit

Does *Big G* supply the missing public-demand congestion or capacity mechanism
for Candidate 1, or does it materially change the comparator ladder for the
downstream contraction documented by Barattieri--Cacciatore--Traum (BCT)?

## Direct Verdict

The stale capacity interpretation is wrong relative to the model that was
actually inspected. *Big G* has linear sectoral production, continuously
adjusting labor, no physical-capacity state, no decreasing returns, and no
input-output network. Its mechanism is government-spending composition across
sectors with different Calvo rigidity, segmented sectoral labor markets, and a
monetary-policy response.

The paper therefore removes a false capacity branch and adds a serious
nominal-composition comparator. It cannot explain BCT's directional downstream-
customer contraction because it contains no supplier/customer links or
downstream outcome. Moreover, the final package's baseline-versus-symmetric
comparison changes sector size, spending composition, and both Calvo
parameters at once, while no common-labor-market comparator is supplied.
Neither nominal rigidity nor labor segmentation is uniquely identified by that
counterfactual.

## Evidence Contract And Source Lineage

| Evidence layer | What it supports | What it cannot support |
| --- | --- | --- |
| 2024 JPE record, DOI `10.1086/730426` | final identity, publication details, and abstract-level final facts | exact final equations or uninspected final-main-text wording |
| 2024 Harvard Dataverse, DOI `10.7910/DVN/8RCMZP` | final implementation, parameter overrides, code structure, file/output evidence | a reproduced result, since nothing was executed |
| 2020 NBER W27034 and Cleveland Fed WP 20-15 | model derivations, Propositions 1--3, full appendix, and the 2020 empirical specification | automatic attribution of draft facts, calibration, or prose to the 2024 final article |

The final article was closed. A 5.5 KB response obtained from the JPE PDF route
was not a lawful article PDF and was not used. The source layers are kept
separate throughout this note.

## The Final Five Facts Are Not The 2020 Five Facts

The 2020 manuscript describes government spending as granular, sectorally
biased, composed mostly of short-duration contracts by count, driven largely
by idiosyncratic sectoral variation, and concentrated in sticky-price sectors.
The 2024 final abstract instead emphasizes that federal purchases:

1. are volatile and dominate short-run government-spending variation;
2. have granular origins;
3. are subject to procurement and bidding;
4. are concentrated in long-term contracts; and
5. are biased toward sticky-price sectors.

This is a material version delta, not editorial relabeling. Exact final-main-
text definitions and revised empirical tables remain `not checked` because the
final article was closed.

### Why "short contracts" and "long-term purchases" need not conflict

The official `pooled_duration_ecdfs.pdf` reports both an unweighted contract-
duration distribution and an obligation-dollar-weighted distribution. Visual
inspection shows that contracts are mostly short by count, whereas the dollars
are much more concentrated in long-lived contracts. Thus the two statements
refer to different weighting objects.

Do not conflate contract count duration, obligation-weighted duration, firm
tenure, persistence of spending, or Calvo price duration. They answer different
questions.

### Bidding and procurement evidence

The final official output reports the following competition categories:

| Category | Share by count | Share by obligation value | Median offers |
| --- | ---: | ---: | ---: |
| Fully competed | 0.67 | 0.56 | 3 |
| Partially competed | 0.08 | 0.11 | 3 |
| Not competed | 0.24 | 0.33 | 1 |

These describe procurement institutions. They do not establish surprise,
first information, structural-news exclusion, or production capacity.

## Sticky Prices Are Not Fixed-Price Procurement Contracts

The inspected sources use two distinct objects:

- sectoral Calvo parameters are calibrated from confidential BLS PPI price-
  change frequencies;
- procurement fixed-price categories allocate contractual cost risk.

A fixed-price procurement contract is not a Calvo non-adjustment probability.
The 2020 paper uses contract categories as supporting institutional intuition,
but the final `.mod` implementation still uses BLS frequency evidence. The
official `calvo_graph_bls_ALL.pdf` visually confirms that high government-
spending shares are concentrated in sectors with relatively low measured price-
adjustment frequencies. This is evidence for composition by measured rigidity,
not equivalence of the two price concepts.

## Analytical Model In The 2020 Technical Source

### Primitives and timing

There are two sectoral consumption goods and sector-specific government
purchases. A representative household chooses private consumption, sectoral
labor, and bonds. Labor disutility is sector specific, producing segmented
sectoral labor markets. Each differentiated firm has linear technology

```text
Y_jkt = L_jkt.
```

Demand satisfies `Y_kt = C_kt + G_kt`. Sector `k` has Calvo non-adjustment
probability `alpha_k`; monetary policy responds to an inflation aggregate.
Government purchases follow sector-specific exogenous processes. There is no
capital, utilization, backlog, delivery constraint, supplier relation, or
intermediate-input block.

After log linearization, the source's market-clearing and Phillips-curve blocks
map public-demand composition into sectoral output, marginal cost, inflation,
and the terms of trade. The relevant transmission is:

```text
sector-specific public demand
-> sectoral labor demand and marginal cost
-> relative wages/prices under segmented labor and heterogeneous Calvo rigidity
-> monetary-policy response and private-consumption crowd-out
-> aggregate output multiplier.
```

### Propositions 1--3

Under flexible prices in sector 1 (`alpha_1 = 0`) and producer-price-inflation
targeting, the 2020 source derives:

- **Proposition 1, equation (34):** the terms of trade depend on their lag and
  positively/negatively on spending in the two respective sectors. The exact
  coefficients are nonnegative conditional on the stated assumptions.
- **Proposition 2, equation (35):** spending in either sector crowds out private
  consumption; under the source's composition condition the crowd-out is
  stronger for the more flexible-price sector.
- **Proposition 3, equations (36)--(37):** the impact output multiplier equals
  the direct spending effect minus the induced private-consumption crowd-out.
  The sector-1 multiplier can be negative; the sector-2 multiplier is bounded
  between zero and one under those assumptions.

These are conditional analytical statements, not universal facts about fiscal
spending. They rely on the particular inflation target, price-flexibility case,
segmented labor supply, linear production, and preference/composition setup.
They do not derive customer contraction through an input network.

## Alignment To The Final Official Model Files

The final official `modelG.mod` preserves the analytical model's core objects:

- two sectoral market-clearing equations;
- two Calvo Phillips curves;
- a terms-of-trade accumulation equation;
- a consumption Euler equation;
- aggregate and consumer-price inflation measures;
- a Taylor-rule block;
- two persistent sectoral purchase innovations.

The code confirms linear/constant-returns production by construction. Output is
the labor/marginal-cost object inside the Phillips curves; there is no capacity
or network state.

The December 2023 driver overrides the `.mod` defaults with:

| Choice | Final baseline value | Status and risk |
| --- | ---: | --- |
| monthly discount factor | `beta = 0.997` | inherited model choice |
| inverse Frisch elasticity | `varphi = 4` | external calibration |
| Taylor inflation coefficient | `phi_pi = 1.5` | conventional baseline |
| government share | `gy = 0.187` | data calibration |
| sector purchase persistence | `rho_g1 = 0.65`, `rho_g2 = 0.73` | final data calibration |
| shock scales | `std1 = 13.5`, `std2 = 13.1` | final scaling choice |
| Calvo probabilities | `alpha1 = 0.78`, `alpha2 = 0.89` | BLS frequency mapping |
| public spending share in sector 1 | `gamma = 0.24` | final composition calibration |
| sector-1 value-added share | `n = 0.65` | final size calibration |

These differ materially from the inspected 2020 calibration, which used about
`gamma = 0.31`, `n = 0.84`, persistence near `0.3`, and Calvo values `0.78`
and `0.90`. Quantitative draft results must not be silently carried into the
final version.

### The symmetric comparison is bundled

`MAIN_generateIRFs.m` defines the final symmetric arm by setting:

```text
gamma = 0.5,
n = 0.5,
alpha1 = alpha2 = 0.5 * 0.78 + 0.5 * 0.89.
```

It simultaneously changes public-demand composition, sector size, and both
price-rigidity parameters. It is therefore wrong relative to a claim that this
run alone isolates heterogeneous price rigidity. A valid decomposition would
hold the other primitives fixed and change one margin at a time.

The baseline also assumes segmented sectoral labor markets, but the captured
package exposes no common-labor-market comparison. The model can show that the
bundled nominal-composition structure generates different multipliers; it does
not identify how much comes from labor segmentation versus relative price
rigidity or spending composition.

### Hand-to-mouth extension

The official HTM extension sets a steady-state hand-to-mouth share of `0.2` and
adds its own fiscal/tax dynamics. It is a robustness/model extension. It is not
evidence that nominal composition is the unique baseline mechanism, nor does it
add a capacity or network block.

## Final VAR: Computed Quantity And Identification Limit

The official `VAR.do` uses monthly data after 2001 through 2019, twelve lags,
month controls, and the recursive ordering

```text
PCE inflation, oil price, real GDP, 2-year rate,
flexible-sector purchases, sticky-sector purchases.
```

Sticky sectors are NAICS `32, 56, 54, 33`; flexible sectors are `11, 21, 22,
23, 31, 42, 44, 45, 48, 49, 51, 52, 61, 62, 72, 71, 81`. The sticky-purchase
innovation is ordered last.

The quantity actually computed is a Cholesky innovation to monthly sector-
group purchases conditional on the preceding variables and lags. It is not an
identified structural procurement-news shock. The output and inflation IRFs
therefore cannot independently validate the structural model, the timing of
first information, or any capacity mechanism.

## Replication And Reconstruction State

The official Dataverse contains 154 files and about 1.276 GB. Only the metadata,
inventory, selected discriminating scripts/data, and two output figures were
captured. Nothing was executed.

The README says the empirical base is about 30 GB of 2001--2019 federal
transactions and requires a user-built PostgreSQL database. The package
provides intermediate datasets but not a directly runnable raw-data start; it
also leaves `[INSERT URL FOR SITE HERE]` unresolved. Other dependencies include
R, Stata, MATLAB, Dynare 5.4, a FRED API key, external monthly GDP/shadow-rate
files, and Ramey--Zubairy code. This is a reconstructable final package with a
material raw-data setup boundary, not a verified one-command replication.

## Consequence For Candidate 1

*Big G* makes nominal composition a mandatory first-line comparator before
capacity is added. It does not resolve BCT's directional downstream response:

- it has no IO network, recipients, upstream suppliers, or downstream customers;
- it has no supplier-price index or customer outcome;
- it has no capacity, congestion, decreasing-returns, or input-substitution state;
- the final symmetric arm bundles three primitives;
- sectoral labor segmentation is not separately switched off.

The surviving research question should therefore preserve a common-treatment
discriminator over composition, relative prices, wages, quantities, timing, and
labor mobility. Capacity remains a residual candidate only if simpler
composition/nominal/mobility arms fail the joint BCT response vector.

## Decision Table

| Decision field | Status |
| --- | --- |
| Candidate-level decision | Include as a Candidate 1 nominal-composition comparator; remove from the capacity/congestion branch |
| Primary criterion | Passed: the unit materially changes the comparator ladder and corrects a false mechanism label |
| Veto diagnostics | Capacity interpretation rejected; clean price-rigidity attribution vetoed by bundled symmetric arm; unique labor-segmentation attribution vetoed by missing comparator; structural-news interpretation vetoed for the recursive VAR |
| Main uncertainty | Exact final-main-text equations and empirical revisions are closed; code was inspected but not executed |
| Next justified action | Revise Rank 1 to test public-demand composition and relative nominal rigidity before capacity, while retaining common-treatment price--wage--quantity and labor-mobility discrimination |
| What is not concluded | No capacity mechanism, unique nominal-rigidity mechanism, unique labor-segmentation contribution, structural procurement-news shock, BCT explanation, runtime reproduction, or benchmark choice |

## Research-Integrity Ledgers

- **Engineering correctness:** official files and hashes are durable; static
  paths and parameters were inspected; runtime is `not checked`.
- **Numerical validity:** no model, VAR, or data pipeline was run; all reported
  magnitudes are source/package evidence.
- **Scientific interpretation:** composition and relative nominal rigidity are
  serious competitors for aggregate multiplier heterogeneity; their ability to
  reproduce BCT's directional network response remains untested.

Strongest alternative explanation: the final main text may contain additional
one-at-a-time counterfactuals not exposed by the captured drivers. That would
weaken the bundled-counterfactual criticism for the paper as a whole but would
not create an IO/capacity mechanism or make the captured symmetric driver a
clean decomposition. Access to the final text or an official decomposition
script would overturn that narrower uncertainty.

## Canonical Integration Record

- Canonical PDF: 105 pages.
- TeX SHA-256:
  `33f32bd2a4274023bb05678553024a82f534b98590940b4a29a63b2b14825833`.
- PDF SHA-256:
  `2658857c44edb083d93791a0a9a078dd0a23039436152f8ad6e67022c9a91334`.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error` passed.
- Final log scan found no warning, error, overfull/underfull box, undefined
  citation, or duplicate-reference match.
- Rendered pages 1, 50--52, 93--94, and 103 were visually inspected. The first
  compile exposed and the final TeX repaired a front-matter overflow; the final
  pages have no clipping, equation loss, broken table, footer collision, or
  bibliography overflow.
