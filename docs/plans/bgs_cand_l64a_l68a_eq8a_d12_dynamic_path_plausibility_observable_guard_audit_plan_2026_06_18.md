# BGS Candidate D12 Dynamic Path Plausibility And Observable Guard Audit Plan

Date: 2026-06-18

Master-program row: `0.859CZ`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate `cand_l64a_l68a_eq8a` after
D9-D11 established that the isolated Dynare OccBin ZLB adapter receives the intended `e_r` shock,
binds at the lower-bound surface, and has a horizon-stable near-threshold classification.

D12 audits whether representative dynamic paths and observable/helper variables are interpretable
enough to justify further runtime work. This is not a policy IRF, QE-transmission, pydsge, or BGS
correctness validation.

## Scientific / Engineering Question

Given the D9-D11 OccBin adapter pass, do the key dynamic paths for a small set of nonbinding,
near-threshold binding, and stronger-binding monetary-policy shocks have signs, magnitudes,
guard-variable behavior, and observable-helper behavior that are plausible enough for the next
debug step?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D11 result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_2026_06_18/d11_horizon_near_threshold_robustness_result.md` |
| D11 next boundary | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_2026_06_18/d11_next_boundary.md` |
| D9 adapter | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d9.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
watchlist.md
shock_manifest.tsv
run/
run/logs/
run/path_summary.tsv
run/path_values.tsv
d12_dynamic_path_plausibility_result.md
d12_local_check_record.md
d12_close_record.md
d12_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair / guard |
| --- | --- | --- |
| wrong baseline | PASS | starts from D9 adapter and D11 accepted interface evidence, not YAML/source edits |
| proxy metric promoted | PASS WITH HARD GUARD | path signs/magnitudes are diagnostic only, not policy or BGS correctness |
| missing stop condition | PASS | stop after fixed representative shock set, watchlist extraction, classification, and records |
| unfair comparison | PASS WITH GUARD | no candidate-family pruning; planning-leading candidate only |
| hidden assumption | PASS WITH DIAGNOSTIC | artificial shocks may generate large paths; classify magnitude risk rather than overclaim |
| stale context | PASS | D11 next boundary and model watchlist were inspected |
| command artifact would not answer question | PASS | extraction includes policy, macro, financial, QE/CBL, and measurement-helper watchlist variables |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D12_DYNAMIC_PATH_PLAUSIBILITY_AND_OBSERVABLE_GUARD_AUDIT_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| shocks `-1.40`, `-1.45`, `-1.50`, `-1.75` | D11 threshold and D10 stronger-binding row | diagnostic grid | shock set too narrow | includes nonbinding, first-binding, binding, and stronger-binding cases |
| horizon/check-ahead `32` | D11 robustness pass | reviewed diagnostic horizon | still not economic IRF horizon | non-claim; only path plausibility classification |
| watchlist variables | D11 boundary and D9 model block inspection | reviewed diagnostic watchlist | misses a hidden explosive variable | also record max abs over all endogenous variables |
| magnitude caution | D10/D11 large path magnitudes | required guard | path audit accidentally becomes policy interpretation | classify magnitude risk and stop before IRF claims |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are representative D12 dynamic paths and observable/helper variables interpretable enough for further runtime debugging? |
| exact baseline/comparator | D11 found a stable threshold: no binding through `-1.40`, first binding at `-1.45`, binding at `-1.50`; D12 compares paths across `-1.40`, `-1.45`, `-1.50`, `-1.75`. |
| primary criterion | parser/Dynare exit 0; intended shock injection; path summary extracted for watchlist variables; no unexplained explosive/helper/observable guard blocker. |
| veto diagnostics | source `.mod` or YAML edit; hidden equation edits; missing logs/results; shock injection regression; treating path audit as BGS/policy correctness. |
| explanatory diagnostics | min/max/final values for watchlist variables, all-variable max absolute path value, location of largest response, binding count, clamp error, measurement-helper and QE/CBL guard behavior. |
| not concluded even if pass | no branch truth, no singleton corrected model, no final BGS model, no QE transmission validation, no policy IRF validation, no pydsge validation, no estimation readiness, no BGS correctness. |
| artifact | D12 package listed above. |

## Watchlist

Core policy/ZLB:

```text
rn r eps_r x_bar
```

Macro and policy-rule inputs:

```text
Pi y_gap y yf rd rk rb q i k c y l w dy dc di dw
```

Financial block:

```text
n nn lev kb bb qb excessreturnkb excess_return_k excess_return_b
```

QE/CBL and observable/helper guard:

```text
cbl eps_qe_b eps_qe_b_GDP eps_qe_k eps_qe_k_GDP qe_all
```

## Forbidden Actions

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_L64C_AUTHORING
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM_BEYOND_D12_CLASSIFICATION
```

## Execution Steps

1. Create D12 package.
2. Generate isolated `.mod` copies from the D9 adapter for shocks `-1.40`, `-1.45`, `-1.50`,
   `-1.75`, all with horizon/check-ahead 32 and D9 two-period shock-block repair.
3. Run parser and bounded Dynare/OccBin for each member.
4. Extract path summaries for the watchlist plus the all-variable maximum absolute response.
5. Extract period-by-period path values for the watchlist.
6. Classify sign, magnitude, observable/helper guard, QE/CBL, and all-variable max-response risks.
7. Write result, local check, close record, senior PI readout, and next boundary.
8. Use Claude as read-only reviewer if the path classification is ambiguous or proposed as a major
   stopping decision.
9. Update master row `0.859CZ`.
