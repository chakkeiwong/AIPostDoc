# BGS Candidate D14 Financial Normalization And Shock-Size Ladder Plan

Date: 2026-06-18

Master-program row: `0.859DB`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate
`cand_l64a_l68a_eq8a` after D13 classified the D12 `mu` spike as a narrow,
normalization-amplified `nu_k` response under large diagnostic shocks rather
than direct evidence of an NRP-011 sign/denominator defect.

D14 extracts a financial-normalization shock ladder from existing D10/D11/D12
saved Dynare OccBin results before running anything new. It asks whether raw
financial magnitudes scale roughly with shock size and whether smaller
nonbinding diagnostic shocks remain within a readable normalization contract.

## Scientific / Engineering Question

Across the existing D10/D11/D12 monetary-policy shock ladder, do the financial
variables `mu`, `nu_k`, `n`, `nn`, and `lev` behave proportionally enough that
the next step should be a written scaling contract, or do the paths show a
residual branch/model blocker requiring L64/L68 comparator runs?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D13 result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_2026_06_18/d13_financial_block_scale_sign_source_audit_result.md` |
| D10 saved ladder | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/` |
| D11 saved near-threshold horizon ladder | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_2026_06_18/` |
| D12 representative path audit | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d14_financial_normalization_shock_size_ladder_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
run/d10_financial_normalization_ladder.tsv
run/d11_h32_financial_normalization_ladder.tsv
financial_normalization_interpretation.md
d14_financial_normalization_shock_size_ladder_result.md
d14_local_check_record.md
d14_close_record.md
d14_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair / guard |
| --- | --- | --- |
| wrong baseline | PASS | starts from D13 and existing D10/D11/D12 saved results |
| proxy metric promoted | PASS WITH GUARD | proportional scaling is diagnostic only, not economic IRF validation |
| missing stop condition | PASS | stop after extraction, monotonicity/scaling classification, close record, and next boundary |
| unfair comparison | PASS WITH GUARD | planning-leading candidate only; no candidate pruning or branch truth |
| hidden assumption | PASS WITH DIAGNOSTIC | shock values are diagnostic and large relative to `sig_r=0.3`; D14 reports shock multiples |
| stale context | PASS | D13 and D10/D11 manifests inspected |
| command artifact would not answer question | PASS | saved result extraction includes financial paths and shock-size normalized columns |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D14_FINANCIAL_NORMALIZATION_AND_SHOCK_SIZE_LADDER_WITH_LIMITS
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do financial-block magnitudes scale with diagnostic shock size in the existing ladder, and does this point to scaling-contract work or branch comparator work? |
| exact baseline/comparator | D10 shock ladder `0` to `-2.0`; D11 horizon-32 near-threshold ladder; D13 coefficient interpretation. |
| primary criterion | Extract financial variables from saved results by variable name; report shock multiples relative to `sig_r=0.3`; classify monotonic/proportional behavior and residual blockers. |
| veto diagnostics | source `.mod` edit; YAML edit; new runtime when existing saved outputs suffice; branch pruning; treating shock ladder as policy IRF or BGS correctness. |
| explanatory diagnostics | raw max and impact values; value divided by absolute shock size; value divided by shock standard-deviation multiple; binding count; `mu/nu_k` ratio; `lamb_k` status; horizon-32 near-threshold comparison. |
| not concluded even if pass | no policy IRF validation, no QE transmission validation, no pydsge validation, no branch truth, no final BGS model, no BGS correctness. |
| artifact | D14 package listed above. |

## Forbidden Actions

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_NEW_RUNTIME_UNLESS_SAVED_RESULTS_INSUFFICIENT
NO_CANDIDATE_FAMILY_PRUNING
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Execution Steps

1. Create the D14 package and input manifest.
2. Extract D10 financial ladder from saved `.mat` results by endogenous variable name.
3. Extract D11 horizon-32 near-threshold financial ladder from saved `.mat` results.
4. Compute shock multiples relative to `sig_r=0.3`, max/impact financial variables, `mu/nu_k`, and per-unit-shock ratios.
5. Classify monotonicity, proportionality, shock-size artifact status, and residual branch/model blockers.
6. Write interpretation, result, local check, close record, senior PI readout, and next boundary.
7. Use Claude review if the result nominates a branch comparator or major stopping decision.
8. Update master row `0.859DB`.
