# Senior PI Readout: D33 Validation Contract

Date: 2026-06-18

## Bottom Line

D33 changes the next debug target from "find the true branch" to "validate
source-visible BGS policy/QE/CBL mechanisms under honest limits."

The most important discovery is simple:

```text
phi_qeb = 0
phi_qek = 0
```

in the stored benchmark YAML. So an `e_r` monetary-policy shock cannot validate
endogenous QE feedback. The endogenous QE rules exist, but the benchmark
feedback coefficients switch them off.

## What We Can Do Next

Before running anything new, reuse the existing D21-D24 tables:

```text
BGS_D34_SOURCE_TARGETED_POLICY_QE_CBL_VALIDATION_REUSE_AUDIT
```

That audit should check:

1. whether D23-D24 validate the local ZLB adapter clamp for covered shocks;
2. whether D21 direct QE shocks move the intended QE observables cleanly;
3. whether D21 direct CBL shocks move liquidity cleanly;
4. whether the financial responses are directionally source-consistent;
5. where the boundary to posterior/counterfactual replication begins.

## What We Still Cannot Claim

```text
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_HEADLINE_QE_DISINFLATION_CLAIM
```

This is progress because it prevents a common failure mode: a run can succeed
while answering the wrong scientific question.
