# BGS D58 Full-Surface Convergence Debugging Plan

Date: 2026-06-21

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
CLOSEST_KNOWN_ANSWER_DELTA_DEBUGGING_PROTOCOL
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d58_full_surface_convergence_debugging_2026_06_21/
```

## Objective

Run an 8-hour supervised D58 debugging block from the actual D56H board state:

```text
D56H 48-parameter finite/PD Dynare surface
-> reconcile against 54-parameter pydsge benchmark
-> staged unfreeze or precise blocker classification
-> package-local matched code plus reader-facing report if gates pass
-> otherwise resolved-or-blocked report after all reasonable in-contract nodes
```

## Endpoint And Continuation Rule

The endpoint is final code/document progress, not a small diagnostic artifact.

```text
Do not stop after an intermediate pass or blocker if a reasonable successor node
exists inside the evidence contract.
```

A node is reasonable when it directly advances the final package-local code/doc
endpoint and does not require forbidden work or a true PI scientific decision.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D56H 48-parameter working Dynare surface be expanded toward the 54-parameter pydsge surface, or can the exact remaining gap be classified well enough for a final reduced-surface/non-equivalence report? |
| baseline/comparator | Baseline is D56H W48 `phi_y`+`LEV` finite/PD Dynare surface plus D54/D55 pydsge L68-A/L68-B 54-dimensional benchmark evidence. |
| primary criterion | PASS only if a package-local successor reaches full/reconciled parameter surface with finite/PD Dynare mode/covariance, tiny mechanics pass, and refreshed matching report; otherwise continue node expansion until true boundary/timebox. |
| veto diagnostics | source YAML/data/model edits, branch deletion/demotion, external disclosure, unbounded posterior/MCMC, shock extraction, counterfactuals, final BGS truth claims before full gates, or silent promotion of diagnostic freezes to production priors. |
| explanatory diagnostics | 54-vs-48 reconciliation table, closest-known-answer records, staged unfreeze manifests, parser/runtime logs, mode inspections, Hessian localization, tiny mechanics inspections, matching refresh, node cards. |
| not concluded | no posterior validity, convergence, parameter estimates, pydsge-Dynare equivalence, final BGS model, shock extraction, counterfactual, or QE/CBL headline unless a later full gate passes. |
| preserving artifact | D58 package with work order, ledgers, variants, logs, inspections, node cards, matching refresh, close report, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from D56H W48 finite/PD surface and D54/D55 54-dimensional pydsge evidence, not stale D56D covariance failure. |
| proxy promotion | PASS: finite covariance and tiny mechanics are gates, not posterior truth. |
| missing stop condition | PASS: stop only at full gates, true human boundary, forbidden action boundary, or timebox with precise report. |
| hidden assumptions | PASS: each unfreeze is diagnostic and requires closest-known-answer review before runtime. |
| artifact mismatch | PASS: artifacts answer final-code path questions: which missing parameters can be restored and which block. |
| premature closure | PASS: explicit continuation rule rejects closing while safe successor nodes remain. |

Verdict:

```text
PASS_TO_EXECUTE_D58
```

## Required Ladder

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-A | Create work order, progress ledger, and exact 54-vs-48 reconciliation. | restricted parameter list and provenance are explicit. |
| D58-B | Rank restricted parameters by closest-known-answer and risk. | first staged-unfreeze candidate selected with rationale. |
| D58-C | Generate package-local one-parameter or tightly coupled unfreeze variants. | manifests, diffs, parser preflight. |
| D58-D | Run bounded Dynare mode/covariance diagnostics. | finite/PD pass or localized blocker. |
| D58-E | If pass, run tiny mechanics and refresh matching. | no posterior claim. |
| D58-F | If block, expand the next reasonable node unless true boundary/timebox. | node card classifies EXPAND_NOW, RECORD_AND_DEFER, or STOP_AND_ESCALATE. |
| D58-G | After one-by-one missing-parameter classification, run a reduced-boundary retune if every missing dimension fails full restoration but implies better package-local fixed values. | W48 finite/PD pass or a new localized blocker; no full-54 equivalence claim. |
| D58-H | Close only after full gate pass, true boundary, or timebox. | final code/doc if full pass; precise resolved-or-blocked report otherwise. |

## D58-G Reduced-Boundary Retune Amendment

Added after one-by-one tests of all six missing pydsge-prior quantities:

```text
phi_y, LEV, rho_g, lamb_cbl, theta, pac
```

Skeptical continuation audit: one-by-one restoration does not permit a full
54-parameter covariance pass, but the diagnostics produce implied fixed values
for the reduced surface. A package-local W48 retune using these implied
fixed/boundary values is a reasonable successor node because it tests whether
the diagnostic reduced surface can be improved without changing source
YAML/data/model files or claiming full pydsge-Dynare equivalence.

Claude read-only review verdict:

```text
PASS_TO_CONTINUE_REDUCED_RETUNE
```

Non-claim boundary: a reduced-retune pass means only usable package-local
diagnostic surface; it is not a final BGS model, posterior, convergence result,
or full 54-parameter equivalence.

## D58-G2 Retune Ablation Amendment

The first reduced-retune successor using all one-by-one implied fixed values
did not pass the finite/PD gate. It improved the objective but produced a much
larger nonfinite-Hessian pattern. This is not yet a true stop boundary because a
smaller in-contract diagnostic exists:

```text
Start from the known D56H/D58 W48 finite/PD base and update one frozen
assignment at a time, keeping the active surface at 48 parameters.
```

This ablation ladder asks which fixed-value update breaks the otherwise
working W48 covariance surface. It is package-local, bounded, and explanatory
only. If no single update breaks the gate, stop before combinatorial expansion
unless a small interaction has direct evidence.

## D58-I Source-Backed Repair Continuation Amendment

The D58-G2 ablation found a useful but non-final reduced W48 surface and a
clear next node:

```text
pac fixed low alone breaks the W48 covariance surface.
```

This is not a stop boundary because a reasonable in-contract successor exists:
inspect the source YAML, Dynare bridge equations, and prior/support translation
around `pac`, then test only package-local repair hypotheses that are directly
tied to those source/equation findings.

Evidence contract extension:

| field | contract |
| --- | --- |
| question | Is the `pac` failure caused by an implementation/translation issue in support, normalization, equation scaling, or start/mode handling that can be repaired package-locally? |
| baseline/comparator | Baseline is `d58_base_w48.mod`, failed `d58_w49_unfreeze_pac_m4cov`, failed `d58_w48_ablate_pac_m4cov`, and passing `d58_w48_ablate_lcbl_m4cov`. |
| primary criterion | A candidate repair may continue only if it is source/equation-backed and passes parser plus bounded Dynare mode/covariance finite/PD diagnostics; tiny mechanics may follow only after finite/PD. |
| veto diagnostics | Any source YAML/data/model edit, unbounded MCMC/posterior, shock extraction, counterfactual, branch deletion, or repair that lacks a source/equation rationale. |
| explanatory diagnostics | `pac` equation/support witness, variant manifest, source-delta rationale, mode inspection, Hessian diagnostic, and progress ledger row. |
| not concluded | A repaired `pac` surface would be only a package-local diagnostic bridge, not final BGS truth, posterior validity, convergence, or pydsge-Dynare equivalence. |
| preserving artifact | D58 package-local `d58_pac_source_repair_ledger.md`, local variants, logs, inspections, and senior-PI readout update. |

Default/assumption audit:

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Start with `pac` | D58-G2 ablation | `pac` low fixed value alone breaks W48 covariance | Could chase a symptom caused by other parameters | source/equation witness before runtime | baseline successor |
| Keep all edits package-local | D56-D58 protocol | preserves source truth and branch safety | local repair may not generalize | manifest and diff check | reviewed default |
| Test small repair variants before any coupled search | closest-known-answer debugging rule | isolates whether support/scale/start is the issue | may miss interactions | one-variant parser/mode/cov gate | reviewed default |

Skeptical audit:

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from the known W48 pass/fail pair, not a stale full-surface failure. |
| proxy promotion | PASS: finite/PD and tiny mechanics are diagnostic gates only. |
| missing stop condition | PASS: stop if source witness does not justify a repair, every bounded variant fails, or the action crosses a forbidden boundary. |
| hidden assumption | PASS: every repair hypothesis must name source/equation support. |
| artifact mismatch | PASS: artifacts answer why `pac` breaks and whether package-local repair can move toward the final code/doc endpoint. |

Required ladder:

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-I1 | Build `pac` source/equation/support witness from YAML and Dynare bridge. | at least one explicit repair hypothesis or a source-backed blocker. |
| D58-I2 | Create package-local `pac` repair variants with manifests. | parser pass and no source edits. |
| D58-I3 | Run bounded mode/cov diagnostics for each justified variant. | finite/PD pass or localized blocker. |
| D58-I4 | If finite/PD passes, run tiny mechanics and update the senior-PI readout. | mechanics pass or bounded failure. |
| D58-J | If no `pac` repair passes, move to `LEV`/`mean_term_spread` source-backed repair under the same discipline. | continue only with source/equation rationale. |

## D58-J LEV/Spread Continuation Amendment

D58-I produced a reduced fixed-`pac=0.50` finite/PD surface and showed that
active `pac` remains boundary-pathological. It also exposed that high fixed
`pac=2.0` shifts the failure into a negative Hessian direction dominated by
`mean_term_spread` and `mean_spread`. This gives a direct source-backed next
node:

```text
LEV / mean_term_spread / mean_spread normalization and support repair
```

Source/equation anchors:

```text
RB = R + mean_term_spread/100
RK = RB + mean_spread/100
N_Y = (KB_Y + QB*BB_Y)/LEV
D_Y = (KB_Y+QB*BB_Y)*(1-1/LEV)
LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb)
GZSpread = mean_spread + excessreturnkb
```

Evidence contract extension:

| field | contract |
| --- | --- |
| question | Can the `LEV`/spread curvature blocker be repaired or narrowed from the D58-I fixed-`pac=0.50` reduced surface using only source-backed support/normalization diagnostics? |
| baseline/comparator | Baseline is `d58i_w48_pac_fixed050_m4cov` finite/PD plus failed `d58_w49_unfreeze_lev_m4cov` and failed `d58i_w48_pac_fixed200_m4cov`. |
| primary criterion | A variant may continue only if it passes parser plus bounded Dynare finite/PD mode/covariance; tiny mechanics follows only after finite/PD. |
| veto diagnostics | Source YAML/data/model edits, unbounded posterior/MCMC, source-unbacked equation edits, final truth/equivalence claims, or broad optimizer grids. |
| explanatory diagnostics | LEV/spread source witness, variant manifests, mode inspections, Hessian localization, and close/result rows. |
| not concluded | No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence, shock extraction, or counterfactual readiness. |

Required D58-J ladder:

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-J1 | Build LEV/spread witness and small support/normalization variants from `d58i_w48_pac_fixed050_m4cov`. | variants are source-backed and package-local. |
| D58-J2 | Test fixed/active `LEV` and spread-support alternatives bounded by source calibration/prior evidence. | finite/PD pass or localized blocker. |
| D58-J3 | If a variant passes, run tiny mechanics and update best-surface ledger. | mechanics pass or bounded failure. |
| D58-J4 | If no `LEV`/spread variant passes, record source-backed blocker and continue to `phi_y` only if time and contract allow. | no broad grid. |

## D58-K Reduced-Surface Consolidation And Active-Financial Retest

D58-I and D58-J leave two independently passing reduced W48 surfaces:

```text
d58_w48_ablate_lcbl_m4cov: lamb_cbl fixed low, pac=1
d58i_w48_pac_fixed050_m4cov: pac fixed 0.50, lamb_cbl=2
```

This is not a final endpoint. A reasonable successor node is to ask whether
these two repairs are compatible on the same W48 surface and whether the
consolidated surface lets either financial missing dimension be restored as an
active estimated parameter.

Evidence contract extension:

| field | contract |
| --- | --- |
| question | Are the two independently passing financial reduced repairs compatible, and does their combination unlock active `lamb_cbl` or active `pac` on a package-local Dynare surface? |
| baseline/comparator | Baselines are `d58_w48_ablate_lcbl_m4cov` and `d58i_w48_pac_fixed050_m4cov`, both finite/PD and tiny-mechanics checked in reduced form. |
| primary criterion | A D58-K variant may continue only if parser plus bounded Dynare finite/PD mode/covariance pass; tiny mechanics follows only after finite/PD. |
| veto diagnostics | Source YAML/data/model edits, unbounded posterior/MCMC, source-unbacked equation edits, final truth/equivalence claims, or combinatorial search beyond the declared consolidation retests. |
| explanatory diagnostics | Consolidation manifests, mode inspections, Hessian localization, MH40 mechanics if finite/PD, and a result note distinguishing reduced compatibility from active restoration. |
| not concluded | No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence, shock extraction, or counterfactual readiness. |

Default/assumption audit:

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Combine `lamb_cbl` low and `pac=0.50` | D58-G2/D58-I finite/PD passes | tests compatibility of the two best financial reduced repairs before wider search | the two repairs may interact destructively | W48 finite/PD covariance gate | baseline successor |
| Retest active `lamb_cbl` and active `pac` separately from the consolidated base | 54-vs-48 gap ledger | directly asks whether consolidation closes missing dimensions | may still snap to boundary or create Hessian failure | one-at-a-time W49 finite/PD gate | hypothesis |
| Stop before coupled active restoration unless separate active retests pass | anti-drift rule | avoids combinatorial optimizer search | may miss a coupled solution | explicit result note and next-node review | reviewed default |

Skeptical audit:

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from two finite/PD reduced surfaces, not a failed full-surface run. |
| proxy promotion | PASS: finite/PD and MH40 are diagnostic gates only, with non-claims preserved. |
| missing stop condition | PASS: stop if the combined W48 surface fails, or if separate W49 active retests fail; expand only after a new source/equation rationale. |
| hidden assumption | PASS: each variant changes only declared package-local assignments/estimated rows and writes a manifest. |
| artifact mismatch | PASS: artifacts answer whether current best reduced repairs can be consolidated toward final code. |

Required D58-K ladder:

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-K1 | Build `d58k_w48_lcbl_low_pac050_m4cov` with `lamb_cbl=0.1000000047` and `pac=0.50`. | parser pass and manifest. |
| D58-K2 | Run bounded mode/covariance and, if finite/PD, tiny MH40 mechanics. | mechanics pass or bounded failure. |
| D58-K3 | If K1 passes, build one-at-a-time active `lamb_cbl` and active `pac` retests from the consolidated base. | parser pass and manifest. |
| D58-K4 | Run bounded mode/covariance for active retests. | finite/PD pass or localized blocker. |
| D58-K5 | Write D58-K result and update the gap ledger/readout. | next node selected from actual blocker evidence. |

## D58-L Consolidated-Base Remaining-Dimension Retest

D58-K produced the current best reduced W48 surface:

```text
d58k_w48_lcbl_low_pac050_m4cov
```

It combines fixed `lamb_cbl=0.1000000047` and fixed `pac=0.50`, passes
finite/PD mode/covariance, and passes MH40 mechanics. The next reasonable node
is to retest the remaining missing pydsge-prior dimensions one at a time from
this consolidated base:

```text
phi_y, LEV, rho_g, theta
```

Evidence contract extension:

| field | contract |
| --- | --- |
| question | Does the best consolidated reduced financial surface unlock any remaining missing dimension that failed on the earlier W48 base? |
| baseline/comparator | Baseline is `d58k_w48_lcbl_low_pac050_m4cov` finite/PD plus MH40 pass; comparators are the earlier one-by-one failures from D58-A through D58-F. |
| primary criterion | A D58-L active retest may continue only if parser plus bounded Dynare finite/PD mode/covariance pass; tiny mechanics follows only after finite/PD. |
| veto diagnostics | Source YAML/data/model edits, unbounded posterior/MCMC, broad grids, source-unbacked equation edits, final truth/equivalence claims, or coupled active restoration before one-by-one gates pass. |
| explanatory diagnostics | Explicit 49-parameter start-mode manifest, mode inspection, Hessian localization, and result rows comparing against earlier D58 failures. |
| not concluded | No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence, shock extraction, or counterfactual readiness. |

Default/assumption audit:

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use D58-K as the new baseline | D58-K finite/PD + MH40 pass | best current package-local reduced surface | may hide interactions by fixing two financial dimensions | one-at-a-time active retests only | reviewed default |
| Retest `phi_y`, `LEV`, `rho_g`, `theta` one at a time | D58 gap ledger | these dimensions have not yet been retested on the consolidated surface | retests may repeat old failures | direct comparison to earlier node cards | baseline successor |
| Build explicit 49-parameter start modes | D58-K builder audit | avoids relying on Dynare fallback when adding active rows | wrong start order could contaminate diagnostics | manifest active-order check before runtime | required check |

Skeptical audit:

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from the latest best reduced surface, not the stale earlier W48 base. |
| proxy promotion | PASS: finite/PD and MH40 are diagnostics only. |
| hidden assumption | PASS: each active row and start value is manifest-backed. |
| missing stop condition | PASS: if all one-by-one retests fail, write final blocked report; if one passes, run MH40 and then reassess before coupled restoration. |
| artifact mismatch | PASS: artifacts answer whether the D58-K consolidation changes the remaining missing-dimension verdicts. |

Required D58-L ladder:

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-L1 | Build one-at-a-time active variants for `phi_y`, `LEV`, `rho_g`, and `theta` from `d58k_w48_lcbl_low_pac050_m4cov`. | parser pass, manifest, explicit active-order start mode. |
| D58-L2 | Run bounded mode/covariance for each active retest. | finite/PD pass or localized blocker. |
| D58-L3 | If any retest passes finite/PD, run MH40 mechanics for that surface. | mechanics pass or bounded failure. |
| D58-L4 | Update D58 gap ledger, senior readout, and final close record. | resolved-or-blocked report names exact remaining gaps. |

## D58-M Fixed-Source-Calibration Replacement Probes

D58-L completed one-at-a-time active retests, but it did not exhaust all safe
debugging work inside the 8-hour authorization. The current best reduced bridge
still contains diagnostic fixed values that are not all source calibrations:

```text
phi_y = 0.001000000055106728  # D56H boundary/mode freeze, source calibration is 0.125
LEV = 3.603385469077697       # D56H mode freeze, source calibration is 2.00
lamb_cbl = 0.1000000047150561 # D58 lower-bound diagnostic, source calibration is 2
pac = 0.50                    # D58 fixed-pac diagnostic, source calibration is 1
```

The next in-contract frontier is to ask whether the reduced bridge can be made
more source-grounded without restoring those quantities as active estimated
parameters.

Evidence contract extension:

| field | contract |
| --- | --- |
| question | Can the current best reduced W48 bridge replace diagnostic fixed values with source calibrations while preserving finite/PD Dynare mode/covariance and tiny mechanics? |
| baseline/comparator | Baseline is `d58k_w48_lcbl_low_pac050_m4cov` finite/PD plus MH40 pass; source calibrations come from `bgs_rnk_exo.yaml`. |
| primary criterion | A fixed-calibration replacement may continue only if parser plus bounded Dynare finite/PD mode/covariance pass; MH40 follows only for the best finite/PD replacement surface. |
| veto diagnostics | Source YAML/data/model edits, active restoration, unbounded posterior/MCMC, broad grids, final truth/equivalence claims, or promoting a fixed-calibration pass to posterior validity. |
| explanatory diagnostics | Source-calibration witness, variant manifests, mode inspections, Hessian diagnostics, and a bridge-selection table. |
| not concluded | No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence, shock extraction, or counterfactual readiness. |

Default/assumption audit:

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Test fixed source calibrations one at a time first | source YAML and D58 blocker map | asks whether diagnostic freezes are unnecessarily far from source values | individual passes may fail in combination | one-at-a-time W48 finite/PD gates | baseline successor |
| Keep active count at 48 | D58-L active failures | active restoration already failed; D58-M is bridge improvement only | fixed bridge may hide identification failure | non-claim boundary and final report label | reviewed default |
| Prefer source-grounded passing bridge over tiny objective differences | foundation-first rule | a bridge closer to source is more useful for final document/code alignment | source calibration may worsen objective while passing | compare finite/PD, fval, and source distance | reviewed default |

Skeptical audit:

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from latest best D58-K reduced bridge, not stale W48 base. |
| proxy promotion | PASS: finite/PD and MH40 remain diagnostics only. |
| hidden assumption | PASS: each changed fixed value is tied to a source YAML line. |
| missing stop condition | PASS: stop after one-at-a-time probes and only test small combinations whose components pass. |
| artifact mismatch | PASS: artifacts answer whether the reduced bridge can be made more source-grounded before final reporting. |

Required D58-M ladder:

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-M1 | Build W48 fixed-calibration probes for `phi_y=0.125`, `LEV=2.0`, `lamb_cbl=2`, and `pac=1` from `d58k_w48_lcbl_low_pac050_m4cov`. | parser pass, manifest, source line witness. |
| D58-M2 | Run bounded mode/covariance and Hessian inspections for each one-at-a-time probe. | finite/PD pass or localized blocker. |
| D58-M3 | If more than one probe passes, test a small source-grounded combination only among passing probes. | finite/PD pass or localized blocker; no combinatorial expansion. |
| D58-M4 | Run MH40 mechanics for the best finite/PD source-grounded bridge, if it differs from D58-K. | mechanics pass or bounded failure. |
| D58-M5 | Update final bridge selection, close record, and senior readout. | selected bridge is source-grounded as far as bounded evidence permits. |

## D58-N Source-PAC Bridge Active-Restoration Retest

D58-M found one material improvement over the D58-K bridge: the W48 reduced
surface can replace the diagnostic fixed value `pac=0.50` with the source
calibration `pac=1.0` while preserving finite/PD mode/covariance and MH40 tiny
mechanics. The earlier D58-K and D58-L active-restoration failures were run
from the older `pac=0.50` bridge. Closing immediately would therefore leave a
safe, in-contract successor node unexplored.

Evidence contract extension:

| field | contract |
| --- | --- |
| question | Does the improved source-`pac=1.0` W48 bridge unlock any one-at-a-time active restoration among the six missing dimensions? |
| baseline/comparator | Baseline is `d58m_w48_pac_source1_m4cov` finite/PD plus `d58m_w48_pac_source1_mh40` tiny mechanics pass. Comparators are D58-K/D58-L active failures from the older `pac=0.50` bridge. |
| primary criterion | A D58-N active retest may continue only if parser plus bounded Dynare finite/PD mode/covariance pass; MH40 follows only after finite/PD. |
| veto diagnostics | Source YAML/data/model edits, package-source edits, broad grids, combinations, unbounded posterior/MCMC, final truth/equivalence claims, or treating a mode/covariance pass as posterior validity. |
| explanatory diagnostics | Explicit 49-parameter start-mode manifest, mode inspection, Hessian diagnostic, and comparison against the earlier D58-K/D58-L node results. |
| not concluded | No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence, shock extraction, or counterfactual readiness. |

Default/assumption audit:

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use source-`pac=1.0` bridge as baseline | D58-M finite/PD plus MH40 pass | it is strictly more source-grounded than the old selected D58-K bridge along one fixed dimension | may not improve active restoration | one-at-a-time active retests only | reviewed default |
| Retest six missing dimensions one at a time | D58 54-vs-48 gap ledger | asks whether the improved bridge changes any missing-dimension verdict | could repeat known failures | compare each result to D58-K/D58-L counterpart | baseline successor |
| Explicit 49-parameter start modes | D58-L repair discipline | prevents Dynare mode-file dimensional mismatch from masquerading as model failure | wrong active order would contaminate diagnostics | manifest active-order check and parser pass | required check |

Skeptical audit:

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: starts from the latest source-improved D58-M bridge, not the stale D58-K bridge. |
| proxy promotion | PASS: finite/PD and MH40 are diagnostics only, with explicit non-claims. |
| hidden assumption | PASS: restored rows and start values are recorded in manifests. |
| missing stop condition | PASS: stop after one-at-a-time active retests; no combinations or broad grids. |
| artifact mismatch | PASS: artifacts answer whether source-`pac` changes the active-restoration verdicts. |

Required D58-N ladder:

| step | task | pass/continue condition |
| --- | --- | --- |
| D58-N1 | Build one-at-a-time active retests for `phi_y`, `LEV`, `rho_g`, `theta`, `lamb_cbl`, and `pac` from `d58m_w48_pac_source1_m4cov`. | parser pass, manifest, explicit active-order start mode. |
| D58-N2 | Run bounded mode/covariance diagnostics for each active retest. | finite/PD pass or localized blocker. |
| D58-N3 | If any active retest passes finite/PD, run MH40 tiny mechanics for that surface. | mechanics pass or bounded failure. |
| D58-N4 | Update gap ledger, selected bridge, close record, and senior readout. | resolved-or-blocked report names exact remaining gaps and the superseded premature close. |

Post-result clarification:

D58-M/D58-N did not replace D58-K as a single unconditional best bridge.
Instead, final reporting must preserve two reduced bridges:

```text
d58k_w48_lcbl_low_pac050_m4cov = fit-best finite/PD reduced bridge
d58m_w48_pac_source1_m4cov = source-pac finite/PD reduced bridge
```

The source-`pac` bridge is more source-grounded in `pac`, but has a higher
objective than the D58-K fit-best bridge. Both are diagnostic reduced surfaces
only, and all D58-N active restorations fail finite/PD.

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or demotion.
- No external disclosure unless separately approved through bounded review.
- No unbounded posterior/MCMC.
- No shock extraction or counterfactuals.
- No final BGS truth or matched posterior claim unless the full matching gates pass.
