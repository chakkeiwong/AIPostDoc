# DCM-REAL-SIDE-LOCAL-COEFFICIENT-PORTFOLIO-V2

Status: `documented_candidate_model_pending_claude_review`
Source operations: OP-235 to OP-243
Target chapter: Real side

## Scope

This candidate documents the real side as a local coefficient portfolio, not as a final primitive
derivation.

## Components

- C.58 investment Euler shape;
- C.59 capital accumulation/shock placement;
- C.67 price Phillips coefficient target;
- C.68 wage Phillips coefficient target with C.57/`wh` dependency.

## Known Blockers

- primitive investment adjustment-cost proof;
- investment shock normalization;
- reset-price objective/Kimball derivation;
- wage reset/labor-union derivation;
- C.57 efficient-wage normalization;
- implementation badges.

## `.mod` Disposition

Diagnostic component portfolio only. It may inform branch equation-shape checks but does not promote
implementation readiness.

## Falsification Rule

Demote any component whose primitive derivation or branch residual evidence contradicts the local
coefficient target.
