# DCM-OBC-C80-SEMANTICS-PORTFOLIO

Status: `documented_candidate_model_pending_claude_review`
Source operation: OP-156
Target chapter: Policy, QE, and OBC/runtime

## Scope

This candidate documents the lower-bound semantics portfolio around C.40/C.80 and YAML's constraint
block.

## Inventory

- paper C.40 nonlinear max rule;
- paper C.80 linearized shadow-rate max rule;
- YAML `rn` policy rule and `constraint: r=rn`;
- YAML `x_bar` parafunc;
- iteration-9 diagnostic branches for literal max, product-zero, and placeholder worlds.

## Assumptions

- paper max and YAML placeholder are different layers of the same intended OBC object;
- pydsge-style runtime semantics are plausible but not validated in this run;
- product-zero requires inequality metadata before it can represent max semantics.

## Known Blockers

- no runtime inspector output;
- no pydsge execution in this run;
- no solved branch with OBC regimes;
- no likelihood/filter integration.

## `.mod` Disposition

The iteration-9 `.mod` files are diagnostic fixtures only. No branch is runtime-ready or
implementation-ready.

## Falsification Rule

Demote if runtime/source inspection shows YAML `constraint: r=rn` is not a placeholder for the lower
bound, or if a better source witness contradicts the current paper/YAML/pydsge-layer separation.

## Forbidden Claims

No corrected policy block, no OBC runtime readiness, no likelihood readiness, and no implementation
readiness.
