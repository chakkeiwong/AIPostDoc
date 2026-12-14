# DATA-SG300-025: Observation Contract Tool-Design Delta

Date: 2026-05-19
Operation id: `OP-025`
Selected node: `CH-DATA-STATE-ORDER-OBS-MATRIX-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Tool design and data/measurement
Review target: `postdoc_substance`

## Research Question

What tool-design requirement follows from documenting the observation contract candidate?

## Requirement Delta

Requirement id: `TOOL-DOCUMENTED-MEASUREMENT-CANDIDATE-GATE-01`

Needed capability:

- take a YAML observable block, CSV contract, helper definitions, and solved-state manifest;
- emit a documented measurement-candidate record;
- separate diagnostic observation-contract status from production likelihood readiness;
- produce badge rows for direct, lag-helper, lead-helper, QE/OBC, CBL, covariance, and raw-parity
  dependencies.

Acceptance test:

Given the BGS eleven-row observation map and no solved-state manifest, the tool must emit a
documented diagnostic measurement candidate and a no-likelihood certificate. It must reject
production observation matrix and likelihood readiness.

## Claim Delta

The data failure mode becomes an executable tool-design requirement rather than a vague missing
state-order complaint.
