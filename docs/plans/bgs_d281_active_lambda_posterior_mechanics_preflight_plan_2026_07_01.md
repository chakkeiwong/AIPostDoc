# BGS D281 Active-Lambda Posterior Mechanics Preflight Plan

Date: 2026-07-01

## Objective

Run a bounded posterior-mechanics smoke diagnostic on the D279/D280 active
paper-shadow `lambda_CBL` surface.

D281 asks whether this newly bridged active-lambda candidate can support moving
posterior mechanics, and whether `lambda_CBL` behaves like an estimable
parameter or is effectively pulled to the lower boundary.

Endpoint:

```text
D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_PASS_WITH_LIMITS
D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_BOUNDARY_BLOCKED
D281_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D279/D280 active-lambda paper-shadow surface support finite moving posterior mechanics without immediate boundary collapse of `lambda_CBL`? |
| baseline/comparator | D279 finite pydsge/profile diagnostics, D280 clean pydsge/Dynare bridge, D258 restricted D246 posterior diagnostic. |
| primary criterion | 46-dimensional pydsge setup finite; finite starts; short ensemble sampler has accepted moves and acceptance fraction at least `0.02`; `lambda_CBL` posterior median remains above `0.02`; at least 5 percent of samples remain above `0.05`. |
| veto diagnostics | missing D279/D280 artifacts; nonfinite setup; finite-start failure; no accepted moves; acceptance below floor; `lambda_CBL` quantiles indicate boundary collapse. |
| explanatory diagnostics | chain summary, parameter quantiles, `lambda_CBL` boundary share, best log probability, rough autocorrelation time, backend path. |
| not concluded | No publication-grade convergence, no final BGS truth, no exact OBC validation, no headline QE/CBL replication, no paper-error claim. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D281 uses only the D279/D280 active-lambda surface, not older fixed-lambda surfaces. |
| proxy metric drift | PASS: short-chain movement can only nominate or block mechanics; it cannot certify posterior convergence. |
| hidden assumption | PASS: the source gamma prior is still treated as a hypothesis and boundary diagnostics are promotion vetoes. |
| unfair comparison | PASS: D258 restricted D246 is context only; D281 does not claim dominance over D246. |
| missing stop condition | PASS: mechanics pass, boundary block, or runtime block are explicitly separated. |
| artifact irrelevance | PASS: artifacts directly answer active-lambda posterior mechanics and boundary behavior. |

Audit verdict:

```text
D281_PLAN_AUDIT_PASS_BOUND_ACTIVE_LAMBDA_POSTERIOR_MECHANICS_SMOKE
```

## Work Order

1. Copy D279 YAML/data/mode artifacts.
2. Initialize the D279 pydsge model and fixed Dynare measurement covariance.
3. Verify raw active-lambda mode components are finite.
4. Build finite starts around the D279 fixed-low mode.
5. Run a bounded ensemble smoke sampler.
6. Write chain summary, parameter summary, `lambda_CBL` boundary diagnostics,
   phase result, node card, gap ledger, and senior-PI readout.

## Forbidden

- Source YAML/data/model edits.
- Treating the short chain as convergence or final posterior evidence.
- OBC/effect-size/headline replication claims.
- Paper-error claims.
