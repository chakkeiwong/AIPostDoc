# D8 Close Record

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_plan_2026_06_18.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/
```

## Verdicts

```text
BGS_CAND_L64A_L68A_EQ8A_D8_TINY_DYNARE_OCCBIN_SOLVER_SMOKE_COMPLETE_WITH_LIMITS
D8_TINY_DYNARE_OCCBIN_SOLVER_SMOKE_EXIT_0_WITH_LIMITS
D8_SAME_NAME_REGIME_ROW_REPAIR_REQUIRED_AND_APPLIED
D8_OCCBIN_DIFFERENCE_FILE_GENERATED
D8_OCCBIN_SOLVER_CALLED
D8_NO_BINDING_REGIME_DEMONSTRATED
D8_SHOCK_SEQUENCE_NOT_INJECTED_AS_INTENDED
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_PYDSGE_RUN
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS_CLAIM
```

## Main Debug Lesson

The D7 adapter was semantically right but not yet structurally right for full Dynare OccBin. Bind
and relax alternatives for the same regime-dependent equation must share the same `name` tag.
Distinct names made Dynare treat them as two dynamic-only equations and fail preprocessing.

## Remaining Blocker

The D8 smoke did not inject the intended negative monetary-policy shock into the OccBin simulation
path. The saved `oo_.occbin.simul.shocks_sequence` is `0`, and both `piecewise` and `linear` paths
are all zero.

## Next Action

Proceed to D9:

```text
BGS_CAND_L64A_L68A_EQ8A_D9_OCCBIN_SHOCK_SEQUENCE_INJECTION_REPAIR
```

## Non-Claims

```text
NO_BINDING_ZLB_PATH_VALIDATED
NO_POLICY_IRF_VALIDATED
NO_QE_TRANSMISSION_VALIDATED
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_RUNTIME_VALIDATION
NO_BRANCH_TRUTH
NO_SINGLETON_OR_CORRECTED_MODEL
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS
NO_THESIS_PROGRESS
NO_PRODUCT_CAPABILITY
```

