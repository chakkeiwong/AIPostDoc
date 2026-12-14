# DCM-HH-PORTFOLIO-C55-C56-NO-ARBITRAGE

Status: `documented_candidate_model_pending_claude_review`
Source operation: OP-134
Target chapter: Household block

## Scope

This candidate component documents the household portfolio no-arbitrage pair C.55/C.56 in the RANK
model.

## Equation Inventory

- C.55: capital-asset portfolio condition.
- C.56: government-bond portfolio condition.
- YAML lines 33-35: `pac*KH*kh` and `pac*BH*bh` equations.

## Assumptions

- household chooses current asset stocks subject to quadratic portfolio adjustment costs;
- risky returns enter with future timing;
- the deposit return is the local opportunity cost;
- `pac` is the shared adjustment curvature candidate.

## Known Blockers

- exact primitive differentiation packet;
- return/deposit timing audit across candidate `.mod` branches;
- asset-specific versus shared curvature convention;
- RANK/H2M extension outside this candidate.

## `.mod` Disposition

This candidate is a timing and equation-shape input for diagnostic branches only. It does not
promote parse, residual, steady-state, determinacy, OBC, data, or likelihood badges.

## Falsification Rule

Demote this candidate if branch-level timing inspection shows the YAML lead/lag convention conflicts
with the primitive household FOC under the declared deposit-settlement convention.
