# D15 Next Boundary

Date: 2026-06-18

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D16_SCALED_PATH_PLAUSIBILITY_REREAD_OR_BRANCH_COMPARATOR_DECISION
```

Purpose:

```text
D15 narrows the D12 financial magnitude blocker to a diagnostic scaling and
normalization issue. The next step should reread the scaled D12 paths as a
whole and decide whether the candidate is ready for a branch-preserving
comparator step, or whether another targeted no-new-runtime path reread is
needed first.
```

Required D16 checks:

```text
use D15 scaling contract for all financial variables
inspect D12 policy, macro, financial, QE/CBL, and growth-helper summaries
separate actual rate r from notional rate rn
decide whether the scaled path shape is readable enough for branch comparison
state whether any remaining blocker is model repair, branch comparator, shock
scale, or just non-claim boundary
preserve all eight finite candidates unless a later source-grounded comparator
justifies pruning
```

Forbidden D16 claims:

```text
NO_YAML_EDIT_WITHOUT_NEW_PLAN
NO_SOURCE_MOD_EDIT_WITHOUT_NEW_PLAN
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
```
