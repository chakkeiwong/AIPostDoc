# D16 Decision

Date: 2026-06-18

## Decision

```text
D16_SCALED_PATH_REREAD_PASS_WITH_LIMITS
D16_D12_FINANCIAL_BLOCKER_NARROWED_NOT_REOPENED
D16_NO_SAME_CANDIDATE_MODEL_REPAIR_NOMINATED
D16_BRANCH_PRESERVING_COMPARATOR_NOW_JUSTIFIED
D16_ONE_BRANCH_AWAY_COMPARATOR_BEFORE_ALL_EIGHT_RUNTIME
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Reason

D15 makes the D12 financial magnitude concern interpretable. D16 then checks
the non-financial path groups and finds no immediate same-candidate path-shape
repair blocker in the saved D12 summaries:

- policy/ZLB clamp behavior remains coherent;
- macro and growth-helper magnitudes rise smoothly with shock size;
- QE/CBL guards remain near numerical zero under `e_r`-only shocks;
- the financial group is large but proportional or smoothly tapered under the
  D15 scaling contract.

The next uncertainty is therefore branch dependence, not another
single-candidate reread.

## Next Debug Boundary

```text
BGS_CAND_L64A_L68A_EQ8A_D17_ONE_BRANCH_AWAY_OCCBIN_COMPARATOR_PREFLIGHT_AND_TINY_RUNTIME
```

The first comparator runtime should be narrow:

```text
lead:      cand_l64a_l68a_eq8a
EQ8 flip:  cand_l64a_l68a_eq8b
L68 flip:  cand_l64a_l68b_eq8a
L64 flip:  cand_l64b_l68a_eq8a
```

Use a small representative shock set, preserve the D15 scaling contract, and
stop at diagnostic branch signatures. Do not prune candidates or claim branch
truth.
