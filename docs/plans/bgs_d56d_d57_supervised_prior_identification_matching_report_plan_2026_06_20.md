# BGS D56D-D57 Supervised Prior/Identification Matching Report Plan

Date: 2026-06-20

Master row: `0.859ET-D`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56d_d57_supervised_prior_identification_matching_report_2026_06_20/`

## Objective

Use the authorized 8-hour supervised run to continue after D56-C without
changing source files or overclaiming:

```text
D56-C real Dynare mode exists but covariance/Hessian fails
-> D56D package-local prior/identification boundary repair diagnostics
-> D56D/D57 Dynare-pydsge parameter, data, and observable matching harness
-> bounded likelihood/mode diagnostics when gates pass
-> final resolved-or-blocked senior-PI report
```

The endpoint is not "more artifacts." The endpoint is a board-state decision:
either a package-local diagnostic bridge that can support a finite real Dynare
mode/covariance and a concrete Dynare-pydsge matching readout, or a final honest
blocked report naming the exact remaining barriers to a debugged BGS model.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D56-C boundary failure be repaired or localized by package-local prior/identification diagnostics, and can the planning-leading pydsge and Dynare surfaces be compared through a concrete parameter/data/observable harness? |
| baseline/comparator | Baseline is D56-C `d56c_mode.mod` and its real `_mode.mat` with finite `xparam1` but nonfinite `hh`. Comparator surfaces are D55 pydsge L68-A/L68-B package-local YAMLs, D54-A benchmark posterior mechanics outputs, and D56-C Dynare estimation bridge. |
| primary criterion | PASS_WITH_LIMITS only if the package-local harness resolves source artifacts, maps estimated/calibrated parameter and observable/data surfaces, classifies D56-C boundary parameters, and at least one reviewed bounded Dynare repair diagnostic either produces a finite usable mode/covariance or yields a precise non-repair blocker. |
| veto diagnostics | Source YAML/data/model edits, branch deletion/demotion, unbounded posterior/MCMC, shock extraction/counterfactuals, final BGS truth claim, missing artifact hashes, parser/runtime failure without classification, repaired variant not package-local, silent prior-policy change, treating pydsge posterior mechanics as Dynare equivalence, or treating finite short diagnostics as convergence/posterior validity. |
| explanatory diagnostics | Parameter mapping, prior/support rows, observable/data column mapping, mode values relative to bounds, nonfinite Hessian row/column localization, parser logs, bounded Dynare mode logs, pydsge load/loglike preflight if affordable, and mismatch ledger. |
| not concluded | no final BGS model, branch truth, posterior validity, convergence, parameter estimates, shock extraction, counterfactual replication, QE/CBL headline validity, ZLB/OBC cross-solver equivalence, or pydsge-Dynare equivalence unless a later stronger gate is separately met. |
| preserving artifact | Work order, progress ledger, source inventory, matching harness scripts/TSVs/JSON/Markdown readouts, node cards, bounded runtime logs, supervisor review, close record, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | The live baseline is D56-C, not D56-B or D54-A. D56-C produced a real mode but failed covariance because `hh` had 204 nonfinite entries. |
| proxy promotion | Finite parser/mode/loglike diagnostics are necessary debugging evidence only. They do not promote posterior validity, convergence, or final BGS truth. |
| missing stop conditions | The plan stops or closes blocked if repair requires source edits, scientific prior-policy promotion, long posterior/MCMC, shock/counterfactual runtime, or an unclassified Dynare/pydsge environment failure. |
| unfair comparison | D54-A pydsge mechanics and D56-C Dynare diagnostics are kept as separate evidence classes. The matching harness can name mismatches but cannot certify solver or posterior equivalence. |
| hidden assumptions | Boundary repair variants are diagnostic hypotheses. Freezing, tightening, or recentering `rho_g`/`lamb_cbl` cannot become production priors without a later reviewed evidence gate. |
| stale context | D55 and D56-C close records were read before this plan. Master row `0.859ET-C` is the immediate predecessor. |
| artifact mismatch | The required artifacts answer the current question: where the surfaces match, where they differ, and whether the D56-C boundary blocker is repairable under package-local bounded diagnostics. |
| command scope | Runtime commands are bounded by `timeout`; no source files, branch state, or public/external systems are modified. |

Verdict: execute D56D-D57 as a supervised package-local diagnostic and final
report run. Continue inside the authorized time box after early subgate closure
when a safe next frontier remains.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| keep D56-B/D56-C `theta` and `pac` quarantine | D56-B/D56-C close records | Avoids reintroducing known prior warnings while isolating `rho_g`/`lamb_cbl` | Freezing them may hide a deeper identification problem | parameter/prior inventory and Dynare warnings | bridge quarantine hypothesis |
| target `rho_g` first | D56-C mode table and nonfinite Hessian localization | Mode is near upper bound `0.999`; likely Hessian boundary contributor | Tightening/freezing could change scientific target if promoted | diagnostic variant clearly labeled; compare mode/Hessian only | repair hypothesis |
| target `lamb_cbl` first | D56-C mode table and nonfinite Hessian localization | Mode is at lower bound `0.1`; CBL scale/identification may be weak | Prior support change could hide CBL identification failure | diagnostic variant clearly labeled; compare mode/Hessian only | repair hypothesis |
| use package-local `.mod` variants | user authorization and prior D56 practice | Permits bounded diagnostics without source edits | Variant drift could detach from baseline | diff summaries against D56-C | required boundary |
| use parser/static harness before runtime | scientific workflow policy | Finds mismatches cheaply before expensive mode runs | Parser success may not imply runtime success | bounded Dynare/pydsge preflight | reviewed default |
| bounded Dynare mode diagnostics | D56-C next frontier | Tests if boundary repair can produce finite mode/covariance | Optimizer may timeout or find local artifact only | timeout, mode file inspection | diagnostic choice |
| optional Claude review | user-authorized and project policy | Useful for plan/result sanity checks if local evidence is ambiguous | External disclosure or broad prompt risk | bounded read-only prompt only on local summaries if used | optional reviewer |

## Phases

| phase | objective | required artifacts | pass/close condition |
| --- | --- | --- | --- |
| D56D-A | Build source inventory and matching harness | `source_artifact_inventory.tsv`, `parameter_mapping_dynare_pydsge.tsv`, `observable_data_mapping.tsv`, `prior_boundary_issue_ledger.tsv`, `matching_harness_readout.md` | Harness resolves local sources and classifies key matches/mismatches. |
| D56D-B | Create reviewed package-local prior/identification repair node cards and variants | node cards, variant diff notes, parser logs | Each variant is diagnostic, package-local, and parser-clean or rejected with reason. |
| D56D-C | Run bounded Dynare repair diagnostics | runtime logs, mode inspection JSON/MD, variant comparison table | At least one usable finite covariance, or a precise blocker explaining why none passed. |
| D56D-D | Run affordable Dynare-pydsge matching diagnostics | pydsge/Dynare preflight or explicit no-run record, mismatch ledger | The report can state what is matched, not matched, and not certifiable. |
| D57 | Assemble final resolved-or-blocked report | final report, supervisor review, close record, senior-PI readout | Endpoint decision is clear, honest, and preserves non-claims. |

## Allowed Work

- Create package-local copies and variants only.
- Create package-local matching scripts, TSV/JSON/Markdown readouts, node cards,
  and runtime logs.
- Run bounded parser, Dynare mode/likelihood diagnostics, and pydsge setup/loglike
  diagnostics when they remain inside the evidence contract.
- Continue from a completed subgate to the next safe named phase inside the
  authorized time box.
- Use Claude as a bounded read-only reviewer on plan/result summaries if useful.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion, demotion, or final branch-truth claim.
- No unbounded posterior/MCMC, production MCMC, shock extraction,
  counterfactuals, or headline QE/CBL claim.
- No external disclosure beyond a separately approved bounded review prompt.
- No final BGS truth claim unless the declared matching/report gates pass.
- No silent promotion of diagnostic prior variants to production priors.

## Stop Conditions

```text
D56D_REPAIR_MATCHING_PASS_WITH_LIMITS_READY_FOR_D57_REPORT
D56D_REPAIR_BLOCKED_WITH_PRECISE_PRIOR_IDENTIFICATION_DIAGNOSIS
D56D_MATCHING_HARNESS_BLOCKED_WITH_PRECISE_SURFACE_MISMATCH
D57_FINAL_RESOLVED_REPORT_WITH_LIMITS
D57_FINAL_BLOCKED_REPORT_WITH_EXACT_NEXT_TASKS
true_permission_runtime_model_authoring_boundary
external_disclosure_boundary
node_requires_PI_scientific_choice
evidence_contract_invalidated
timebox_reached_with_useful_readout
```

## Non-Claims

D56D-D57 does not by itself establish posterior validity, convergence, parameter
estimates, branch truth, final BGS model correctness, pydsge-Dynare equivalence,
shock extraction readiness, counterfactual readiness, or QE/CBL headline
validity.
