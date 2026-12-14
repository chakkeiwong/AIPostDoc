# REAL-SG300-090: Investment Shock Claim Boundary

Date: 2026-05-19
Operation id: `OP-090`
Selected node: `REAL-C58-C59-JOINT-SHOCK-PLACEMENT-03`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `node_execution`

## Boundary

Admitted:

- YAML source map for C.58 and C.59;
- algebraic simplification of the C.59 shock coefficient after substituting `k_1`;
- diagnostic candidate status for the local C.58/C.59 shock placement.

Blocked:

- full primitive investment-efficiency derivation;
- claim that `eps_i` placement is uniquely correct in the paper;
- implementation-ready real-side block.

## Claim Delta

The real-side chapter can now state a precise target for future derivation rather than a vague
"investment shock" blocker.
