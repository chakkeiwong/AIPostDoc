# BGS D35 Activated Endogenous QE Feedback Diagnostic Or Executable Semantics Gate Plan

Date: 2026-06-18

Master-program row: `0.859DW`

## Objective

After D34 established that benchmark `phi_qeb = phi_qek = 0` blocks
endogenous QE feedback validation, run the smallest honest activated-scenario
diagnostic, if locally executable, to test whether the current Dynare/OccBin
adapter can expose Appendix I-style QE feedback.

This is a non-benchmark debugging probe. It must not edit the stored BGS YAML,
source candidate family, or default model files.

## Scientific / Engineering Question

If a separate activated-scenario copy sets nonzero `phi_qeb` and/or `phi_qek`
and an `e_r` shock pushes the model into the ZLB regime, do
`eps_qe_b_GDP` and `eps_qe_k_GDP` respond with the source-implied direction to
the policy gap term?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d35_activated_endogenous_qe_feedback_diagnostic_or_executable_semantics_gate_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
skeptical_default_audit.md
activated_feedback_contract.md
run/generate_d35_activated_qe_feedback_probe.py
run/run_d35_activated_qe_feedback_probe.sh
run/summarize_d35_activated_qe_feedback.py
run/command_results.tsv
run/activated_feedback_summary.tsv
d35_result.md
d35_local_check_record.md
d35_close_record.md
senior_pi_readout.md
```

If runtime cannot be executed honestly, replace runtime result claims with:

```text
executable_semantics_blocker.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a separate activated-scenario copy expose the sign of endogenous QE feedback under ZLB policy-gap movement in the current adapter? |
| exact baseline/comparator | Planning-leading `cand_l64a_l68a_eq8a` benchmark copy from D21/D23 lineage, plus an activated copy with explicit nonzero feedback coefficients. |
| primary criterion | In a binding `e_r` run, `policy_gap = (r-rn)-rho*(r(-1)-rn(-1))` is positive when `rn` falls below the lower bound; with positive `phi_qeb`/`phi_qek`, `eps_qe_b_GDP` and `eps_qe_k_GDP` should be positive at the first binding period and direct QE shocks should remain zero. |
| veto diagnostics | No binding ZLB period; parser/Dynare failure; missing extraction of `r`, `rn`, `eps_qe_b_GDP`, `eps_qe_k_GDP`; nonzero direct QE shocks; treating activated scenario as benchmark; claiming posterior/counterfactual or pydsge validation. |
| explanatory diagnostics | Binding count, first binding period, max clamp error, policy gap by period, QE feedback variables by period. |
| not concluded | no final BGS model, no branch truth, no candidate pruning, no benchmark endogenous-QE validation, no QE transmission validation, no pydsge validation, no posterior/counterfactual replication, no headline QE result. |
| preserving artifact | D35 package files and master-program row update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: the activated copy is explicitly non-benchmark; the benchmark remains zero-feedback. |
| proxy metric risk | CONTROLLED: this tests only the local feedback equation response, not QE transmission or headline policy claims. |
| missing stop condition | CONTROLLED: stop on no binding, runtime failure, missing extraction, or need for pydsge/posterior semantics. |
| unfair comparison risk | CONTROLLED: D35 is first-probe planning-leading only; it cannot prune finite-family candidates. |
| hidden assumption risk | RECORDED: nonzero feedback coefficients are diagnostic choices, not source-estimated defaults. |
| stale context risk | CONTROLLED: D35 uses the local D21/D23 candidate lineage and D34 blocker note. |
| artifact-answer mismatch | PASS: the artifacts answer activated-feedback executability, not final BGS correctness. |

Execution may proceed after this audit.

## Diagnostic Defaults

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| candidate `cand_l64a_l68a_eq8a` | D32 planning-leading candidate | smallest first probe after finite-family endpoint | could hide branch-specific behavior | label first-probe only; no pruning | planning-leading first-probe |
| `phi_qeb = phi_qek = 0.5` | diagnostic activation choice | positive, away from singularity at 1, symmetric across both QE rules | magnitude not source-estimated and can exaggerate response | sign-only interpretation; no magnitude claim | hypothesis/convenience choice |
| shock `e_r = -1.75` | D23 ladder | produced three-period binding in covered policy diagnostic | may be too large for local linear interpretation | binding count and clamp error extraction | diagnostic choice |
| OccBin adapter copied from D23 | D23 successful local adapter | isolates ZLB bind/relax behavior already checked in D34 | Dynare adapter may differ from pydsge semantics | parser/Dynare run and clamp check | local adapter only |

## Forbidden Claims

```text
NO_SOURCE_YAML_EDIT
NO_SOURCE_MODEL_EDIT
NO_DEFAULT_CHANGE
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_POSTERIOR_COUNTERFACTUAL_REPLICATION_CLAIM
NO_HEADLINE_QE_DISINFLATION_CLAIM
```
