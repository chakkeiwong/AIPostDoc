# BGS D59 Source/Code Alignment Repair Plan

Date: 2026-06-21

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
CLOSEST_KNOWN_ANSWER_DELTA_DEBUGGING_PROTOCOL
SOURCE_FIRST_RUNTIME_SECOND_DEBUGGING
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d59_source_code_alignment_repair_2026_06_21/
```

## Objective

Run the authorized 4-hour D59 phase as source/code alignment repair and narrowly
justified runtime debugging for the six D58-blocked dimensions:

```text
phi_y, LEV, rho_g, theta, lamb_cbl, pac
```

The overall endpoint remains final debugged BGS code plus a final report/doc.
D59 may produce that only if final code and final doc gates pass. If D59
instead produces a resolved-or-blocked phase report, that is only a phase close.
It must not be reported as overall project completion.

## Working Backward From Final Gates

Final-code gate:

```text
runnable package-local Dynare or pydsge/Dynare matching code
finite/PD mode/covariance or clearly justified alternative gate
bounded mechanics diagnostic
parameter/observable/data mapping documented
exact remaining nonclaims stated
```

Final-doc gate:

```text
senior-PI-readable report
current best code artifact paths
source/code delta reasoning for each repaired or blocked dimension
table of remaining blockers, if any
no governance-only or artifact-count-only progress claims
```

D59 therefore cannot begin with another optimizer branch. It must first build
source/code hypothesis nodes for the six blocked dimensions and only then run
bounded package-local diagnostics for nodes with source/code rationale.

## Starting Evidence

| evidence | status |
| --- | --- |
| D58 full 54-parameter surface | blocked |
| fit-best reduced bridge | `d58k_w48_lcbl_low_pac050_m4cov`, finite/PD and MH40 pass, fixes `lamb_cbl=0.1000000047150561`, `pac=0.50` |
| source-`pac` reduced bridge | `d58m_w48_pac_source1_m4cov`, finite/PD and MH40 pass, fixes `lamb_cbl=0.1000000047150561`, `pac=1.0` |
| D58-M/N continuation | exhausted safe source-calibration and source-`pac` active retests |
| active restorations still failing | `phi_y`, `LEV`, `rho_g`, `theta`, `lamb_cbl`, `pac` |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can any of the six D58-blocked dimensions be repaired or decisively classified by inspecting source paper/code/YAML/mod semantics first, then testing only source-backed package-local variants? |
| exact baseline/comparator | D58 fit-best bridge `d58k_w48_lcbl_low_pac050_m4cov`; D58 source-`pac` bridge `d58m_w48_pac_source1_m4cov`; D58 one-at-a-time active restoration failures; BGS YAML source witness `03_code_and_replication_sources/bgs_rnk_exo.yaml`; package-local D58 Dynare bridge equations. |
| primary pass criterion | PASS only if a source/code-backed package-local successor reaches final-code and final-doc gates. Otherwise D59 closes as resolved-or-blocked with exact remaining blockers and next source-backed nodes. |
| veto diagnostics | source YAML/data/model edits; branch deletion; external disclosure; unbounded posterior/MCMC; blind optimizer branching without source/code rationale; final BGS truth claims before final gates; treating a phase report as overall goal completion. |
| explanatory diagnostics | source witness rows, node cards, package-local variant manifests/diffs, parser logs, bounded Dynare logs, mode/covariance inspections, Hessian localization, tiny mechanics checks only after finite/PD. |
| not concluded | no posterior validity, convergence, final BGS truth, pydsge-Dynare equivalence, shock extraction, counterfactual readiness, or QE/CBL headline claim unless final gates pass. |
| preserving artifact | D59 package with plan, work order, source witnesses, node cards, variants/scripts, logs, inspections, gap ledger, phase result, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from D58 dual reduced bridges and D58 exact six-parameter blocker map, not stale D56 or a generic BGS model. |
| proxy metrics as promotion | PASS: finite/PD and MH40 are diagnostic gates; they do not certify posterior validity or BGS truth. |
| missing stop/continuation conditions | PASS: continue during the timebox while safe source-backed nodes remain; close only at final gates, true forbidden boundary, true PI decision boundary, or timebox. |
| unfair comparison | PASS: each variant is compared to the relevant D58 bridge and to the source/YAML/code node that justified it. |
| hidden assumptions | PASS with explicit risk: source YAML is a target/code witness but not an oracle; every node records ambiguity and nonclaims. |
| stale context | PASS: D58-M/N continuation is the active starting evidence and supersedes the premature D58-L close. |
| environment mismatch | PASS: runtime commands use existing D58 Dynare/preprocessor/Octave harness inside package-local copies. |
| artifact mismatch | PASS: required artifacts directly answer final-code/final-doc gates: source delta, current best code path, finite/PD or blocker evidence, and readable report. |

Verdict:

```text
PASS_TO_EXECUTE_D59_AFTER_SOURCE_WITNESS_AND_NODE_CARDS_EXIST
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| use D58K and D58M as bridge baselines | D58 close result | both are finite/PD reduced surfaces with MH40 mechanics | reduced bridges omit/fix material dimensions and may hide interactions | every variant states which bridge it starts from and preserves nonclaims | baseline |
| treat BGS YAML as source/code witness, not oracle | BGS repo readme and prior branch work | YAML is official/replication-adjacent, but paper has typos/omissions | source-backed variant could reproduce a source bug | node card records ambiguity and branch boundary | reviewed default |
| only package-local variants | user authorization and repo policy | avoids corrupting source evidence | local fixes may not generalize | manifest and path check | reviewed default |
| no blind optimizer branching | D58 failure mode and user instruction | prior active restorations already failed; source rationale is needed | may miss numerical-only workaround | source witness required before runtime | reviewed default |
| use bounded Dynare mode/covariance diagnostics | D56-D58 harness | closest existing executable gate | finite/PD may still be a proxy | mechanics and doc gate are separate; nonclaims stated | reviewed default |

## Source-First Node Ladder

| node | blocked dimension | required source/code inspection | first legitimate runtime family |
| --- | --- | --- | --- |
| D59-N01 | `phi_y` | policy rule equation, prior mean/support, scale of `y_gap`, comparison to `phi_dy` and `phi_sprd`, D58 lower-bound behavior | fixed/source/interior policy-rule normalization diagnostics only if source/card supports them |
| D59-N02 | `LEV` | leverage identity, `N_Y`, `D_Y`, `RB`, `RK`, `mean_term_spread`, `mean_spread`, observable `GZSpread`, D58 negative direction | leverage/spread normalization or fixed-source-value diagnostics |
| D59-N03 | `rho_g` | government shock process, `rho_gz` interaction, fiscal/resource equations, prior support and D58 non-PD directions | coupled `rho_g`/`rho_gz` support or fixed/calibrated process diagnostics |
| D59-N04 | `theta` | banker survival in old-bank net worth, SDF, `OM`, `NU_CBL`, prior support/quarantine history | fixed-source or near-boundary support diagnostics; active theta only with node rationale |
| D59-N05 | `lamb_cbl` | CBL shadow value equation, `cbl` supply equation, `rho_cbl`, `sig_cbl`, source calibration/prior mismatch | source-scale/support diagnostics around CBL shadow value |
| D59-N06 | `pac` | household portfolio adjustment equations, source calibration `pac=1`, prior `gamma(2,4)`, D58 fixed passes/active fails | support/scale/start diagnostics around active or fixed `pac` only after source rationale |

## Execution Ladder

| step | task | pass/continue condition |
| --- | --- | --- |
| D59-A | Create package scaffold, work order, progress ledger, and copy package-local bridge inputs. | D58 starting evidence and nonclaim boundary are visible. |
| D59-B | Build source/code witness for the six blocked dimensions from YAML, D58 mod equations, and prior run artifacts. | each dimension has source lines, bridge mod lines, D58 failure class, and ambiguity list. |
| D59-C | Create hypothesis node cards. | every runtime candidate points to a source/code node or is rejected before runtime. |
| D59-D | Build package-local repair variants for the highest-value source-backed nodes. | manifest lists source delta, bridge baseline, exact code change, and nonclaims. |
| D59-E | Run bounded parser/Dynare diagnostics. | finite/PD pass, localized blocker, timeout, or parser failure recorded. |
| D59-F | If finite/PD passes, run bounded tiny mechanics and update current-best code/doc candidate. | mechanics pass or bounded failure; no posterior claim. |
| D59-G | Continue expanding safe source-backed nodes until final gates, true boundary, or timebox. | no stop after small success or single failure if a reasonable source-backed successor remains. |
| D59-H | Write phase result, gap ledger update, and senior-PI readout. | closure rule A or B, without overclaiming B as overall completion. |

## D59 Node 007 Addendum: Spread-Start Localization

D59 Node 006 narrowed the corrected source-coupled bridge failure to the spread
steady-state block rather than to `rho_gz` alone:

```text
d59d_gzonly47_m4cov: finite/PD pass with source rho_gz=0.01
d59d_spronly46_m4cov: finite xparam but nonfinite Hessian after both source spread means are fixed
d59d_termonly47_m4cov: finite xparam but nonfinite Hessian after source mean_term_spread is fixed
d59d_spreadonly47_m4cov: initial-likelihood/BK failure after source mean_spread is fixed and mean_term_spread starts from the D58 mode
```

This creates a source-backed successor question: does the spread block fail
because the literal source spread levels are incompatible with the current
bridge, or because active companion spread rows inherit a start value from the
fit-best reduced bridge that is far away from the source and prior levels?

Node 007 is therefore allowed to build only package-local variants that keep the
Node 006 source/code deltas unchanged and alter diagnostic `mode_file` starts
for the still-active companion spread row:

| variant family | allowed start repair | question |
| --- | --- | --- |
| source `mean_spread` fixed | start active `mean_term_spread` at source `0.1975` or prior mean `0.5` | does the BK failure disappear when the companion term-spread start is source/prior-consistent? |
| source `mean_term_spread` fixed | start active `mean_spread` at source `0.5739` or prior mean `0.5` | does the nonfinite-Hessian result survive source/prior-consistent companion starts? |

Forbidden in Node 007:

```text
changing source YAML/data/model files
changing equations
changing priors/supports
using a passing start-repair result as final BGS evidence
running active six-dimension restorations from a spread-failed base
```

Promotion boundary:

```text
Node 007 may nominate a current-best diagnostic bridge or a spread-block
blocker. It cannot certify final code/doc. Six-dimension retests are allowed
only if a finite/PD spread-localized base exists and the retest has a separate
source/code node rationale.
```

## D59 Node 008 Addendum: Source-Mean-Spread Plus Source-rho_gz Base

D59 Node 006 showed source `rho_gz=0.01` alone is finite/PD. D59 Node 007
showed source `mean_spread=0.5739` is finite/PD when the companion
`mean_term_spread` start is source/prior disciplined. The next closest
source-backed move is to combine those two successful source rows while leaving
source `mean_term_spread=0.1975` out of the base because Node 007 classified it
as a robust nonfinite-Hessian blocker under the current bridge.

Allowed Node 008 variants:

| variant family | fixed rows | active/start-disciplined row | question |
| --- | --- | --- | --- |
| source-start combination | `mean_spread=0.5739`, `rho_gz=0.01` | active `mean_term_spread` start `0.1975` | do the two individually viable source rows remain jointly finite/PD from a source-consistent spread start? |
| prior-start combination | `mean_spread=0.5739`, `rho_gz=0.01` | active `mean_term_spread` start `0.5` | do the two individually viable source rows remain jointly finite/PD from a prior-consistent spread start? |

If Node 008 passes, its best finite/PD variant becomes the preferred diagnostic
base for any later six-blocked-dimension retest. If it fails, D59 must report
that the current bridge cannot jointly absorb even the source `mean_spread` and
source `rho_gz` rows without further source/code repair.

## D59 Node 009 Addendum: Six-Blocker Retests From D59F Base

D59F source-start combination passed finite/PD with:

```text
mean_spread fixed at source 0.5739
rho_gz fixed at source 0.01
mean_term_spread active and optimized near 0.9504
```

This is the best D59 source-aligned diagnostic base. It removes two source/code
alignment confounds while preserving the robustly necessary active
`mean_term_spread` row. Node 009 may therefore retest the original six D58
blocked dimensions one at a time from this base:

```text
phi_y, LEV, rho_g, theta, lamb_cbl, pac
```

Each retest must:

```text
restore exactly one estimated_params row
start the restored row at its source/calibration value
reuse the D59F passing mode for all other active rows
run bounded Dynare mode/covariance diagnostics only
record pass/fail as diagnostic evidence, not final BGS truth
```

If a one-at-a-time retest passes finite/PD, it is a candidate for a later
combination ladder. If it fails, it remains a source/code blocker under the
current best D59 base.

## Closure Rule

At the 4-hour close, produce either:

```text
A. final code/doc candidate if final gates pass
B. D59 phase report with exact remaining blockers and next source-backed nodes
```

Do not call B overall goal achieved.
