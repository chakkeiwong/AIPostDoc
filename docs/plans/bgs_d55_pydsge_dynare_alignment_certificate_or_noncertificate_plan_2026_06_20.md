# BGS D55 Pydsge-Dynare Alignment Certificate Or Non-Certificate Plan

Date: 2026-06-20

Master row: `0.859ES`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d55_pydsge_dynare_alignment_2026_06_20/`

## Objective

Determine whether the D54-A pydsge benchmark-runtime evidence can be aligned
with the Dynare planning-leading candidate evidence, or whether the final report
must present an explicit pydsge-Dynare non-certificate boundary.

This is an alignment/certification task, not a posterior run, not a new model
authoring task, and not a final BGS-model decision.

## Entry Evidence

| evidence | status consumed by D55 |
| --- | --- |
| D54-A two-lane pydsge benchmark ladder | `l68a_benchmark` and `l68b_benchmark` both produced readable `100 x 108 x 54` mechanics artifacts with finite stored log-probs and nonzero movement. |
| D54-A boundary | no posterior validity, convergence, branch truth, pydsge-Dynare equivalence, shock/counterfactual, QE headline, or final BGS model claim. |
| Dynare D5 planning-leading candidate | `cand_l64a_l68a_eq8a_d5.mod` parsed and ran `steady`, `check`, and `model_diagnostics`; 75 original tagged residual rows all zero; rank condition verified. |
| Candidate contract | finite family remains `L64 A/B x L68 A/B x EQ8 A/B`; `cand_l64a_l68a_eq8a` is planning-leading only, not truth-certified. |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can D54-A pydsge benchmark evidence and D5 Dynare candidate evidence be used as evidence about the same structural candidate components, and where must the final report separate them? |
| baseline/comparator | Baseline pydsge lane: D54-A package-local `bgs_rnk_exo_l68a_benchmark_variant.yaml`; official comparator pydsge lane: D54-A `bgs_rnk_exo_l68b_benchmark_copy.yaml`; Dynare comparator: D5 `cand_l64a_l68a_eq8a_d5.mod`. |
| primary criterion | A component is certified aligned only if the variable set, exogenous-shock set, branch row, equation role, calibration/default, and measurement role are matched by source/code anchors or a stated semantics-preserving transform. |
| veto diagnostics | Any uninspected branch row, missing L64/L68/EQ8 match, unaligned observables/shocks, different executable semantics, absent data/likelihood bridge, or source/runtime edit outside package scope blocks full equivalence certification. |
| explanatory diagnostics | Equation counts, Dynare auxiliary count, pydsge state dimension, finite-start/posterior mechanics, activation/non-activation of QE feedback, and line-label coverage explain scope but do not certify equivalence. |
| not concluded | no final BGS model, branch truth, posterior validity, convergence, parameter estimate, shock extraction, counterfactual, QE headline validity, or full pydsge-Dynare equivalence unless all certificate gates pass. |
| preserving artifact | `pydsge_dynare_alignment_certificate.md` or `pydsge_dynare_non_certificate.md` plus mapping and mismatch ledgers in the D55 package. |

## Skeptical Plan Audit

| audit risk | D55 handling |
| --- | --- |
| wrong baseline | Uses D54-A benchmark lanes and D5 planning-leading Dynare candidate only; activated QE lanes excluded from benchmark alignment. |
| proxy metric promoted | Runtime/posterior mechanics and Dynare `check` are explanatory only; they cannot certify posterior validity or cross-platform equivalence. |
| missing stop conditions | Stop with non-certificate if full component alignment cannot be shown from existing artifacts without source/model edits. |
| unfair comparison | L68-A pydsge is compared to L68-A Dynare for planning-leading alignment; L68-B remains official-YAML comparator, not demoted. |
| hidden assumption | YAML is a target/code witness, not an oracle. Dynare line labels are source anchors, not proof of empirical likelihood equivalence. |
| stale context | D54-A close record and D5 result are required inputs; D55 must not rely on older pre-D54 pydsge evidence alone. |
| command artifact mismatch | D55 commands must produce mapping/mismatch artifacts answering the alignment question, not new posterior logs. |

Verdict: the plan passes only after narrowing the endpoint from "equivalence" to
"component alignment certificate or explicit non-certificate." That narrowing is
part of the plan, not a post-hoc excuse.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| D54-A L68-A benchmark as pydsge planning-leading lane | D54-A close record and declared diff | It is the package-local L68-A variant that matches the planning-leading L68 branch. | One-row YAML variant may align L68 but not full Dynare semantics. | Extract branch row and compare to Dynare `NRP-017A`. | baseline |
| D54-A L68-B benchmark as official comparator | D54-A close record and original YAML copy | Official public YAML/code witness remains retained comparator. | Treating it as demoted would overclaim branch truth. | Include L68-B in mismatch/non-certificate ledger. | retained comparator |
| D5 Dynare candidate as candidate-code comparator | D5 result and model file labels | It is the planning-leading branch-preserving `.mod` that passed local Dynare diagnostics. | Dynare code has no likelihood/data bridge equivalent to pydsge. | Separate structural-equation alignment from empirical/backend alignment. | baseline |
| No new runtime unless needed for metadata checks | D55 scope | D55 question is alignment, not sampler convergence. | Running new posterior work burns time and confuses evidence class. | Use read-only extraction and existing logs first. | reviewed default |

## Required Artifacts

| artifact | role |
| --- | --- |
| `d55_work_order.md` | finite supervised work order |
| `run/d55_alignment_extractor.py` | read-only extraction/check script |
| `run/d55_artifact_inventory.tsv` | pydsge/Dynare/source artifact inventory |
| `run/d55_branch_equation_mapping.tsv` | L64/L68/EQ8 and major row mapping |
| `run/d55_observable_shock_mapping.tsv` | observables/shocks/covariances mapping |
| `run/d55_component_coverage.tsv` | component-level alignment classification |
| `d55_mismatch_ledger.md` | material mismatches and non-certificate reasons |
| `pydsge_dynare_alignment_certificate.md` or `pydsge_dynare_non_certificate.md` | final D55 alignment verdict artifact |
| `supervisor_review.md` | supervisor evidence review |
| `d55_close_record.md` | close record |
| `senior_pi_readout_d55.md` | senior-PI readable outcome |

## Allowed Work

- Inspect and summarize existing pydsge YAML copies, Dynare `.mod` files, D54-A
  result artifacts, and D5 result artifacts.
- Run read-only extraction/parsing scripts that write D55 package artifacts.
- Create node cards for discovered ambiguities.
- Write an alignment certificate only for components actually aligned by the
  evidence contract.
- Write a non-certificate boundary for components that cannot be aligned from
  existing evidence without overclaiming.

## Forbidden Work

- No source YAML, source data, source `.mod`, or model-family edits.
- No branch deletion, demotion, or truth claim.
- No new posterior, MCMC, shock extraction, counterfactual, or QE headline run.
- No external disclosure.
- No pydsge-Dynare full equivalence claim unless all component and empirical
  bridge gates pass.
- No final BGS model claim.

## Execution Phases

1. Create D55 package/work order and mark master row active.
2. Extract artifact inventory, branch/equation mapping, observable/shock mapping,
   and component coverage.
3. Inspect mappings and write mismatch ledger.
4. Decide certificate versus non-certificate.
5. Write supervisor review, close record, senior-PI readout, and update master row.

## Stop Conditions

```text
D55_alignment_certificate_passes_all_gates
D55_non_certificate_boundary_established
true_permission_runtime_model_authoring_boundary
evidence_contract_invalidated
```

## Non-Claims

D55 is not a posterior/convergence run and is not a final-model certification.
It is a final-report alignment gate deciding how the pydsge and Dynare evidence
streams may be honestly reported.
