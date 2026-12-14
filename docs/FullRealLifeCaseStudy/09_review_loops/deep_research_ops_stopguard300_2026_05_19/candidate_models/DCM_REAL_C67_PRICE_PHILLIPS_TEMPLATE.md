# DCM-REAL-C67-PRICE-PHILLIPS-TEMPLATE

Status: `documented_candidate_model_pending_claude_review`
Source operation: OP-139
Target chapter: Real side

## Scope

This candidate documents the local price Phillips curve template in C.67/YAML.

## Equation Inventory

- rendered C.67 price Phillips curve;
- YAML price Phillips equation;
- YAML `kappa` parafunc.

## Assumptions

- price Calvo rigidity with indexation;
- Kimball aggregator curvature;
- `betabar*gamma` is the local dynamic discount/growth convention used in YAML;
- no primitive reset-price objective is proved here.

## Known Blockers

- source-level reset-price objective;
- full derivation of `kappa`;
- branch residual/steady-state/determinacy badges;
- joint consistency with wage setting and marginal-cost block.

## `.mod` Disposition

No `.mod` promotion. This candidate is a diagnostic real-side equation-shape input.

## Falsification Rule

Demote if a reset-price derivation or branch residual test contradicts the C.67/YAML coefficient
ledger.
