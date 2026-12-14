# BGS Candidate D11 OccBin Horizon And Near-Threshold Robustness Plan

Date: 2026-06-18

Master-program row: `0.859CY`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate `cand_l64a_l68a_eq8a` after
D10 bracketed the diagnostic ZLB binding threshold between `e_r=-1.25` and `e_r=-1.50`.

D11 tests whether that bracket and the clamp behavior are robust to a tighter near-threshold grid
and longer `simul_periods` / `check_ahead_periods`.

## Scientific / Engineering Question

Is the D10 threshold bracket an artifact of the short eight-period smoke horizon, or does the
near-threshold OccBin binding classification remain stable when horizons are extended to 16 and 32?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D10 result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/d10_shock_size_regime_sanity_result.md` |
| D10 table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/run/ladder_results.tsv` |
| Claude D9/D10 review | `docs/plans/reviews/bgs_d9_d10_occbin_debug_2026_06_18/claude_review.md` |
| D9 adapter | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d9.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
near_threshold_horizon_manifest.tsv
run/
run/logs/
run/near_threshold_horizon_results.tsv
d11_horizon_near_threshold_robustness_result.md
d11_local_check_record.md
d11_close_record.md
d11_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair / guard |
| --- | --- | --- |
| wrong baseline | PASS | starts from D9 adapter and D10 threshold result, not source YAML or source `.mod` |
| proxy metric promoted | PASS WITH HARD GUARD | threshold robustness is adapter diagnostic evidence only |
| missing stop condition | PASS | stop after fixed grid x horizon table and classification |
| unfair comparison | PASS WITH GUARD | no finite-candidate pruning; planning-leading candidate only |
| hidden assumption | PASS WITH DIAGNOSTIC | horizon 32 may still be too short for economics; D11 only checks robustness of D10 fact |
| environment mismatch | PASS WITH GUARD | same Dynare 5.0/Octave environment as D9/D10 |
| command artifact would not answer question | PASS | result table records shock, horizon, injection, binding status, clamp error, and path magnitudes |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D11_OCCBIN_HORIZON_NEAR_THRESHOLD_ROBUSTNESS_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| shocks `-1.25, -1.30, -1.35, -1.40, -1.45, -1.50` | D10 bracket | diagnostic grid | true threshold between grid points | inspect monotone min gap and binding count |
| horizons `8, 16, 32` | D10 next boundary / Claude recommendation | diagnostic ladder | still insufficient for economics | non-claim; classify only adapter robustness |
| same value for `simul_periods` and `check_ahead_periods` | Dynare OccBin smoke convention | convenience diagnostic | check-ahead too short or too long | record solver exits and regime histories |
| D9 two-period shock block | D9 repair | reviewed default | period-2 zero affects dynamics | fixed across all runs |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D10 near-threshold bracket remain stable across horizons 8, 16, and 32? |
| exact baseline/comparator | D10 bracket: no binding at `-1.25`, first binding at `-1.50` under horizon 8. |
| primary criterion | all successful runs have intended `e_r` injection or zero-shock semantics as applicable; near-threshold `min(rn-x_bar)` is monotone in shock size for each horizon; binding threshold does not shift wildly across horizons. |
| veto diagnostics | source `.mod` or YAML edit; hidden equation edits; missing logs/results; shock injection regression; treating robustness as BGS/policy correctness. |
| explanatory diagnostics | parser/Dynare exit, `exo_pos`, shock sequence, horizon, `min(rn-x_bar)`, binding count, first binding period, max path magnitude, clamp error, regime history. |
| not concluded even if pass | no branch truth, no singleton corrected model, no final BGS model, no QE transmission validation, no policy IRF validation, no pydsge validation, no estimation readiness, no BGS correctness. |
| artifact | D11 package listed above. |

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
NO_EXECUTABLE_READINESS_CLAIM_BEYOND_D11_CLASSIFICATION
```

## Execution Steps

1. Create D11 package.
2. Generate isolated `.mod` copies from the D9 adapter for shocks:
   `-1.25, -1.30, -1.35, -1.40, -1.45, -1.50` and horizons `8, 16, 32`.
3. Use D9 two-period shock-block format for every run.
4. Patch only `occbin_solver(simul_periods=<h>, simul_check_ahead_periods=<h>)` per horizon.
5. Run parser and bounded Dynare/OccBin for each member.
6. Extract standardized metrics into `run/near_threshold_horizon_results.tsv`.
7. Classify horizon robustness, near-threshold monotonicity, clamp behavior, and path magnitude.
8. Write result, local check, close record, senior PI readout, and next boundary.
9. Update master row `0.859CY`.
