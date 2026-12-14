# DCM-BANK-C71-C76-LOCAL-INCENTIVE-NETWORTH

Status: `documented_candidate_model_pending_claude_review`
Source operation: OP-129
Target chapter: Banking mechanism

## Scope

This documented candidate component covers only the local C.71 incentive-constraint expansion and
the local C.76 old-banker net-worth substitution.

## Equation Inventory

- C.71: first-order expansion of the binding incentive-constraint FOC.
- C.76: old-banker net-worth law after bank balance-sheet substitution and growth normalization.

## Assumptions And Closures

- hatted variables are local log deviations or coefficient deviations as specified in the prior
  proposition;
- central-bank liquidity has zero steady state and enters as a level deviation;
- output-normalized YAML coefficients are used after local expansion;
- no branch timing, CBL scaling, or runtime OBC gate is closed here.

## Source/Witness Map

- `/tmp/dynaremcp_qe_bgs_layout.txt:2040-2088`;
- `/tmp/dynaremcp_qe_bgs_layout.txt:2320-2378`;
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:50-68`;
- `nodes/BANK_SG300_126_c71_c76_certified_local_proof_refresh.md`.

## Competing And Rejected Worlds

| World | Status |
| --- | --- |
| local C.71/C.76 component | documented candidate pending review |
| local proof implies whole banking model | rejected |
| C.71/C.76 proof resolves C.75/C.77 | rejected |

## `.mod` Disposition

No `.mod` candidate is promoted. This component supplies expected coefficient targets for future
branch timing and CBL-scale badges.

## Next Tests

1. branch-specific C.71/C.76 timing audit;
2. CBL output-scale and liquidity-state audit;
3. C.75 settlement adjacency audit;
4. C.77 entry-law runtime/source-generation audit;
5. safe residual/steady-state badge tests only when permitted.

## Forbidden Claims

No corrected BGS model, final banking chapter, implementation-ready `.mod`, likelihood readiness, or
paper-error claim follows from this component.
