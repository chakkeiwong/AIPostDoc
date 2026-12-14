# DYN-SG300-160: Iter07-b Component Candidate Update

Selected node: `CH-DYN-COMPONENT-PRESENCE-CENSUS-03`
Primary node: `DYN-SG300-ITER07B`
Operation type: `candidate_model_documentation_operation`
Target chapter: Dynare diagnostic portfolio
Review target: `documented_candidate_model`

## Research Question

How does the OP-126 to OP-156 component work update the iter07-b diagnostic candidate?

## Update

The iter07-b diagnostic candidate now has explicit component witnesses for:

- C.71/C.76 local banking component;
- C.55/C.56 household portfolio component;
- C.67/C.68 Calvo template components;
- C.80/OBC placeholder component.

This strengthens its role as a broad diagnostic carrier.

## Status

`documented_candidate_model_ACCEPT_branch_local_with_component_presence_update`.

## New Claim Limits

The update does not promote:

- residual badge beyond partial smoke;
- steady-state badge;
- determinacy badge;
- OBC runtime badge;
- data/likelihood badge;
- implementation-ready `.mod`.

## Next Tests

1. source-value trace emitter implementation outside this governance-only run;
2. branch-specific timing evidence from Dynare JSON incidence;
3. solved-state manifest;
4. OBC runtime inspector;
5. source-calibrated residual/steady-state test.
