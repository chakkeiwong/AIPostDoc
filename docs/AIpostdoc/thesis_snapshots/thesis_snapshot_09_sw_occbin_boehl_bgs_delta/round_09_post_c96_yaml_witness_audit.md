# Round 9 Post-C.96 YAML Full-Equation Witness Audit

Date: 2026-06-17

Plan authority:

```text
docs/plans/bgs_expanded_source_led_derivation_chapter_plan_2026_06_15.md
POST_C96_GITHUB_YAML_FULL_EQUATION_WITNESS_AUDIT
```

## Scope

This audit answers the external-boundary blocker left after the printed
Appendix C.22-C.96 row table:

```text
What full-equation material lives outside printed Appendix C.22-C.96 in the
BGS YAML witness, and how should it change the BGS delta map before any debug
contract?
```

It is source-static only. It does not edit YAML, edit `.mod` files, run
Dynare/pydsge, simulate, estimate, solve, select a branch, or claim BGS
correctness.

## Witnesses

| witness id | path | role | hash/status |
| --- | --- | --- | --- |
| `YAML-LOCAL` | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | local projectlib YAML witness | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| `YAML-OFFICIAL-DOWNLOAD` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/downloads/projectlib_qe_bgs_bgs_rnk_exo.yaml` | stored public/official download witness from earlier retrieval | same hash as `YAML-LOCAL` |

Interpretation: the local and stored public YAML witnesses are byte-identical.
That supports stable provenance for this audit. It does not make the YAML an
oracle for the paper's mathematics.

## Boundary Finding

Printed Appendix C.22-C.96 is a source equation appendix, not a complete
executable specification. The YAML adds at least four categories of
full-system material:

1. flex-price/flex-wage rows used to define the output gap and frictionless
   comparison objects;
2. helper definitions for premia, excess returns, leverage, growth rates, and
   aggregate QE;
3. implementation-facing OBC constraint and observable equations;
4. steady-state, calibration, covariance, and prior formulas.

These rows do not replace the source-led baseline derivation. They show what a
future candidate-delta contract must preserve or explain.

## Witness Family Table

| family | YAML lines | source role | relation to printed Appendix C | BGS delta / mathematical consequence | status before debug |
| --- | ---: | --- | --- | --- | --- |
| declarations and constrained variable | 7-10 | state/control list; `r` constrained | not printed as Appendix C equations | confirms constrained-rate implementation object and full variable universe | witness only |
| sticky macro rows | 14-49 | sticky-price SW/BGS macro block | mostly maps to C.52-C.68 plus C.53-C.54 | confirms C.59/EQ8 factor branch appears in YAML line 45; confirms direct-holding, return, Euler, Phillips, and Fisher rows are part of full system | mapped with existing branch nodes |
| banking rows | 50-68 | bank FOC, shadows, SDF, net worth, new-bank rows | maps to C.69-C.77 | confirms line-64 negative deposit term and line-68 total-stock comparator in YAML; preserves L64/L68 live branches | branch witness, not truth |
| fiscal and market clearing | 70-77 | government budget, long-bond return, capital/bond clearing | maps to C.78-C.83 and level rows C.47-C.51 | confirms YAML uses `kap_tau` in fiscal row and `mat` in long-bond row; purchase residual rows are full-system identities | mapped, coefficient caution |
| flex-price/flex-wage block | 79-107 | frictionless macro block for `yf`, `rrf`, `y_gap` | post-C.96/full-system material, not in printed Appendix C row table | output gap is not primitive; it requires a parallel flexible system with `wf, lf, keff_f, qf, kf, cf, rrf` and same capital-law shock factor | add to PDF; blocks hand-authored Appendix-C-only model |
| helper premia, leverage, growth, aggregate QE | 109-120 and 135-136 | derived definitions | partially mentioned by paper's post-C.96 pointer, not printed as numbered C rows | creates observables/diagnostics: loan spread, bond spread, capital-vs-bond excess return, leverage, growth rates, aggregate QE | add to PDF; measurement/helper boundary |
| shock and QE/policy rows | 122-141 | shock processes and notional/QE rules | maps to C.86-C.96 and policy rows C.39-C.43 | confirms notional rule `rn`, actual constrained variable `r`, endogenous QE response to `r-rn`, and QE AR(2) roots | mapped; keep OBC boundary |
| constraint | 143-144 | OBC implementation row `r = rn` before constraint handling | not a printed mathematical max row by itself | actual-rate equality is an implementation-facing constraint surface; the max/lower-bound logic needs OBC solver semantics | add to PDF; not enough by itself |
| observables | 146-157 | data measurement equations | post-C.96/full-system material | GDP/consumption/investment/wage use growth helpers; FFR adds steady nominal constant; QE/CBL use policy states; GZ spread uses `excessreturnkb` | add to PDF; data boundary |
| steady-state/parafunc formulas | 159-218 | normalization and steady-state algebra | post-C.96/full-system material | defines `R`, `RB`, `RK`, `QB`, holding shares, net worth, bank value coefficients, liquidity shadow value, QE root mappings | add to PDF; derivation source but not proof |
| parameters, covariances, priors | 220-376 | calibration/estimation choices | outside derivation appendix | fixes numerical priors and shock scales; cannot certify equation correctness | sidecar only unless estimation chapter |

## Delta Consequences

### 1. The output gap is a full-system construct

Printed C.39 uses an output-gap object, but the YAML computes it as:

```text
y_gap = y - yf
```

with `yf` generated by the frictionless block. A candidate model that copies
only sticky C.22-C.96 rows but omits the flex block cannot define the policy
rule's output-gap term in the YAML sense.

### 2. YAML helper rows are not harmless names

The observable `GZSpread` depends on `excessreturnkb`, which the YAML defines
as the expected capital return less the expected bond return. Leverage is also
a derived row:

```text
LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb)
```

These are not extra economic primitives, but they are required witnesses for
measurement and diagnostics.

### 3. The OBC boundary is implementation-facing

YAML line 144 writes `r = rn` under `constraint`. The printed source uses a
lower-bound/max relation and the derivation chapter explains OccBin/Boehl
selector logic. Therefore the YAML constraint row is not, by itself, the
mathematical ZLB solution. It is an implementation surface that must be read
through the OBC method layer.

### 4. Observables are outside the printed derivation rows

The YAML observables create a measurement bridge for growth rates, interest
rates, central-bank purchases, liquidity, and GZ spread. These equations are
essential for empirical replication but should not be folded back into the
structural derivation as if they were primitive equilibrium conditions.

### 5. Steady-state formulas expose branch pressure points

The parafunc block defines:

```text
N_Y, D_Y, N_O, N_N, omega, OM, NU_N, NU_B, NU_K, LAMB_K, lamb_b, MU, NU_CBL
```

This is highly useful for future branch-debug contracts. It also reinforces
that line-64/line-68 and liquidity-shadow issues cannot be resolved from
printed Appendix C alone. The formulas are source/code witnesses, not a proof
that a particular branch is the unique correct paper model.

## Updated Blocker Status

| blocker | before Round 9 | after Round 9 |
| --- | --- | --- |
| `STUCK-APPENDIX-C-TO-YAML-BOUNDARY` | boundary known but not classified | narrowed: YAML-only/full-system families are classified |
| `POST_C96_GITHUB_YAML_FULL_EQUATION_WITNESS_AUDIT` | open | completed for static YAML family map; no runtime or correctness claim |
| output-gap/flex-system witness | implicit | explicit: flex block required for full candidate contract |
| observables/data witness | implicit | explicit: observables are measurement equations outside structural Appendix C |
| steady-state witness | implicit | explicit: parafunc formulas are future branch-debug witnesses |

## Required TeX Patch

The PDF should gain a compact source-facing section after the existing
Appendix-C/YAML boundary paragraph. It should explain:

1. the printed Appendix C subset relation;
2. the flex block and output-gap construction;
3. helper premia/leverage/growth/aggregate-QE rows;
4. OBC constraint versus mathematical lower-bound solution;
5. observables and steady-state/parafunc formulas as necessary full-system
   witnesses but not derivation proof.

## Non-Claims

```text
NO_YAML_EDIT
NO_MOD_EDIT
NO_RUNTIME
NO_DYNARE_OR_PYDSGE_RUN
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```
