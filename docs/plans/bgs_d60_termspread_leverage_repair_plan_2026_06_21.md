# BGS D60 Term-Spread / Leverage Repair Plan

Date: 2026-06-21

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
CLOSEST_KNOWN_ANSWER_DELTA_DEBUGGING_PROTOCOL
SOURCE_FIRST_RUNTIME_SECOND_DEBUGGING
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d60_termspread_leverage_repair_2026_06_21/
```

## Objective

Run the D60 4-hour supervised debugging block as a source-backed investigation
of the remaining BGS full-surface blockers after D59. The first target is the
`mean_term_spread` plus `LEV` frontier, because D59 found source
`mean_term_spread=0.1975` to be the robust spread blocker and found active
`LEV` still failing from the best D59 base.

The overall endpoint remains final debugged BGS code plus final report/doc. D60
may produce that only if final code and final doc gates pass. Otherwise D60
must close as a phase report with exact remaining blockers and next
source-backed nodes. A D60 phase close is not overall project completion.

## Starting Evidence

| evidence | status |
| --- | --- |
| D59 best finite base | `d59f_spreadgz_termsrc46_m4cov.mod`; fixes source `mean_spread=0.5739` and source `rho_gz=0.01`, leaves `mean_term_spread` active, finite/PD pass |
| D59 repaired one-at-a-time candidate | `d59g_rhog_from_f46_m4cov.mod`; active `rho_g` finite/PD pass |
| D59 robust spread blocker | source `mean_term_spread=0.1975` gives finite modes but nonfinite Hessian under multiple companion starts |
| D59 remaining blockers | `LEV`, `phi_y`, `theta`, `lamb_cbl`, `pac` |
| D59 new cheap localization | failing D59G Hessians are often full-row/column failures: `rho_z` dominates `LEV`; `rho_i` dominates `phi_y` and `pac`; `mean_term_spread` dominates `theta`; `lamb_cbl` dominates `lamb_cbl` |

## Issue Set

| priority | issue | first evidence to inspect | legitimate first runtime move |
| --- | --- | --- | --- |
| 1 | `mean_term_spread` scale/meaning | YAML `RB = R + mean_term_spread/100`; calibration `0.1975`; prior `[gamma,0.5,0.1]`; D59 mode near `0.9504` | fixed source/prior/interior term-spread probes only if active/fixed surface is explicit |
| 2 | term-spread steady-state chain | `RB`, `QB = r_c/(RB-mat)`, `N_Y`, `D_Y`, old-bank net worth, leverage identity | source-backed calibration/projection variants that isolate this chain |
| 3 | `LEV` leverage identity | YAML leverage line 114; `N_Y`, `D_Y`; source `LEV=2.00`; prior mean `3.0`; D59 active `LEV=1.9526` with nonfinite Hessian | active/fixed `LEV` variants from D59F/D59G, with row-localized covariance checks |
| 4 | Hessian artifact row localization | D59G nonfinite rows: `rho_z`, `rho_i`, `mean_term_spread`, `lamb_cbl` | one-at-a-time freeze of the full bad Hessian row at source or D59F mode before changing equations |
| 5 | spread observable/data mapping | YAML `GZSpread = mean_spread + excessreturnkb`; no term-spread observable in `varobs` | measurement/data scale witness; no data edits |
| 6 | `phi_y` policy-rule scaling | YAML policy rule; `y_gap` scale; D59 `rho_i` full-row failure | after term/LEV and row-localization probes, test source-backed policy scaling only |
| 7 | `theta` banker survival block | banker SDF, old-bank net worth, `OM`, `NU_CBL`; D59 `mean_term_spread` row failure | source/fixed/interior survival-support variants only after source witness |
| 8 | `lamb_cbl` CBL shadow-value block | YAML line 56 and `NU_CBL`; D59 lower-bound collapse | near-bound/fixed/source variants with CBL source witness |
| 9 | `pac` portfolio-adjustment block | household portfolio equations; source `pac=1`; D59 `rho_i` full-row failure | source/fixed/support variants after row-localization |
| 10 | `rho_g` combination risk | D59G `rho_g` one-at-a-time pass | combine only after the main remaining blocker pair is repaired |
| 11 | 48-vs-54 surface accounting | exact fixed/active rows across D58-D60 | maintain variant manifest for every active/fixed surface |
| 12 | Dynare vs pydsge prior/transform equivalence | D59 prior-transform compatibility witness | record non-equivalence boundary; no pydsge truth claim |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the remaining D59 blockers be narrowed or repaired by source/code inspection of term-spread, leverage, and row-localized Hessian failures before broader optimizer branching? |
| exact baseline/comparator | D59F finite/PD base, D59G `rho_g` repaired candidate, D59G failed one-at-a-time variants, BGS YAML source witness, D59 mode/Hessian inspections. |
| primary pass criterion | PASS only if a package-local successor reaches final-code and final-doc gates. Otherwise D60 closes as a phase with exact blocker classification and next source-backed nodes. |
| veto diagnostics | source YAML/data/model edits; branch deletion; external disclosure; unbounded posterior/MCMC; blind optimizer branching without source/code rationale; final BGS truth claims before final gates; treating a phase close as overall completion. |
| explanatory diagnostics | source witness rows, node cards, package-local variant manifests/diffs, parser logs, bounded Dynare logs, mode/covariance inspections, Hessian row/column localization, finite/PD gates. |
| not concluded | no posterior validity, convergence, final BGS truth, pydsge-Dynare equivalence, shock extraction, counterfactual readiness, or QE/CBL headline claim unless final gates pass. |
| preserving artifact | D60 package with plan, source witness, node cards, variants/scripts, logs, progress ledger, gap ledger, phase result, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from D59F/D59G, not stale D56/D58 or generic BGS. |
| proxy metrics as promotion | PASS: finite/PD is a mode/covariance gate only; it cannot certify BGS truth or posterior validity. |
| missing continuation conditions | PASS: during the 4-hour block, continue while safe source-backed D60 nodes remain; close at final gates, true forbidden boundary, true PI decision boundary, or timebox. |
| unfair comparison | PASS: every runtime variant compares to D59F/D59G and names exact fixed/active row changes. |
| hidden assumptions | PASS with explicit risk: YAML is a target/code witness but not an oracle; D60 separates source-scale hypotheses from covariance-row artifact hypotheses. |
| stale context | PASS: D59 phase result supersedes D58 active ledger. |
| environment mismatch | PASS: reuses D59 bounded Dynare/preprocessor/inspection harness inside package-local copies. |
| artifact mismatch | PASS: artifacts answer the D60 question directly: source rows, active/fixed surface, runtime result, and blocker classification. |

Verdict:

```text
PASS_TO_EXECUTE_D60_AFTER_SOURCE_WITNESS_AND_NODE_CARDS_EXIST
```

## Execution Ladder

| step | task | pass/continue condition |
| --- | --- | --- |
| D60-A | Create plan, package scaffold, progress ledger, and source witness. | D59 starting evidence and D60 nonclaim boundary are visible. |
| D60-B | Create node cards for term-spread/LEV and Hessian-row localization. | every runtime candidate points to a node card or is rejected before runtime. |
| D60-C | Build package-local variants from D59F/D59G. | manifest lists source delta, active/fixed rows, exact code change, and nonclaims. |
| D60-D | Run bounded parser/Dynare diagnostics. | finite/PD pass, localized blocker, timeout, or parser failure recorded. |
| D60-E | Inspect mode/covariance artifacts and update gap ledger. | row-localized classification is explicit. |
| D60-F | Continue to next safe source-backed node if one remains. | no stop after small success or single failure. |
| D60-G | Write phase result and senior-PI readout. | closure rule A or B, without overclaiming B as overall completion. |
| D60-D1 | Continue from row-migration evidence into banker SDF / new-bank-worth singularity diagnostics. | only source-backed variants that test `OM_den = 1 - betabar*theta*asset_growth`, `N_N`, `LEV`, `theta`, `mean_term_spread`, and CBL amplification; no blind row-freeze cascade. |
| D60-E1 | If D60-D source banker-support variants fail through a repeated full `rho_z` row, test source-persistence support for the same active rows. | allowed only because D60-D active `LEV` and active `lamb_cbl` both localized to full `rho_z`; stop if failures migrate again or if active `theta` remains self-row blocked. |

## First Nodes

### D60-N01: Term-Spread / LEV Source-Scale Probe

Question: does the D59 `LEV` failure primarily reflect source-scale
incompatibility in the `RB -> QB -> N_Y/D_Y -> leverage` chain?

Allowed variants:

```text
D59F + active LEV + source/near-source/interior term-spread handling
D59F + source LEV fixed + active term-spread
D59F + active LEV + term-spread fixed at the D59F passing mode
```

Forbidden: changing equations, source YAML/data/model files, or claiming a
passing calibration probe is the BGS model.

### D60-N02: Hessian Full-Row/Column Artifact Localization

Question: do the D59G failures disappear if the full nonfinite Hessian row is
frozen at a source/D59F mode value while preserving the source-backed active
blocked dimension?

Allowed variants:

```text
active LEV + freeze rho_z at D59F mode or source calibration
active phi_y + freeze rho_i at D59F mode or source calibration
active pac + freeze rho_i at D59F mode or source calibration
active theta + freeze mean_term_spread at D59F passing mode only
active lamb_cbl + boundary/fixed lamb_cbl row-localization
```

Promotion boundary: N02 can classify a Dynare covariance artifact frontier or
nominate a better diagnostic base. It cannot certify final BGS truth.

## Closure Rule

At the end of D60, produce either:

```text
A. final code/doc candidate if final gates pass; or
B. D60 phase report with exact remaining blockers and next source-backed nodes.
```

Do not call B overall goal achieved.

## Live Continuation Patch: D60-D Banker SDF Singularity Frontier

Added after D60-N01 through D60-N03 runtime and the analytic steady-state
chain diagnostic.

Observed evidence:

| artifact | key finding |
| --- | --- |
| `run/d60_termspread_chain_diagnostic.tsv` | the source calibration is finite and not near the singularity: `OM_den ~= 0.03451`, `OM ~= 1.45`, `N_N/N_Y ~= 0.03409`. |
| `run/d60_termspread_chain_diagnostic.tsv` | the D59F passing mode is near the banker SDF frontier: `OM_den ~= 0.000109`, `OM ~= 457`, `NU_CBL ~= 1252`, `N_N/N_Y ~= 0.000567`. |
| D60-N02/N03 Hessian inspections | freezing the first bad Hessian row caused row migration, not stable repair. |
| D60 PAC diagnostics | at least one failed PAC mode crosses the singularity with negative `OM_den`, huge negative `OM`, and covariance failure. |

Revised live hypothesis:

```text
D60-D does not treat the remaining failures as isolated typos in `RB-mat` or as
a single bad Hessian row.  The active estimation bridge appears to be pulled
toward a financial-intermediary steady-state singularity where
1 - betabar*theta*asset_growth is near zero and new-bank net worth nearly
vanishes.  D60-D tests source-backed ways to distinguish a legitimate source
calibration surface from a bridge/covariance surface that is locally attracted
to this singularity.
```

Allowed D60-D moves:

| move | source-backed purpose |
| --- | --- |
| source banker-support variant | fix `mean_term_spread`, `LEV`, and `theta` at source calibration while restoring one downstream blocker only if the active row is explicitly named. |
| mode-safe banker-support variant | fix `mean_term_spread` away from the singular frontier while testing active `LEV` or active `theta`. |
| singularity report diagnostic | compute `OM_den`, `N_N/N_Y`, `asset_growth`, `NU_CBL`, and Hessian row localization for every completed mode. |
| CBL amplification diagnostic | inspect whether `lamb_cbl` and `NU_CBL` are amplifying the SDF singularity rather than acting as an independent blocker. |

Forbidden D60-D moves:

```text
source YAML/data/model edits
unbounded row-freeze cascades
blind optimizer branching without source/code rationale
posterior/MCMC
shock extraction or counterfactuals
final BGS truth claims before final code/doc gates
calling a D60 phase report overall completion
```

Continuation criterion:

```text
Continue during the authorized 4-hour D60 window while the next node tests
the singularity hypothesis against source/code evidence and bounded runtime.
Stop only at final code/doc gates, a true forbidden boundary, a PI decision
boundary, or the D60 timebox.
```

## Live Continuation Patch: D60-E Source-Persistence Support

Added after D60-D completed active `LEV`, active `theta`, and active
`lamb_cbl` source banker-support variants.

D60-D result:

| variant | active row | source banker support | result |
| --- | --- | --- | --- |
| `d60d_lev_sb` | `LEV` | source `mean_term_spread`, source `theta` | finite mode, nonfinite Hessian; full bad row `rho_z`; mode `rho_z ~= 0.999` |
| `d60d_theta_sb` | `theta` | source `mean_term_spread`, source `LEV` | finite mode, nonfinite Hessian; full bad row `theta`; mode `theta ~= 0.985` |
| `d60d_lcbl_sb` | `lamb_cbl` | source `mean_term_spread`, source `LEV`, source `theta` | finite mode, nonfinite Hessian; full bad row `rho_z`; mode `rho_z ~= 0.999`, `lamb_cbl ~= 1.914` |

Allowed D60-E moves:

| move | source-backed purpose |
| --- | --- |
| active `LEV` + source banker support + source `rho_z` | test whether the repeated `rho_z` full-row failure is removable by source persistence support without changing equations. |
| active `lamb_cbl` + source banker support + source `rho_z` | test whether CBL becomes viable once the repeated `rho_z` full-row failure is held at source. |
| active `theta` + source banker support + source `rho_z` | optional only if the first two indicate `rho_z` support helps; otherwise active `theta` remains a self-row survival-boundary blocker. |

Forbidden D60-E moves:

```text
freezing unrelated rows after a new migration
declaring row-freeze success as scientific correctness
source YAML/data/model edits
posterior/MCMC
shock extraction or counterfactuals
final BGS truth claims before final gates
```
