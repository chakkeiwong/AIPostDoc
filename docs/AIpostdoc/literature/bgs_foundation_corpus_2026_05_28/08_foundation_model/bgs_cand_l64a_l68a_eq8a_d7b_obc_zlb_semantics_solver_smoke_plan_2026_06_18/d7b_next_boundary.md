# D7b Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D8_TINY_DYNARE_OCCBIN_SOLVER_SMOKE
```

Required D8 plan properties:

```text
fresh isolated copy from the D7 adapter
active steady only as solver prerequisite
one surprise monetary-policy shock, initially e_r = -2.0 at period 1
short horizon, initially 8 periods and 8-period check-ahead
capture parser stdout/stderr and Dynare stdout/stderr
inspect whether OccBin outputs exist and whether any binding spell is reported
stop after smoke classification
```

Forbidden D8 overclaims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS
NO_RUNTIME_READINESS_BEYOND_D8_SMOKE
```

If D8 fails, classify the failure as one of:

```text
D8_PARSER_FAILURE
D8_STEADY_PREREQUISITE_FAILURE
D8_OCCBIN_SETUP_FAILURE
D8_OCCBIN_SOLVER_FAILURE
D8_NO_BINDING_SPELL_UNDER_TEST_SHOCK
D8_ENVIRONMENT_FAILURE
```

