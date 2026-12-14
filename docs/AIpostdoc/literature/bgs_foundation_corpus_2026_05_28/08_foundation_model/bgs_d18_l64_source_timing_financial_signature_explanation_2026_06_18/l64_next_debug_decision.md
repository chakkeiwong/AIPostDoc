# L64 Next Debug Decision

Date: 2026-06-18

## Decision

D18 should not prune L64-B. It should mark L64-B as dynamically stressed and
shift the next debug frontier to a broader branch/runtime plan that preserves
the D17 result.

```text
D18_L64_SOURCE_TIMING_AND_FINANCIAL_SIGNATURE_EXPLANATION_PASS_WITH_LIMITS
D18_L64_DYNAMIC_HOTSPOT_IDENTIFIED
D18_L64A_REMAINS_PLANNING_LEADING_NOT_SOURCE_CERTIFIED
D18_L64B_RETAINED_AS_DYNAMIC_STRESS_AND_PRINTED_SOURCE_BRANCH
D18_L64C_RETAINED_AS_SOURCE_BOUNDARY
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Next Boundary Options

| option | value | risk | D18 recommendation |
| --- | --- | --- | --- |
| L64-only source/code/erratum review | may further adjudicate the sign/timing branch | could stall if no new source evidence exists | useful but not enough alone |
| all-eight interaction OccBin ladder | tests whether L64 stress interacts with L68/EQ8 corners | more runtime and more tables | recommended next if bounded |
| investment-shock EQ8 discriminator | tests EQ8, which was silent under `e_r` | important later | defer until L64 hotspot is documented in all-eight context |
| immediate candidate pruning | tempting after D17 | violates branch discipline | forbidden |

## Recommended Next Boundary

```text
BGS_D19_ALL_EIGHT_OCCBIN_INTERACTION_LADDER_WITH_L64_HOTSPOT
```

Purpose:

```text
Run a bounded all-eight OccBin interaction ladder using the D17 adapter and
D15 scaling contract, with L64 hotspot fields highlighted, to see whether the
L64 financial-signature split persists or interacts with L68/EQ8 corners.
```

The D19 plan should keep the shock set small and should classify candidates
only as dynamic-signature groups, not as true/false branches.
