# BGS D273 Appendix G.6 Expected-Duration Reconstruction Plan

Date: 2026-07-01

## Objective

Continue the final scientific BGS replication goal by attacking the remaining
benchmark-mechanism appendix object after D272: Appendix Figure G.6, the
model-implied expected ZLB durations and selected cross-sectional
distributions.

The goal is not to invent a visual proxy from the observed federal-funds rate.
The goal is to determine whether the expected-duration object can be
reconstructed from the author sampler, extracted smoothed states, and the
pydsge OBC duration machinery.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | The baseline is official Appendix G.6 plus pydsge's OBC `l,k` machinery. A rate-threshold count is not acceptable. |
| proxy metric | A plotted duration series is insufficient unless it is derived from model state and `k_map` or equivalent source-backed duration logic. |
| hidden assumption | The official note says means over 2,000 posterior simulations. A bounded reconstruction with fewer draws is a diagnostic only. |
| stale context | D272 reconstructed a bounded `rdict` with residual/state/parameter arrays. D273 should reuse it rather than rerun extraction first. |
| environment mismatch | Runtime must use the historical Python 3.8 pydsge environment with writable numba/matplotlib cache directories. |
| OBC overclaim | `k_map`/duration diagnostics do not close exact official-mask OBC validation or headline structural effect-size validation. |

Audit verdict: proceed with a smoke-first source-backed probe. If D272 `rdict`
does not contain the right smoothed state representation, write an exact
blocker rather than inventing a duration proxy.

## Evidence Contract

Scientific question:

Can Figure G.6 be regenerated, or at least bounded, using the captured author
sampler and pydsge's model-implied expected-duration machinery?

Baseline/comparator:

- official RES Appendix G.6 text and figure note;
- author public sampler and D270 model output;
- D272 reconstructed `rdict`;
- pydsge `find_lk`, `k_map`, and extracted state/decomposition objects.

Primary criterion:

Produce either:

1. bounded candidate Figure G.6 diagnostics with draw count, state mapping,
   `k_map`/duration semantics, selected dates, and nonclaims; or
2. a source-backed blocker explaining which required state/object is missing.

Veto diagnostics:

- no extracted state array can be mapped to pydsge's OBC state dimension;
- duration values are computed from observed rates instead of model state;
- generated figures are described as exact Appendix G.6 identity;
- the run silently ignores pydsge OBC flags or state-shape mismatches.

Nonclaims:

- D273 does not close exact OBC validation;
- D273 does not validate headline QE/CBL effect sizes;
- bounded candidate G.6 diagnostics are not exact printed Appendix G identity;
- D273 does not choose the final full-BGS surface.

## Execution

1. Inspect D272 `rdict` shapes and pydsge state dimensions.
2. Smoke-test `k_map` on one reconstructed/smoothed state if a valid mapping
   exists.
3. If the smoke passes, run a bounded multi-draw/date duration diagnostic and
   generate candidate G.6-style figures.
4. If the smoke blocks, write a precise D273 blocker and update the final
   scientific blocker ledger.
