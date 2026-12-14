# D10 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D11_OCCBIN_HORIZON_AND_NEAR_THRESHOLD_ROBUSTNESS
```

Purpose:

```text
Before treating the D10 threshold bracket as a stable debug fact, test whether the bracket and
binding spell survive longer `simul_periods` / `check_ahead_periods` and a tighter near-threshold
grid around `e_r=-1.25` to `-1.50`.
```

Required D11 checks:

```text
use isolated copies only
test at least horizons 8, 16, and 32 for shocks near the threshold
include near-threshold shocks such as -1.30, -1.35, -1.40, -1.45, -1.50
record shock injection, min(rn-x_bar), binding count, first binding period, max path magnitude,
regime history, clamp error, and solver exit
classify whether D10's threshold bracket is horizon-robust or horizon-sensitive
stop before policy IRF/QE/BGS correctness claims
```

Possible D11 verdicts:

```text
D11_HORIZON_AND_THRESHOLD_ROBUSTNESS_PASS_WITH_LIMITS
D11_THRESHOLD_BRACKET_HORIZON_SENSITIVE
D11_NEAR_THRESHOLD_NONMONOTONE_OR_NUMERICALLY_UNSTABLE
D11_SOLVER_FAILURE_AT_LONGER_HORIZON
```

Forbidden D11 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS_BEYOND_ROBUSTNESS_CLASSIFICATION
```

