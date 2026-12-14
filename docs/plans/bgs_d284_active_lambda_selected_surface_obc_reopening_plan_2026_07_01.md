# BGS D284 Active-Lambda Selected-Surface OBC Reopening Plan

Date: 2026-07-01

## Objective

Test whether the D279--D282 active-lambda paper-shadow surface changes the
official-mask exact-OBC blocker enough to reopen structural QE/CBL effect-size
validation.

D263 and D174 block structural effect-size claims for the older B16/D246-style
official-mask counterfactual lane. D283 made the D279--D282 active-lambda
paper-shadow surface the current surface-of-record for the next scientific
gates. D284 asks a narrower question: if the accepted D151 official-mask shock
paths are replayed under the active-lambda selected surface, with
`lambda_CBL=0.149` inserted into the active 46-parameter vector, do the
no-exact-candidate OBC events disappear?

Endpoint:

```text
D284_ACTIVE_LAMBDA_SELECTED_SURFACE_EXACT_OBC_REOPENED
D284_ACTIVE_LAMBDA_SELECTED_SURFACE_OBC_STILL_BLOCKED
D284_ACTIVE_LAMBDA_SELECTED_SURFACE_OBC_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the active-lambda selected surface remove the official-mask no-exact-candidate OBC blocker, or does the blocker transfer to the selected surface? |
| baseline/comparator | D153/D157/D174/D263 old official-mask exactness evidence; D279--D282 active-lambda surface-of-record; D151 ranked official-mask shock paths. |
| primary criterion | For ranks 0--3 and official masks, the active-lambda nonlinear pydsge transition replay has finite paths and zero flagged official-mask events at the strongest bounded horizon, or an accepted comparator route exists. |
| veto diagnostics | Any official-mask event with nonzero OBC flag and zero exact candidate under strongest bounded horizon; nonfinite active-lambda paths; wrong parameter dimension/order; treating transferred D151 paths as fresh selected-surface posterior extraction; treating finite arrays as structural effect-size validation. |
| explanatory diagnostics | Source-default and stronger horizon flag counts, zero-exact-candidate counts, best violation scores, dominant violated inequality, source-vs-stronger path deltas, and parameter mapping rows. |
| not concluded | No publication-grade convergence, no final BGS truth, no appendix I--L robustness replication, no structural effect-size validation if flags remain, no paper-error claim. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d284_active_lambda_selected_surface_obc_reopening_2026_07_01/`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D279--D282 active-lambda surface | D283 surface-of-record update | current best selected surface for final-scientific gates | could be only a likelihood/posterior surface, not transition-ready | prepare the same pydsge model with `linear=False` and record `lks`/matrix shapes | reviewed hypothesis |
| insert `lambda_CBL=0.149` into D151 45-parameter paths | D279 fixed-low mode and D281 parameter-order probe | conservative bridge from accepted D151 official-mask paths to active 46-parameter surface | not a fresh active-lambda posterior extraction; could understate selected-surface uncertainty | write parameter mapping table and nonclaim | diagnostic only |
| ranks 0--3 | D151/D153/D157 continuity | exact comparison to old blocker and bounded runtime | not full posterior population | explicit nonclaim and future extraction route if needed | bounded baseline |
| horizons `(3,16)`, `(4,32)`, `(6,64)` | D157 exactness ladder | tests whether the old blocker survives the same stronger search on the active surface | larger horizons are not source defaults and may still not prove exactness | source/default and strongest rows are separated | diagnostic ladder |
| official cumulative masks | D153 author-code mask reconstruction | exact target of current effect-size blocker | wrong mask object would make the test irrelevant | reuse D153 mask builder and record mask manifest | reviewed baseline |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D284 starts from D283 selected surface and D153/D157 exactness machinery; it does not treat older D246 results as selected-surface proof. |
| proxy promotion | PASS: finite paths or short-chain posterior evidence cannot validate OBC; exact candidate counts are the gate. |
| hidden parameter mismatch | PASS: D284 requires a 45-to-46 parameter mapping table and fails on any unexpected ordering. |
| stale OBC conclusion | PASS: D284 reruns the OBC exactness question on the active-lambda nonlinear transition surface before transferring the old blocker. |
| artifact-answer mismatch | PASS: outputs are exactness/event/path-delta tables and a blocker/reopening verdict, not a governance-only packet. |
| overclaim | PASS: if the active-lambda path remains flagged, final scientific replication remains blocked; if it clears this diagnostic, larger posterior/effect-size gates still remain. |

Audit verdict:

```text
D284_PLAN_AUDIT_PASS_FOR_ACTIVE_LAMBDA_SELECTED_SURFACE_OBC_REOPENING_TEST
```

## Work Order

1. Create the D284 package-local output directory and manifest.
2. Load the D281 active-lambda pydsge setup, then prepare nonlinear OBC
   transitions with `prep_estim(..., linear=False)`.
3. Verify active parameter names and insert `lamb_cbl=0.149` into each D151
   45-dimensional parameter vector.
4. Reuse D153 official cumulative masks and D151 rank 0--3 shock paths.
5. Run source-default and stronger bounded exact-candidate diagnostics.
6. Write selected-surface summary/event/path-delta tables, parameter-map table,
   result JSON, phase result, gap ledger update, senior-PI readout, and node
   card.
7. If exact OBC remains blocked, continue final scientific replication through
   the next independent lane rather than asking for PI supervision.

## Required Command

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d284_active_lambda_selected_surface_obc_reopening_2026_07_01/run/d284_active_lambda_selected_surface_obc_reopening.py --draws 4
```

## Forbidden

- Source YAML/data/model/package edits.
- Upstream pydsge edits.
- Unbounded posterior/MCMC.
- Final BGS truth, paper-error, or structural QE/CBL effect-size claims unless
  later final gates pass.
- Treating D151 transferred paths as fresh active-lambda posterior extraction.
