# REAL-SG300-089: C.58-C.59 Joint Candidate Update

Date: 2026-05-19
Operation id: `OP-089`
Selected node: `REAL-C58-C59-JOINT-SHOCK-PLACEMENT-03`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `documented_candidate_model`

## Candidate Update

`DCM-REAL-C58-LINEAR-INVESTMENT-Q-EULER` remains
`documented_candidate_model_ACCEPT_branch_local`.

## New Support

The candidate now has a linked C.59 shock-placement map and a simplified shock coefficient target.

## Remaining Blocker

The candidate remains local because the primitive FOC still has not been fully linearized with
shock placement. C.59 strengthens the target ledger; it does not close the primitive proof.

## Next Child

`REAL-CAPITAL-PRODUCER-SHOCK-NORMALIZATION-04` should derive how `v_i,t` maps jointly into C.58 and
C.59.
