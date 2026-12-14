# D156 Remaining Blockers To Committee Submission

## Blocker 1: Official Counterfactual Effect Sizes Are Not Validated

D152 proves the official cumulative masks run. D153-D155 show why this is not
enough.

The official masked rows are finite but flagged. Under source-default horizons,
D153 found 41 pydsge OBC flag events, all flag code `1`, and every flagged event
had zero exact `(l,k)` candidate pairs. D155 then showed that forcing the closest
regime can produce large path differences; the largest plotted-variable delta
was about `102.26` for investment in rank 3 under the `no_e_r_from_2007Q4`
mask.

This blocks final counterfactual effect-size claims.

## Blocker 2: No Exact OBC Comparator Yet

The current pydsge package gives finite fallback paths, but we do not yet have a
separate exact-regime validation or Dynare/OccBin comparator for the official
masked BGS paths.

The next serious code goal is:

```text
D157 exact OBC comparator or explicit approximation-only final-report lane
```

## Blocker 3: Report Must Be Rewritten Around The Narrowed Evidence

The final report cannot say "we replicated BGS counterfactuals." It can say:

```text
We reproduced the author-code pydsge counterfactual runtime path, but the
official cumulative counterfactual effect sizes remain blocked as structural
claims because the OBC solver reports no-exact-solution flags and the closest
regime diagnostic is materially different.
```

That language must be integrated into the human-readable report, alongside the
derivation chapters and code-modification/code-evidence chapters.

## What Does Not Require Senior PI Input Right Now

- Continue writing the final report with the narrowed nonclaim boundary.
- Build a D157 exact-regime/comparator plan.
- Add the D153-D156 evidence to git tracking.

## What Would Require Senior PI Input

- Whether to invest in a larger exact OBC/Dynare/OccBin comparator.
- Whether the final committee report should stop at "author-code runtime
  reproduction with blocked structural counterfactuals" or continue trying to
  validate counterfactual effect sizes.
