# Senior PI Readout: D159 Human Monograph Refresh

Date: 2026-06-29

## What Changed

We produced a new long reader-facing PDF:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d159_human_derivation_monograph_after_exact_obc_block_2026_06_29/bgs_human_derivation_monograph_d159.pdf
```

It is 201 pages. It updates the prior D142 monograph by adding the D153-D158
counterfactual evidence to the actual body of the report.

The main scientific correction is simple:

```text
The author-output counterfactual can be replayed, but the official cumulative
policy masks are not yet validated as exact structural OBC counterfactuals.
```

## Why This Matters

Before D153-D158, the report could be read too charitably as saying:

```text
author-output replay = structural counterfactual validation
```

That is too strong. D159 now separates the claims:

1. The pydsge-Dynare same-surface likelihood bridge is a local implementation
   consistency check.
2. The author-output replay is a stored-output/runtime reproduction check.
3. The exact-OBC check asks whether the lower-bound regime inequalities pass
   for the official cumulative masks.

The third check remains blocked. D153 found pydsge OBC flag 1 for the official
masks, meaning no accepted exact `(l,k)` pair and fallback approximation. D155
and D157 showed that stronger or forced regime paths are materially different,
not only cosmetically different.

## Current Verdict

We can say:

```text
The public author-output path reproduces the reported headline numbers as a
stored runtime object.
```

We cannot yet say:

```text
The reported effect sizes have been independently validated as exact structural
OBC counterfactual effects.
```

We also cannot yet claim a final unique BGS model, a publication-grade posterior
package, or a committee-ready paper-error verdict.

## Remaining Committee-Submission Gaps

The report is now much more honest and readable, but it is still not a final
committee submission. The main remaining gaps are:

1. exact-regime OBC validation or an independent source-faithful
   OccBin/Dynare comparator for the official policy masks;
2. final decision on the active-liquidity/full-54 surface boundary;
3. broader pydsge-Dynare agreement beyond the local raw-mode bridge;
4. publication-grade posterior convergence and moment evidence;
5. known-truth or equivalent correctness testing for the selected final
   candidate;
6. a final integrated report pass that includes code paths, reproduction
   instructions, numerical evidence, and scientific verdict in prose fit for a
   committee.

## Recommended Next Move

The next progress-bearing block should work backward from the final committee
gate. The strongest next technical move is to pursue an exact-regime or
independent OccBin/Dynare comparator for the official cumulative masks while
keeping the active-liquidity and posterior evidence gaps explicitly separate.
