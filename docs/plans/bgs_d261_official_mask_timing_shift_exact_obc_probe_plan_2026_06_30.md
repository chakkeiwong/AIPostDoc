# BGS D261 Official-Mask Timing-Shift Exact-OBC Probe Plan

Date: 2026-06-30

## Objective

Test the closest plausible delta for the open OBC/effect-size blocker: whether
the official cumulative policy masks fail exact-OBC validation because the
shock-mask timing is offset by one or two quarters.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| repeating D199 regeneration | PASS: D261 does not recompute headline quantities; it only probes exact-OBC timing. |
| treating a timing improvement as structural validation | PASS: timing-shift pass can nominate a repair node only; it cannot validate effect sizes. |
| inventing a new mask definition | PASS: D261 reuses D153 official-mask definitions and D157 exact-candidate logic. |
| hidden surface drift | PASS: D261 uses the B16 pydsge setup and D151 extracted paths already used by D153/D157. |
| unbounded runtime | PASS: bounded shifts `[-2,-1,0,+1,+2]`, four ranks, source and stronger horizons. |
| source-file edits | PASS: package-local runner only; no YAML/data/model/source edits. |

Audit verdict: execute the bounded timing-shift probe.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do small timing shifts in the official masks remove or materially reduce exact-OBC failures? |
| baseline | D157 official-mask exactness results at shift `0`. |
| primary criterion | A timing shift is a valid repair node only if it reduces official-mask flagged rows and no-exact-candidate events to zero, or nearly zero with a clear source-backed pattern. |
| veto diagnostics | any remaining zero-exact-candidate official event, nonfinite path, or deterioration relative to shift `0`. |
| explanatory diagnostics | flagged-row counts, event counts, best-violation score distribution, dominant dates, and horizon sensitivity. |
| nonclaims | no final OBC validation, no structural effect-size validation, no regeneration closure, no paper-error claim, no full-BGS claim. |
| artifact | D261 package with runner, JSON result, timing summary, event table, phase result, and readout. |

## Method

1. Load the accepted D149/D151 B16 setup.
2. Reuse D153 official-mask shock definitions.
3. For each official mask, construct shifted versions with starts moved by
   `-2`, `-1`, `0`, `+1`, and `+2` quarters, clipped to the sample window.
4. Run D157-style exact-candidate logic at source-default and stronger
   horizons.
5. Classify whether timing shift is a viable next repair node.

## Closure Rule

D261 closes as one of:

- `D261_TIMING_SHIFT_RESCUES_EXACT_OBC_NODE_NOMINATED`;
- `D261_TIMING_SHIFT_DOES_NOT_RESCUE_EXACT_OBC_BLOCKER`;
- `D261_BLOCKED_MISSING_INPUTS`;
- `D261_BLOCKED_RUNTIME_FAILURE`.
