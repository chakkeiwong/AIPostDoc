# BGS D75 Remaining Blocker Resolution Plan

Date: 2026-06-23

Parent phase: D74 final matched finite-family code and report.

## Objective

Run a bounded blocker-by-blocker continuation after D74. The endpoint is either:

1. a final code/doc candidate only if final gates pass; or
2. a D75 resolved-or-blocked report that explains each remaining D74 blocker,
   names any source-backed repair nodes, and records which barriers still need
   senior-PI authorization or new evidence.

D75 must not call the D74 finite-family endpoint "overall BGS solved" unless
the final-code and final-doc gates pass.

## Entry Conditions

| condition | status |
| --- | --- |
| D74 matched finite-family Dynare artifacts exist | satisfied |
| D74 objective-accounting bridge exists | satisfied |
| D74 remaining blockers are named | satisfied |
| source YAML/data/model edits allowed | not allowed |
| unbounded posterior/MCMC allowed | not allowed |
| shock extraction/counterfactuals allowed | not allowed |
| broad blind optimizer search allowed | not allowed |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can any remaining D74 blocker be narrowed, repaired, or reclassified using source/code/math evidence plus bounded package-local diagnostics after the D73/D74 measurement-covariance repair? |
| exact baseline/comparator | D74 D63/D64 matched finite-family code, D64 low-support active-`lamb_cbl` failure, D58 full-surface restoration ledger, and D65 no-blind-`lamb_cbl` decision |
| primary criterion | Each live blocker receives either a source-backed repair diagnostic with bounded runtime evidence or an explicit blocker card explaining why runtime is not legitimate under current authorization/evidence; after active `lamb_cbl` fails, any fixed-low `lamb_cbl` sensitivity must be labeled as finite-family sensitivity rather than active-parameter repair |
| diagnostics that can veto | any source YAML/data/model edit; unbounded posterior/MCMC; shock/counterfactual runtime; treating no-MCMC or tiny-chain evidence as posterior validity; declaring unique BGS truth; running active-`lamb_cbl` or full-surface probes without a new source/code rationale |
| explanatory diagnostics | parser exits, bounded Dynare mode/covariance gates, Hessian row/column localization, objective values, exact active/fixed parameter sets, source/code dossier rows |
| what will not be concluded | no posterior convergence, no shock/counterfactual replication, no QE headline, no unique full 54-parameter truth, and no final BGS correctness unless final gates pass |
| preserving artifact | D75 package with plan, node cards, source dossiers, bounded diagnostic logs, result tables, gap ledger, phase close report, and senior-PI readout |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| start from D74 matched D63/D64 | D74 final report | D74 is the current matched code endpoint, so D75 must not regress to stale candidates | stale D58/D64 surface could be retested without the measurement-covariance repair | inspect D74 mod files and candidate summaries before building variants | reviewed baseline |
| allow exactly one active-`lamb_cbl` retest from D74-H | D73/D74 changed observable measurement covariance, including CBL-family observables | this is the only new evidence that might change the D64 `lamb_cbl` Hessian result | blind rerun could repeat D64 and waste work | node card must state D73/D74 H delta as the reason and use bounded mode/covariance only | hypothesis |
| allow fixed posterior-mean/near-boundary `lamb_cbl` sensitivity if active retest fails | BGS paper posterior extract, D58 low fixed `lamb_cbl` compatibility, D64/D75 active boundary collapse | it helps decide whether the finite-family endpoint should include a low fixed-`lamb_cbl` sensitivity when active estimation is nonidentified | could be overclaimed as active QE/CBL estimation | label as fixed-parameter finite-family sensitivity only, check finite/PD and objective, preserve nonclaims | source-backed sensitivity |
| allow one tiny mechanics confirmation if a new finite/PD sensitivity appears | D63/D64 prior phases used MH40 only as bounded mechanics evidence | a finite/PD mode alone does not prove the `.mod` can execute a short Metropolis mechanics path from the saved covariance | could be misread as posterior convergence | hard cap at 40 draws, one block, no convergence/statistical claim, classify as mechanics only | conditional diagnostic |
| keep D65 no-blind-`lamb_cbl` rule | D65 source/YAML/runtime audit and Claude review | paper permits zero-effect limit and previous low-support active probe collapsed to near zero | overfitting runtime around a genuine boundary identification fact | if D75 active-`lamb_cbl` fails again, classify as strengthened blocker | reviewed boundary |
| no full 54-row optimizer ladder until active-`lamb_cbl`/coupling blockers have a new source-backed node | D58-D64 evidence | all staged restorations failed; D74 did not create a full-surface source rationale | artifact churn and false progress | produce full-surface dossier before any runtime | reviewed boundary |
| no posterior or shock work in D75 | user authorization boundaries and D74 nonclaims | D75 is blocker resolution, not posterior/counterfactual authorization | accidental stronger scientific claims | explicit authorization-boundary cards | reviewed boundary |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D75 starts from D74 matched code, not old pre-H candidates |
| proxy metric promoted to proof | PASS_WITH_LIMIT: mode/covariance diagnostics classify repair/blocker status only |
| missing stop conditions | PASS: stop after all blockers have either bounded evidence or blocker cards |
| unfair comparison | PASS: D63 and D64 remain separate retained families |
| hidden assumptions | PASS_WITH_RISK: the active-`lamb_cbl` retest assumes measurement covariance could affect curvature; this is explicitly a hypothesis, not a default |
| stale context | PASS: D64, D65, D58, and D74 are cited as entry evidence |
| artifacts would not answer question | PASS: node cards plus bounded diagnostics directly address named blockers |

Verdict:

```text
PASS_TO_EXECUTE_D75_REMAINING_BLOCKER_RESOLUTION_WITH_LIMITS
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D75-A | create package-local package, node cards, and source/blocker dossiers | plan and dossier files |
| D75-B | build one D74-D63 calibrated-H active-`lamb_cbl` low-support mode/covariance variant | package-local `.mod`, mode start, source hash manifest |
| D75-C | run bounded parser and Dynare mode/covariance diagnostic for that variant | parser/Dynare logs, mode inspection, Hessian row/column table |
| D75-D | classify active `lamb_cbl`: repaired, still boundary/Hessian blocked, or needs a new source/code node | node result card |
| D75-E | if active `lamb_cbl` remains blocked, run bounded fixed-low/posterior-mean `lamb_cbl` sensitivity for D63/D64, and at most one joint active `phi_y`/`LEV`/`pac`/`theta` probe with fixed low `lamb_cbl` if the fixed-low bases pass | sensitivity result table and mode/covariance inspections |
| D75-F | if and only if a new sensitivity passes finite/PD, run one MH40 mechanics confirmation from its saved mode/covariance | mechanics-only chain/logpo finiteness inspection |
| D75-G | compile full 54-row, posterior, shock/counterfactual, and source-ambiguity blocker cards | blocker ledger |
| D75-H | write D75 phase result, updated gap ledger, senior-PI readout, and master-program row | close artifacts |

## Allowed

- Package-local copies/variants/scripts.
- Source/code/math inspection.
- Bounded no-MCMC Dynare diagnostics.
- Node cards and blocker dossiers.
- Claude read-only review if a material plan/result ambiguity remains.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction/counterfactual runtime.
- Blind optimizer branching without a source/code repair rationale.
- Final BGS truth, QE headline, posterior convergence, or unique full 54-row claims unless the declared gates pass.

## Closure Rule

D75 closes only as a phase. It can be called final overall progress only if
the final-code and final-doc gates pass. Otherwise it must use:

```text
D75_PHASE_CLOSE_REMAINING_BLOCKERS_CLASSIFIED_NOT_OVERALL_BGS_COMPLETION
```
