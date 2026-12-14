# L64 D17 Signature Explanation

Date: 2026-06-18

## D17 Facts

D17 compared the planning-leading candidate with the one-branch L64-B flip
under identical OccBin diagnostics:

```text
lead: cand_l64a_l68a_eq8a
L64B: cand_l64b_l68a_eq8a
shocks: m145=-1.45, m175=-1.75
horizon/check-ahead: 32/32
```

Both branches have the same binding pattern:

```text
m145: 1 binding period
m175: 3 binding periods
```

The L64 split is therefore not a lower-bound-regime-count difference. It is a
financial-block signature difference.

## Lead-Relative Deltas

From `run/lead_relative_branch_deltas.tsv` in the D17 package:

| shock | financial max delta | `mu/abs(shock)` delta | `n/abs(shock)` delta | interpretation |
| --- | ---: | ---: | ---: | --- |
| `m145` | 176.800228279 | 121.931191917 | -6.449322823 | large financial-signature change |
| `m175` | 195.896687539 | 111.940964308 | -6.249073524 | large financial-signature change |

Absolute ratios:

| shock | lead `mu/abs(shock)` | L64B `mu/abs(shock)` | lead `n/abs(shock)` | L64B `n/abs(shock)` |
| --- | ---: | ---: | ---: | ---: |
| `m145` | 75.591675526 | 197.522867443 | 13.730573488 | 7.281250665 |
| `m175` | 73.315099934 | 185.256064242 | 13.246116145 | 6.997042621 |

## Mechanism Explanation

D17 is consistent with the source-side dependency analysis:

1. Under L64-A, shifted `omeg(+1)` contains a negative current deposit-rate
   component. In the row `nu_n = omeg(+1)+rd`, the direct `rd` term and the
   shifted SDF deposit-rate term are complementary.
2. Under L64-B, shifted `omeg(+1)` contains a positive current deposit-rate
   component. The row `nu_n = omeg(+1)+rd` then reinforces rather than
   complements the deposit-rate movement.
3. This changes the financial recursion feeding `nu_n`, `omeg`, `nu_k`, `mu`,
   and `n`. Because D13 showed that `mu` is nearly a one-for-one copy of
   source-normalized `nu_k` under `e_r`-only paths, a sign/timing change that
   pushes the shadow-value recursion can strongly amplify `mu`.

The same binding counts and near-zero clamp errors tell us this is not an
OccBin plumbing artifact. The split appears inside the linear financial block.

## What D17 Does Not Prove

D17 does not prove that L64-A is correct. It proves that L64-B is not an
innocent notation variant for the dynamic financial block under this diagnostic
shock class. A future final decision still needs source/author-code/erratum or
stronger derivation evidence.

## D18 Classification

```text
D18_L64B_DYNAMIC_STRESS_SIGNATURE_EXPLAINED_BY_LOST_TIMING_COMPLEMENT
D18_L64A_PLANNING_LEAD_STRENGTHENED_BUT_NOT_CERTIFIED
D18_L64B_RETAINED_AS_PRINTED_SOURCE_STRESS_BRANCH
D18_L64C_RETAINS_SOURCE_BOUNDARY
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
