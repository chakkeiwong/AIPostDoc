# DCM-REAL-C68-WAGE-PHILLIPS-TEMPLATE

Status: `documented_candidate_model_pending_claude_review`
Source operation: OP-144
Target chapter: Real side and household bridge

## Scope

This candidate documents the local wage Phillips curve template in C.68/YAML.

## Equation Inventory

- rendered C.68 wage Phillips curve;
- YAML wage Phillips equation;
- YAML `kappa_w` parafunc;
- efficient wage `wh` bridge.

## Assumptions

- wage Calvo rigidity with indexation;
- Kimball labor aggregator curvature;
- wage markup gap is `wh-w`;
- `wh` follows a documented but not finally adjudicated household efficient-wage candidate.

## Known Blockers

- primitive wage reset objective and aggregation;
- final C.57 efficient-wage normalization;
- branch residual/steady-state/determinacy badges;
- joint consistency with price setting and household labor supply.

## `.mod` Disposition

No `.mod` promotion. This candidate is a diagnostic equation-shape and bridge input only.

## Falsification Rule

Demote if the wage reset derivation or C.57 efficient-wage adjudication contradicts the coefficient
ledger or the markup gap.
