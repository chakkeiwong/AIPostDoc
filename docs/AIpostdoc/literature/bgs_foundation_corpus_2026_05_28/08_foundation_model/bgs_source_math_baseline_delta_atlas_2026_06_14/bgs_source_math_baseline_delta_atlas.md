# BGS Source-Math Baseline And Delta Atlas

Date: 2026-06-14

## Short Answer

Yes, this expands the original GK2013 writing. It does not replace it.

The original foundation remains GK2013: the constrained-bank mechanism, bank net worth, the
incentive constraint, spreads, and central-bank asset purchases. This report adds the two missing
surrounding layers that are needed before BGS debugging makes sense:

```text
GK2013 bank/QE foundation
-> SW/Pfeifer medium-scale macro backbone
-> ZLB/OBC method layer
-> BGS delta and ambiguity map
```

The main conclusion is simple:

```text
BGS is best read as a source-led expansion of GK2013 through SW macro equations and ZLB/OBC
solution machinery, but the paper/code record still does not identify one final model.
```

The best current debugging target remains the leading finite-family member:

```text
cand_l64a_l68a_eq8a
```

But that is only a disciplined starting point for a separate debug contract. It is not a final BGS
model and this PDF does not authorize runtime debugging.

## Why This Report Exists

The previous finite-family report was honest but still too internal. It explained that we have
eight surviving BGS candidates, but it did not teach the model stack enough for a reader to see
where those candidates came from.

This report works backward from the final research endpoint. Before debugging a candidate model,
we need a mathematical baseline:

1. What part comes from GK2013?
2. What part comes from Smets-Wouters / Pfeifer?
3. What part is the ZLB/OBC method layer?
4. What exactly does BGS add?
5. Where does the paper or code become ambiguous?

The discipline is source-led. Mathematical order, equation families, and definitions are copied or
closely reproduced from the source witnesses with attribution. Long prose is not copied.

## Layer 1: GK2013 Remains The Foundation

GK2013 supplies the economic mechanism we care about. In the accepted study-copy layer, the key
objects are:

| mechanism | source role |
| --- | --- |
| bank balance sheet | risky asset and bond holdings financed by net worth and deposits |
| incentive constraint | bankers cannot be trusted with unlimited outside funds |
| banker SDF / value of net worth | bank balance-sheet scarcity changes asset pricing |
| excess returns and spreads | risky assets and long bonds earn spreads when the constraint binds |
| central-bank purchases | LSAP/QE can relax private intermediation constraints |
| direct household holdings | households can hold assets directly but with friction/costs |

That is why GK2013 remains the base. BGS does not give us a cleaner first foundation. BGS gives us
a larger target model that embeds a GK-style banking and QE channel inside an empirical
medium-scale DSGE.

For the current package, the GK layer is inherited from the existing accepted study-copy and
substrate. The new work is not to redo GK2013, but to connect it to SW and ZLB/OBC before reading
BGS.

## Layer 2: SW/Pfeifer Supplies The Macro Backbone

BGS is not only a bank/QE model. It needs a full medium-scale DSGE macro chassis. That chassis is
closest to Smets-Wouters, with Pfeifer's Dynare `.mod` file as a concrete executable predecessor
witness.

The important equation order in the Pfeifer witness is:

```text
parameter/composite coefficients
-> flexible-price/flexible-wage economy
-> sticky price-wage economy
-> policy/shocks
-> measurement equations
```

The sticky macro block contains the familiar SW family:

| SW/Pfeifer family | source anchor | BGS echo |
| --- | --- | --- |
| marginal cost | Pfeifer `.mod` lines 254-255 | BGS YAML line 15 |
| utilization | Pfeifer `.mod` lines 256-257 | BGS YAML line 17 |
| capital services | Pfeifer `.mod` lines 260-261 | BGS YAML line 21 |
| investment Euler | Pfeifer `.mod` lines 262-263 | BGS YAML line 23 |
| capital value / return | Pfeifer `.mod` lines 264-268 | BGS YAML line 25 |
| habit consumption Euler | Pfeifer `.mod` lines 269-273 | BGS YAML lines 27-32, with household split |
| resource constraint | Pfeifer `.mod` lines 274-275 | BGS YAML line 37 |
| production | Pfeifer `.mod` lines 276-277 | BGS YAML line 39 |
| price Phillips curve | Pfeifer `.mod` lines 278-280 | BGS YAML line 41 |
| wage Phillips curve | Pfeifer `.mod` lines 281-289 | BGS YAML line 43 |
| Taylor rule | Pfeifer `.mod` lines 290-295 | BGS YAML line 139 |
| capital law | Pfeifer `.mod` lines 312-313 | BGS YAML line 45 |
| observables | Pfeifer `.mod` lines 315-329 | BGS YAML lines 146-157 |

This is the first major expansion beyond the original GK2013 writing. GK2013 tells us why QE can
matter through constrained intermediaries. SW/Pfeifer tells us where consumption, investment,
utilization, inflation, wages, output gaps, and observables live in the empirical macro model.

## What BGS Adds To SW

BGS does not merely paste SW equations. It changes the macro backbone in several places:

| SW baseline | BGS delta |
| --- | --- |
| representative household habit Euler | Ricardian and hand-to-mouth household split |
| ordinary capital-return relation | capital return must feed the bank asset-pricing block |
| Taylor rule | notional rate responds also to a credit spread |
| no banks | bank balance sheet, incentive constraint, net worth, SDF, shadow values |
| no QE | private-asset QE, government-bond QE, and central-bank liquidity |
| seven macro observables | Fed balance-sheet and spread observables |
| ordinary linear solution | ZLB/OBC nonlinear method layer |

The copy-consistency lesson is that a BGS derivation should not begin from candidate labels. It
should begin from the SW equation order and then mark where BGS changes the equation.

## Layer 3: ZLB/OBC Is A Method Layer

The ZLB/OBC layer answers a different question. It does not tell us the bank/QE economics. It tells
us how a model with a binding policy-rate constraint has to be solved or estimated.

The BGS YAML witness separates two policy-rate objects:

```text
rn = notional policy rule
r  = actual constrained policy rate
```

The notional rule is a Taylor-type rule with inflation, output gap, output-gap growth, and spread
terms. The static YAML witness declares:

```text
constrained: [r]
```

and the constraint block links `r` and `rn`. This is only a static hook. It is not a proof that any
local candidate solves the ZLB correctly.

The relevant method sources are:

| source | role |
| --- | --- |
| Guerrieri-Iacoviello 2015 | OccBin, two regimes, bind/relax logic |
| Dynare OccBin example | static syntax witness for bind/relax equations and constraints |
| Boehl-Strobel 2020 | closed-form ZLB spell representation and nonlinear inference lineage |
| Boehl 2021 | efficient closed-form OBC solution method |

For this report, the important rule is:

```text
economic constraint != solution method != empirical validation
```

Any later debug plan must keep those three objects separate.

## BGS Delta Atlas

The atlas below is the compact reader-facing version of the full sidecar
`bgs_delta_ambiguity_atlas.md`.

| BGS object | baseline source | BGS source/static witness | current status |
| --- | --- | --- | --- |
| composition | GK2013 + SW | BGS lines 208-233 and Appendix C | accepted as organizing frame |
| nonfinancial macro block | SW/Pfeifer | YAML lines 14-48 and 79-107 | usable as source-led macro layer |
| household split | SW habit Euler | YAML lines 27-32 | BGS delta; needs derivation expansion before final prose |
| direct asset holdings | GK direct holdings | YAML lines 33-35 | important for line 68 |
| bank block | GK bank/QE | YAML lines 50-68 | central BGS extension |
| CBL liquidity | no GK primitive | YAML lines 56, 133, 155 | unresolved convention/extension gap |
| QE stocks and observables | GK LSAPs + SW observables | YAML lines 131-136, 154-156 | measurement contract still needed |
| notional/actual policy rate | SW Taylor rule + OBC methods | YAML lines 138-144 | static witness only; no runtime claim |
| shock block | SW shocks | YAML lines 122-141 | source content map; no posterior claim |

## The Main Ambiguities

### Line 64: Banker SDF / Value Recursion

The line-64 issue is the largest source ambiguity.

The YAML witness supports a negative lagged deposit-rate term:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

The printed/PDF witness for BGS C.75 supports a conflicting positive-sign reading. Local TeX or
author-source evidence has not resolved the conflict.

Current status:

```text
L64-A: code/Euler negative-lag branch, leading no-run hypothesis
L64-B: printed positive-lag stress branch, retained
L64-C: unresolved source/timing hazard, not an executable ninth candidate
```

The atlas does not choose a final branch.

### Line 68: New Bankers' Asset Base

The second major ambiguity is whether new bankers enter with bank-held assets or total assets.

The source-static BGS context points toward bank-held capital and bonds:

```text
Kb, Bb
```

The YAML line uses total stocks:

```text
k(-1), b(-1)
```

This matters because BGS separately tracks household holdings, bank holdings, and QE/central-bank
holdings. If total `k,b` are used where bank-held `kb,bb` are intended, the entrant net-worth
equation changes economically.

Current status:

```text
L68-A: bank-held Kb/Bb branch, source-static favored
L68-B: total k/b YAML comparator, retained
```

### EQ8: Capital Law Factor

The capital-law branch is inherited from the SW/BGS comparison.

BGS target-side source/YAML includes the investment-shock factor:

```text
(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i
```

The SW/Pfeifer executable predecessor omits that factor:

```text
k_1*gamma^2*phiss*eps_i
```

Current status:

```text
EQ8-A: BGS source/YAML factor branch, favored for BGS target planning
EQ8-B: SW/Pfeifer no-factor comparator, retained
```

This is not a claim that the SW code is wrong. It is a branch warning for BGS reconstruction.

### CBL: Central-Bank Liquidity

CBL is a BGS-specific extension, not a GK2013 primitive. It appears in the bank equation, the
shock/process block, aggregate QE, and the observable list.

This is enough to say CBL must be preserved in the model map. It is not enough to certify the
right executable unit convention. Before runtime debugging, a later contract must state whether
CBL is a level, ratio, GDP-scaled object, or another normalized policy wedge.

### OBC/ZLB

The BGS model has a notional policy rate and an actual constrained rate. The YAML static witness
declares `r` as constrained, but this does not by itself specify a complete bind/relax semantics or
certify the nonlinear solution method.

Before runtime debugging, a later contract must say what is being tested:

```text
syntax of constrained variable
economic interpretation of actual vs notional rate
solver-specific OBC/ZLB behavior
```

### QE/YAML Authority

The YAML is a strong witness. It is not an oracle.

It is especially useful for:

```text
variable list
equation order
static target equations
observable names
calibration objects
```

But it cannot by itself settle:

```text
printed paper conflicts
source typos
economic branch truth
measurement validation
posterior or empirical claims
```

## Why The Leading Candidate Leads

The leading candidate is:

```text
cand_l64a_l68a_eq8a
```

In human language:

```text
Line 64: use the code/Euler negative-lag branch.
Line 68: use the source-static bank-held asset branch.
EQ8: use the BGS source/YAML factor branch.
```

That candidate leads because each component has the strongest current planning support. But the
support is not truth. It is the best source-led starting point for a later debug contract.

The retained alternatives are not clutter. They are protection against debugging the wrong model.

## What This Means For The Next Debug Contract

A real debug contract should not begin with:

```text
run the BGS model and see what happens
```

It should begin with a written contract:

| object | pre-run question |
| --- | --- |
| line 64 | What would make the negative-lag branch fail, and what would make the printed branch revive? |
| line 68 | What diagnostic distinguishes bank-held from total asset base? |
| EQ8 | What source/runtime evidence would justify keeping or dropping the factor? |
| CBL | What units and timing convention are being tested? |
| OBC/ZLB | Is the run testing syntax, economic constraint, or solver method? |
| QE observables | What measurement contract maps model variables to data? |

Until those questions are written, debugging risks becoming a long search through our own guesses.

## Reader-Facing Bottom Line

This package gives us a better baseline than the finite-family report alone.

The mathematical story is now:

```text
GK2013 explains the constrained-bank QE mechanism.
SW/Pfeifer supplies the medium-scale macro model in which that mechanism is embedded.
ZLB/OBC sources explain why the policy-rate constraint is a method layer, not a normal Taylor rule.
BGS adds household splits, a richer bank/QE/liquidity block, QE observables, and source/code
ambiguities.
```

The honest current state is:

```text
ready for a reader to inspect the baseline/delta map;
not ready to claim a final BGS model;
not authorized for runtime debugging inside this package.
```

## Sidecar Artifacts

The detailed audit artifacts are:

| artifact | role |
| --- | --- |
| `sw_pfeifer_baseline_layer.md` | detailed SW/Pfeifer equation-order layer |
| `zlb_obc_baseline_layer.md` | detailed ZLB/OBC method layer |
| `bgs_delta_ambiguity_atlas.md` | full delta/ambiguity table |
| `notation_consistency_matrix.md` | symbol collision and unified language matrix |
| `pre_debug_decision_table.md` | current decision table |

## Non-Claims

This PDF does not claim:

```text
final BGS model
singleton corrected BGS model
branch truth
BGS correctness
simulation validity
empirical replication
executable readiness
runtime readiness
debugging authorization
thesis progress
product capability
funding readiness
```

