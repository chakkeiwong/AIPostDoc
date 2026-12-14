# D11 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D12_DYNAMIC_PATH_PLAUSIBILITY_AND_OBSERVABLE_GUARD_AUDIT
```

Purpose:

```text
D9-D11 have established that the isolated Dynare OccBin ZLB adapter receives the intended `e_r`
shock, binds at the expected lower-bound surface, and has a stable near-threshold diagnostic
classification. The next blocker is not the ZLB interface; it is whether the resulting dynamic
paths and observable/helper variables are interpretable enough to move toward policy or BGS-facing
claims.
```

Required D12 checks:

```text
stay in isolated copies
select a small set of shocks around nonbinding, near-threshold binding, and stronger binding
inspect key model blocks: rn/r/Pi/y_gap/rd/rk/q/i/k/n/lev/cbl/qe variables/observables
record sign/magnitude plausibility and any explosive or unit-incoherent paths
compare against source/delta expectations before any policy IRF language
stop before BGS correctness, policy IRF, QE transmission, pydsge, or empirical claims
```

Possible D12 verdicts:

```text
D12_DYNAMIC_PATH_PLAUSIBILITY_PASS_WITH_LIMITS
D12_DYNAMIC_PATH_MAGNITUDE_OR_SIGN_BLOCKER
D12_OBSERVABLE_GUARD_BLOCKER
D12_REQUIRES_SOURCE_DELTA_REVISIT_BEFORE_MORE_RUNTIME
```

Forbidden D12 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS_BEYOND_PATH_PLAUSIBILITY_CLASSIFICATION
```

