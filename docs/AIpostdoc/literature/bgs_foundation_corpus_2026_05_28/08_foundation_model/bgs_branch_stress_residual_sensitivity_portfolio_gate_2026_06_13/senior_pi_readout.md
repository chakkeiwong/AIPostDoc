# Senior-PI Readout

Date: 2026-06-13

## Bottom Line

The branch-stress portfolio is now real enough to inform the next runtime decision. We built
isolated Dynare comparator files for `BASE-A`, `L64-B`, `L68-B`, and `EQ8-B`, ran parser checks and
`resid(1);` only, and classified targeted nonzero residual probes.

## What We Learned

| branch | result |
| --- | --- |
| `L64-B` | parser/resid accepted; the line-64 SDF residual flips sign relative to `BASE-A` under the L64 probe |
| `L68-B` | parser/resid accepted; the entrant net-worth row becomes nonzero under the L68 total-vs-bank-held probe |
| `EQ8-B` | parser/resid accepted; sticky/flex capital-law residual magnitudes differ from `BASE-A` under the investment-shock probe |
| `L64-C` | correctly not authored as a fake third `.mod`; it remains a source/timing fallback boundary |

## What This Means

The retained branch alternatives are mechanically distinguishable and can be carried as residual-only
comparators. That is useful: we are no longer staring at an all-zero homogeneous baseline and
pretending it teaches us branch economics.

The result does not tell us which branch is true. It also does not validate a steady state,
determinacy, simulation, empirical replication, or a corrected BGS model.

## Recommended Next Step

```text
BGS_BRANCH_STRESS_INTERPRETATION_AND_NEXT_RUNTIME_GATE_SELECTION
```

This should be a decision package, not a broad debugging run. It should decide whether the next
runtime frontier is a very narrow `check` gate for `BASE-A` plus retained comparator obligations, or
whether source-led derivation repair should happen first for L64/L68/EQ8.

## Non-Claims

```text
No branch truth.
No BGS correctness.
No singleton/corrected model.
No steady/check/determinacy evidence.
No simulation or empirical claim.
No executable/runtime readiness claim.
```
