# D33 Validation Contract

Date: 2026-06-18

## Contract Verdict

```text
D33_POLICY_QE_CBL_VALIDATION_CONTRACT_CREATED_WITH_LIMITS
BENCHMARK_EXOGENOUS_QE_CBL_REUSE_AUDIT_NOMINATED
ENDOGENOUS_QE_FEEDBACK_BLOCKED_BY_BENCHMARK_ZERO_FEEDBACK
HEADLINE_QE_DISINFLATION_CLAIM_BLOCKED_PENDING_POSTERIOR_COUNTERFACTUAL_REPLICATION
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
```

## Target Classes

### 1. Benchmark ZLB/OBC Adapter Checks

Source target: BGS distinguishes the notional policy object from the constrained
actual rate. The lower-bound operator applies when the notional object falls
below the bound.

Existing evidence: D23-D24 show binding transitions and clamp errors under the
local Dynare/OccBin adapter.

Allowed conclusion after D34, if the reuse audit passes:

```text
ZLB_ADAPTER_PREVALIDATION_PASSES_FOR_COVERED_DIAGNOSTIC_SHOCKS
```

Forbidden conclusion:

```text
PYDSGE_ZLB_VALIDATED
FULL_POLICY_IRF_VALIDATED
```

### 2. Benchmark Exogenous QE/CBL Local Mechanism Checks

Source target: BGS benchmark has exogenous QE and CBL processes. In the stored
YAML, direct shocks enter `eps_qe_b_GDP`, `eps_qe_k_GDP`, and `cbl`; the
observable layer maps them to central-bank bond purchases, central-bank capital
asset/loan purchases, and liquidity.

Existing evidence: D21 directly shocked `e_qe_b`, `e_qe_k`, and `e_cbl` across
all eight finite candidates.

Allowed conclusion after D34, if the reuse audit passes:

```text
DIRECT_QE_CBL_MEASUREMENT_AND_LOCAL_SIGN_PREVALIDATION_PASSES_FOR_COVERED_SMALL_SHOCKS
```

Forbidden conclusion:

```text
QE_TRANSMISSION_VALIDATED
CBL_POLICY_VALIDATED
HEADLINE_QE_RESULT_REPLICATED
```

### 3. Appendix I Endogenous QE Feedback

Source target: Appendix I introduces endogenous QE rules that react to the
distance between the actual constrained rate and the notional rate at the ZLB.

Default blocker: stored benchmark YAML has:

```text
phi_qeb = 0
phi_qek = 0
```

Therefore benchmark `e_r` policy-shock ladders cannot validate endogenous QE
feedback. They should produce QE feedback silence unless direct QE shocks are
used or the feedback coefficients are activated.

Allowed conclusion now:

```text
ENDOGENOUS_QE_FEEDBACK_NOT_TESTED_IN_BENCHMARK_ZERO_FEEDBACK_RUNS
```

Future activated-scenario work requires a separate plan and must not claim
benchmark replication.

### 4. Headline Quantitative QE Claim

BGS's headline claim is an estimated posterior/counterfactual statement about
QE raising investment/output and lowering inflation/consumption. This target
cannot be validated by local deterministic small-shock diagnostics.

Allowed conclusion now:

```text
HEADLINE_QE_DISINFLATION_CLAIM_OUT_OF_SCOPE_FOR_CURRENT_DEBUG_LADDER
```

Required future evidence:

```text
pydsge or equivalent executable model semantics
data and measurement audit
posterior or accepted counterfactual replication protocol
uncertainty accounting
```

## Next Slice

```text
BGS_D34_SOURCE_TARGETED_POLICY_QE_CBL_VALIDATION_REUSE_AUDIT
```

D34 should not run new Dynare/OBC traces by default. It should first reuse D21,
D23, and D24 to build source-targeted pass/fail tables for:

1. ZLB adapter clamp and binding transition;
2. direct QE observable/sign/orthogonality;
3. direct CBL observable/sign/orthogonality and financial-channel direction;
4. benchmark zero-feedback protection for `e_r` paths;
5. retained all-eight candidate status.
