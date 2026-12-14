# Senior PI Readout

Date: 2026-06-18

## Bottom Line

We continued debugging along Decision 2, but did not jump straight into a fake OBC run.

The current candidate previously had a single constrained-rate placeholder:

```text
r = rn
```

D7 created an isolated adapter that makes the actual OBC/ZLB fork explicit:

```text
slack ZLB:   r = rn
binding ZLB: r = x_bar
bind if:     rn < x_bar
relax if:    rn >= x_bar
```

The Dynare preprocessor accepted this adapter and wrote parse JSON. The JSON shows Dynare created
an OccBin bind indicator and transformed the two rows accordingly.

## What This Means

This is real progress on the debugging path because it turns the OBC boundary from a vague guard
into a concrete isolated adapter surface. It answers: "Can we express the BGS notional/actual rate
distinction in Dynare OccBin-style syntax without breaking parseability?"

Answer:

```text
yes, parser-only, with limits
```

## What It Does Not Mean

It does not mean the ZLB has been solved, that policy simulation is valid, that pydsge agrees with
the Dynare adapter, that `x_bar` is numerically the final correct threshold, or that the BGS model
is debugged.

## Next Debug Boundary

The next scientifically useful block is not another parser check. It is a D7b OBC semantics review
plus minimal solver-smoke plan:

1. audit the `x_bar` threshold and bind/relax inequalities against BGS YAML, BGS Appendix C.80,
   GI/OccBin, and Boehl;
2. decide whether Dynare OccBin or pydsge is the next execution surface;
3. only then run a tiny solver-smoke with a declared shock path and non-claims.

Until that D7b plan exists, this package stops at adapter preflight.

