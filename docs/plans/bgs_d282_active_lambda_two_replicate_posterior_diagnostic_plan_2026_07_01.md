# BGS D282 Active-Lambda Two-Replicate Posterior Diagnostic Plan

Date: 2026-07-01

## Objective

Run two independent bounded posterior replicates on the D279/D280/D281
active-lambda paper-shadow surface:

- `NU_CBL = 0`;
- contemporaneous incentive row with `lambda_CBL * cbl`;
- source gamma prior restored for `lambda_CBL`;
- clean one-point pydsge/Dynare bridge established by D280;
- finite moving active-lambda smoke established by D281.

D282 asks whether the D281 result is reproducible across two independent seeds
and whether `lambda_CBL` remains away from the zero boundary in both replicates.

Endpoint:

```text
D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_SUPPORT_WITH_LIMITS
D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_BOUNDARY_BLOCKED
D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_COHERENCE_BLOCKED
D282_ACTIVE_LAMBDA_TWO_REPLICATE_POSTERIOR_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do two independent active-lambda posterior replicates show finite, moving, same-neighborhood posterior mechanics with `lambda_CBL` away from the zero boundary? |
| baseline/comparator | D281 active-lambda smoke: acceptance `0.2242`, `lambda_CBL` median `0.1482`, q95 `0.1584`; D258 restricted D246 two-replicate structure as a diagnostic template. |
| primary criterion | Two independent replicates; all log probabilities finite; accepted moves in each replicate; acceptance fraction at least `0.05`; best log-probability spread at most `10`; watched-parameter median spread at most `2.5` pooled standard deviations; each replicate has `lambda_CBL` median at least `0.02` and q95 at least `0.05`. |
| veto diagnostics | missing D279/D280/D281 artifacts; wrong dimension; nonfinite raw setup; no accepted moves; acceptance below floor; best-log-probability spread too large; watched-parameter spread too large; `lambda_CBL` boundary collapse in either replicate. |
| explanatory diagnostics | backend paths, finite-start table, replicate summaries, parameter summaries, watched-spread table, lambda boundary table, rough tau, runtime cost. |
| not concluded | No publication-grade convergence, no final BGS truth, no exact OBC validation, no QE/CBL headline/effect-size validation, no Appendix I-L robustness closure, no paper-error claim. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d282_active_lambda_two_replicate_posterior_diagnostic_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D282 uses the same active-lambda D279 inputs and D281 setup route, not older fixed-lambda or restricted D246 inputs. |
| proxy metric drift | PASS: D282 can support a diagnostic active-lambda posterior lane only; it cannot certify publication-grade convergence or final BGS truth. |
| hidden assumption | PASS: source gamma prior is still a hypothesis; lambda boundary behavior is a promotion veto, not an afterthought. |
| unfair comparison | PASS: D258 is used only as a diagnostic template. No claim of dominance over D246 is made by this run. |
| missing stop condition | PASS: runtime, boundary, coherence, and support-with-limits endpoints are separated. |
| artifact irrelevance | PASS: D282 artifacts directly answer independent replicate stability and active-lambda boundary behavior. |
| under-budgeted long run | PASS: D281 cost about 18 minutes for 96 steps. D282 default is two 192-step replicates, expected to be roughly 70-90 minutes in the same environment, within the current 8-hour goal. |

Audit verdict:

```text
D282_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_TWO_REPLICATE_DIAGNOSTIC
```

## Work Order

1. Reuse D281 setup mechanics and D279 active-lambda inputs.
2. Verify D281 pass artifact and D280 bridge artifact exist.
3. Build finite starts for two independent seeds.
4. Run bounded two-replicate ensemble diagnostics.
5. Write replicate, parameter, watched-spread, and lambda-boundary artifacts.
6. Close with support-with-limits, boundary-blocked, coherence-blocked, or runtime-blocked verdict.

## Forbidden

- Source YAML/data/model edits.
- Treating two short replicates as publication-grade posterior convergence.
- OBC, effect-size, headline, Appendix robustness, or paper-error claims.
- Reusing D281's single backend as independent evidence.
