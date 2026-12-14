# D154 OBC Problem Statement For A Committee Reader

## Plain-English Issue

The BGS counterfactual code path now runs in the local pydsge environment, but
the official cumulative counterfactual masks are not yet publication-grade
scientific evidence.

The reason is precise. pydsge returns finite simulated arrays, but it also
returns OBC flags saying that, for the masked counterfactual paths, it did not
find an exact pair of expected ZLB transition and spell durations satisfying
the regime-equilibrium inequalities at some dates.

This is different from a crash. It is also different from a validated
counterfactual. It is a finite numerical path computed after pydsge falls back
from exact regime matching.

## What D153 Established

Under the source-default horizon used by `prep_estim`, D153 tested 20
rank-mask rows:

| item | result |
| --- | --- |
| rows tested | 20 |
| baseline rows | 4 |
| official cumulative mask rows | 16 |
| finite rows | 20 |
| flagged source-default rows | 16 |
| total source-default flag events | 41 |
| flag code | all 41 were code `1` |
| hard `k_max reached` flag code `2` | 0 |
| exact candidate count at flagged events | 0 for every source-default event |
| first-flag concentration | mostly 2008Q3 and 2008Q4 |

The four baseline rows are flag-free. The flags appear when the official
counterfactual masks are imposed: removing policy-rate shocks from 2007Q4
forward, removing CBL shocks, removing CBL plus QE bond shocks, and removing
CBL plus both QE shocks.

## Why The Flag Matters

Boehl 2021 and Boehl-Strobel 2020 make the expected ZLB transition and spell
duration search part of the rational-expectations OBC solution. The method is
not just "simulate a finite path." It requires a duration pair that satisfies
the equilibrium inequalities.

pydsge's code similarly returns a flag when exact regime search fails. In the
installed package source, `simulate` returns this flag object, and with verbose
output it prints that no OBC solution was found at least once.

The author counterfactual script captures the flag return as `_` and proceeds
to plot and print effect sizes. That is evidence about the author code path,
not evidence that the flagged paths are scientifically valid.

## Current Defensible Claim

We can now say:

> The author-style pydsge counterfactual code path is mechanically reproducible
> on the tested B16 rank paths and returns finite arrays, but the official
> cumulative counterfactual effect sizes remain blocked for publication-grade
> use because all official masked rows carry pydsge OBC no-exact-solution flags.

We cannot yet say:

> The BGS counterfactual effects are replicated, valid, or committee-ready.

## Next Required Scientific Work

The next node should not be another blind runtime branch. It should be a
source-backed OBC repair or defense node:

1. Decide whether finite flagged pydsge paths can be reported only as
   "author-code approximation reproduction" with a warning label.
2. If publication-grade counterfactual effects are required, build an exact
   OBC regime-validation comparator or repair, preferably with a minimal
   Dynare/OccBin or pydsge source-backed path that can prove the masked
   counterfactual has a valid regime sequence.
3. Keep final effect-size tables out of the committee report until one of those
   two routes is explicitly accepted.
