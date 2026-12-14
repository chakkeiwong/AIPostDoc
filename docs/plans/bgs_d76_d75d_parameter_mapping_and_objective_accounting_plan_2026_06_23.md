# BGS D76 D75-D Parameter Mapping And Objective Accounting Plan

Date: 2026-06-23

Parent phase: D75 remaining blocker resolution after D74.

## Objective

Continue the D75 debugging run rather than stopping at the D75 phase close.
D76 tests whether the new D75-D fixed-low `lamb_cbl=0.149` four-active
Dynare sensitivity can be represented as a package-local restricted pydsge
surface and whether it inherits the D73/D74 pydsge-Dynare objective-accounting
bridge.

The endpoint is either:

1. a D75-D pydsge/Dynare mapping and objective-accounting pass with exact
   remaining nonclaims; or
2. a blocker report identifying which mapping, setup, projection, or objective
   bridge fails and the next source-backed debugging node.

D76 must not call the overall BGS project complete. It is a continuation node.

## Entry Conditions

| condition | status |
| --- | --- |
| D75-D `d75d_joint.mod` exists and is finite/PD | satisfied |
| D75-D MH40 mechanics exists | satisfied |
| D75-D is 45 active rows, not full 54-row pydsge surface | satisfied |
| D68 restricted pydsge setup pattern exists | satisfied |
| D73/D74 objective-accounting measurement covariance bridge exists | satisfied |
| source YAML/data/model edits allowed | not allowed |
| unbounded posterior/MCMC allowed | not allowed |
| final BGS truth claims allowed | not allowed |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can D75-D be represented as a 45-row restricted pydsge surface, projected at its Dynare mode, and compared to a package-local matched-H/`lik_init=1` Dynare no-MCMC objective without creating new source edits or posterior claims? |
| exact baseline/comparator | D75-D finite/PD Dynare mode and MH40 mechanics, D68 D63/D64 restricted pydsge setup, and D73/D74 calibrated measurement-covariance objective bridge |
| primary criterion | D75-D restricted pydsge YAML has 45 priors; the 9 removed rows exactly match the fixed/deferred rows; observables/data window match 11 variables and 187 rows; projected D75-D mode is complete; pydsge lprior/llike/lprob are finite; matched-H Dynare no-MCMC check runs and preserves the 45-row dimension |
| diagnostics that can veto | any source YAML/data/model edit; missing or unexpected fixed row; incomplete mode projection; pydsge setup/log kernel nonfinite; Dynare matched-H variant changes estimated dimension or fails parser/runtime; treating the result as posterior convergence or final truth |
| explanatory diagnostics | row mapping table, source hash audit, pydsge setup summary, projected-mode components, bounded prior-draw lprob checks, Dynare no-MCMC initial objective, H-dimension inspection, prior-normalization residual |
| what will not be concluded | no active `lamb_cbl` repair, no full 54-row solution, no posterior validity/convergence, no shock/counterfactual readiness, no pydsge-Dynare equivalence beyond the stated accounting checks, no unique final BGS truth |
| preserving artifact | D76 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/` |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| use D75-D as the candidate | D75 finite/PD plus MH40 mechanics | D75-D is the newest live candidate and the plan explicitly names D76 as the next frontier | stale D63/D64-only matching would ignore the new active dimensions | inspect D75-D mode names and estimated rows before writing YAML | reviewed baseline |
| remove exactly 9 pydsge prior rows | 54 source prior rows minus 45 D75-D estimated rows | this tests whether D75-D is a coherent restricted surface rather than a Dynare-only artifact | wrong removed row would create false setup success or false projection failure | write row-level fixed/deferred mapping and count gate before pydsge runtime | hypothesis to verify |
| fix `lamb_cbl=0.149` | D75 fixed-low sensitivity, paper posterior proxy, active `lamb_cbl` boundary failures | this is the declared D75-D sensitivity, not an active estimation repair | could be overclaimed as estimated QE/CBL channel | keep `lamb_cbl` removed from prior and label fixed sensitivity | reviewed sensitivity |
| reuse D68 compatibility shims | D68/D69/D71 pydsge stack evidence | same historical pydsge/grgrlib/SymPy stack is being used | environment failure could be mistaken for model failure | compatibility report and setup status | reviewed default |
| use 187-row explicit date window and QE-script R | D70/D71/D73 evidence | D73 showed this is the current closest objective-accounting bridge | wrong filter/covariance route could create artificial gap | record loaded rows, filter type, R diagonal, and matched-H Dynare check | reviewed default |
| matched-H Dynare no-MCMC check uses `lik_init=1` | D73/D74 bridge | D73 showed `lik_init=1` with calibrated H bridges D63/D64 likelihoods to sub-log-unit residuals | a new D75-D state-space could break this and require D77 | inspect H dimensions and objective gap | reviewed comparator |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: plan starts from D75-D, not D74 endpoint alone |
| proxy metric promoted to final claim | PASS_WITH_LIMIT: setup/log-kernel and no-MCMC objective are mapping/accounting diagnostics only |
| missing stop conditions | PASS: stop only on D76 mapping/accounting pass, exact blocker, or live D77 continuation node |
| unfair comparison | PASS: D75-D is compared to the same D68/D73/D74 bridge previously used for D63/D64 |
| hidden assumptions | PASS_WITH_RISK: 9 fixed rows must be verified row-by-row before runtime |
| stale context | PASS: D68, D73, D74, and D75 are explicit entry evidence |
| artifacts would not answer question | PASS: row map, restricted YAML, projected components, and matched-H Dynare check directly answer the D76 question |

Verdict:

```text
PASS_TO_EXECUTE_D76_D75D_MAPPING_AND_OBJECTIVE_ACCOUNTING_WITH_LIMITS
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D76-A | create package-local D76 package and source hash audit | package directories and audit table |
| D76-B | build D75-D restricted L68-A pydsge YAML from source YAML copy | YAML diff and 45-prior count |
| D76-C | write row-level active/fixed/deferred mapping against source 54 rows and D75-D 45 estimated rows | mapping table with exact 9 removed rows |
| D76-D | run bounded pydsge setup/log-kernel preflight at projected D75-D mode and four prior draws | setup summary, component table, projection table |
| D76-E | build package-local matched-H/`lik_init=1` no-MCMC Dynare D75-D variant | `.mod`, parser/runtime logs, H/dimension inspection |
| D76-F | compare pydsge components to matched-H Dynare objective and classify any residual | objective accounting table |
| D76-G | write D76 phase result, gap ledger update, senior-PI readout, and master-program row | close artifacts |
| D76-H | if D76 opens a legitimate D77 technical node, continue rather than claiming overall goal completion | next-frontier handoff |

## Allowed

- Package-local copies, variants, scripts, and run logs.
- Bounded pydsge setup/log-kernel diagnostics.
- Bounded no-MCMC Dynare diagnostics.
- Source/code inspection.
- Claude read-only review if a material ambiguity remains.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Blind optimizer branching without source/code rationale.
- Final BGS truth, QE headline, posterior convergence, or pydsge-Dynare equivalence claims beyond the declared accounting checks.

## Closure Rule

D76 closes only as a continuation phase. If the mapping/accounting gates pass,
use:

```text
D76_D75D_RESTRICTED_PYDSGE_MAPPING_AND_OBJECTIVE_ACCOUNTING_PASS_WITH_NONCLAIMS
```

If a diagnostic fails, use the narrow blocker label naming the failed gate.
Do not call a D76 phase close "overall goal achieved" unless final code and
final document gates pass, which this plan does not attempt.
