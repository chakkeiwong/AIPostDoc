# D13 Runbook

Date: 2026-06-18

## Objective

Classify the D12 financial-block magnitude blocker for
`cand_l64a_l68a_eq8a` without editing YAML, source `.mod`, or candidate
families.

## Inputs

| role | path |
| --- | --- |
| D12 result | `../bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/d12_dynamic_path_plausibility_result.md` |
| D12 saved paths | `../bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/run/` |
| BGS source extract | `../../../04_text_extracts/bgs_qe_primary_pdftotext.txt` |
| YAML witness | `../../../03_code_and_replication_sources/bgs_rnk_exo.yaml` |
| L64 dependency notes | `../bgs_l64a_sdf_dependency_propagation_2026_06_12/` |

## Commands Executed

The evidence tables were extracted from D12 saved Dynare result files by
endogenous variable names, not by assumed positions.

```bash
octave --quiet --eval "<extract financial paths from D12 .mat files>"
octave --quiet --eval "<extract steady-state financial coefficients from D12 M_.params>"
```

The Octave loads emitted Dynare class-conversion warnings for `dates` and
`dseries`. These warnings occurred while loading saved result objects and did
not change the extracted arrays.

## Generated Evidence

```text
run/d12_financial_path_extract.tsv
run/steady_state_scale_coefficients.tsv
```

## Non-Claims

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

