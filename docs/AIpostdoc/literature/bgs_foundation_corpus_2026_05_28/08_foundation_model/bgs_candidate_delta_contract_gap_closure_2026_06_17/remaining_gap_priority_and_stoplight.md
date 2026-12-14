# Remaining Gap Priority And Stoplight

Date: 2026-06-17

## Stoplight Legend

| color | meaning |
| --- | --- |
| GREEN | Can be carried into a later debug contract as an explicit known condition. |
| YELLOW | Must be stated in the debug contract and may become a blocker depending on the debug target. |
| RED | Blocks the next debug contract unless repaired or explicitly scoped out. |

## Stoplight Table

| item | stoplight | reason | next action |
| --- | --- | --- | --- |
| finite eight-candidate family | GREEN | All candidates exist as board state and passed first ladder; no candidate killed. | Carry all eight in the contract; debug planning-leading candidate first only with fallback policy. |
| planning-leading `cand_l64a_l68a_eq8a` | GREEN WITH LIMITS | Strongest planning evidence, not truth. | Use as first debug target only if the debug contract preserves alternatives. |
| `L64-C` | YELLOW | Important source-boundary item, but not a precise executable equation. | Keep in report and debug-contract boundary; do not author unless new source evidence or parameterized contract appears. |
| Round 9 post-C.96 witness families | GREEN after this package | Now mapped into common candidate obligations. | Future debug contract must include the witness-family fields. |
| flex block/output gap | RED if omitted, GREEN if carried | Output gap cannot be source-faithfully defined from sticky Appendix C alone. | Must be present or transformed before policy-rule debug. |
| observables and helper rows | YELLOW | Needed for empirical/measurement interpretation, less central for structural branch debugging. | Carry as measurement/helper obligations; no empirical claim. |
| parafunc/steady-state formulas | YELLOW | Useful but not proof; can affect initialization and bank coefficients. | Classify copy/transform/no-proof status before stronger runtime interpretation. |
| CBL/liquidity level-vs-log convention | YELLOW | Can affect bank equations and observables; not one of the eight binary branches. | State convention and diagnostic in debug contract. |
| C62 capital return and effective-capital notation | YELLOW | Can affect capital-return interpretation and EQ8 downstream consequences. | Include dependency map before strong capital-return claim. |
| bond coefficient C.47/C.79 | YELLOW | Coefficient naming/timing can corrupt bond-return row if ignored. | Preserve coefficient caution; verify before final model report. |
| deposit/risk-premium scaling C.52-C.54 | YELLOW | Common scaling/notation risk. | Add scaling note before final report or empirical contract. |
| GI `Q_1` method-detail gap | GREEN for candidate contract, YELLOW for method chapter | Not a direct candidate-family blocker. | Add if claiming complete GI/OccBin derivation. |
| immediate runtime/debugging | RED now | Contract exists, but debug authorization is a separate scientific/runtime decision. | Next possible step is a separately authorized debug contract, not silent runtime. |

## Biggest Remaining Gaps

The remaining blockers are not "we have no candidate." The current blockers are:

1. We still cannot honestly collapse eight candidates to one final BGS model.
2. A future debug run must include the post-C.96 full-system obligations; an Appendix-C-only run is not enough.
3. `L64-C`, CBL/liquidity convention, OBC/ZLB semantics, observables, and parafunc normalizations must remain visible guards.
4. C62/effective-capital notation and EQ8 normalization still need careful derivation treatment before strong capital-return/capital-law claims.

## Stoplight Verdict

```text
CONTRACT_LAYER_GREEN_WITH_LIMITS
DEBUG_AUTHORIZATION_LAYER_YELLOW_TO_RED_PENDING_SEPARATE_CONTRACT
FINAL_MODEL_LAYER_RED
FINITE_FAMILY_REPORT_LAYER_GREEN_WITH_LIMITS
```

