# D9 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D10_OCCBIN_SHOCK_SIZE_REGIME_SANITY_LADDER
```

Purpose:

```text
Now that D9 proves the intended `e_r` shock reaches Dynare OccBin and activates the ZLB under a
large diagnostic shock, run a small isolated shock-size ladder to test whether the binding response
is monotone and numerically interpretable rather than an artifact of one very large shock.
```

Required D10 checks:

```text
use isolated copies only
run predeclared shock magnitudes, for example 0, -0.25, -0.5, -1.0, -1.5, -2.0
record exo_pos, shocks_sequence, min(rn-x_bar), binding-period count, max path magnitude, exit status
classify monotonicity and numerical reasonableness
stop before policy IRF/QE/BGS correctness claims
```

Possible D10 verdicts:

```text
D10_OCCBIN_SHOCK_SIZE_REGIME_SANITY_PASS_WITH_LIMITS
D10_BINDING_THRESHOLD_BRACKETED
D10_NONMONOTONE_OR_NUMERICALLY_UNSTABLE_RESPONSE
D10_SOLVER_FAILURE_AT_PREDECLARED_SHOCK_SIZE
```

Forbidden D10 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS_BEYOND_LADDER_CLASSIFICATION
```

