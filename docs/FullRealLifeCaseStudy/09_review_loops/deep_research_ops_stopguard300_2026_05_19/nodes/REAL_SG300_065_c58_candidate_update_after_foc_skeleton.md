# REAL-SG300-065: C.58 Candidate Update After FOC Skeleton

Date: 2026-05-19
Operation id: `OP-065`
Selected node: `REAL-C58-FOC-DERIVE-02`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `documented_candidate_model`

## Candidate Update

`DCM-REAL-C58-LINEAR-INVESTMENT-Q-EULER` remains
`documented_candidate_model_ACCEPT_branch_local`.

## New Support

The candidate now has:

- C.11 capital accumulation source witness;
- printed nonlinear capital-producer FOC witness;
- first-order skeleton explaining why C.58 has lagged investment, expected future investment, and
  Tobin's q;
- q-loading algebra boundary and MathDevMCP parser gap.

## Remaining Blockers

The candidate is still not a full primitive derivation because the exact `betabar*gamma`,
`gamma^2`, and investment-shock placements have not been certified from the nonlinear FOC.

## Next Child

`REAL-C58-C59-JOINT-SHOCK-PLACEMENT-03` should test whether C.58 and C.59 jointly explain the
investment shock coefficient.
