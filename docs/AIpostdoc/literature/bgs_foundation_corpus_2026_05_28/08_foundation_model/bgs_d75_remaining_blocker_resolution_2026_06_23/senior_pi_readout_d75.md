# Senior PI Readout: BGS D75

Date: 2026-06-23

## Bottom Line

D75 found a better finite-family sensitivity candidate, but not final BGS truth.

Active `lamb_cbl` still fails. The calibrated-H retest pushed it to about
`1e-6` and reproduced a nonfinite Hessian row/column localized to `lamb_cbl`.

However, fixing `lamb_cbl` at the paper-posterior proxy `0.149` allowed a
stronger restricted candidate: active `phi_y`, `LEV`, `pac`, and `theta`
together. That 45-parameter candidate has finite/PD covariance and a 40-draw
mechanics pass.

## Best New Artifact

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod
```

Its mode is:

```text
local_inputs/d75d_joint/Output/d75d_joint_mode.mat
```

Key values:

```text
phi_y = 0.006968178173500131
LEV   = 3.0837477684048733
pac   = 0.017846651571437697
theta = 0.8151628959949924
lamb_cbl fixed = 0.149
```

## What This Means

D75 suggests the hard issue is not `phi_y`, `LEV`, `pac`, and `theta` jointly.
Those four can coexist once `lamb_cbl` is treated as a fixed near-zero/low
effect parameter. The remaining core blocker is active `lamb_cbl` itself.

## Still Not Claimed

No posterior convergence, no shock/counterfactual replication, no full 54-row
surface, and no unique final BGS truth.

## Next Best Step

Run D76 as a mapping/accounting package for D75-D:

```text
compare D75-D to D74-D63/D74-D64;
refresh parameter/data/observable mapping for the 45-row active set;
check objective-accounting and pydsge restriction semantics;
decide whether D75-D becomes the leading finite-family candidate or a sensitivity appendix.
```

