# Real-Side Primitive Derivation Attempt

Date: 2026-05-16T22:32:37+05:00
Dossier: `real_side_c58_c68`
Status: attempted; parent remains blocked.

## Standard Derivation Route

The real-side BGS block should be tested against standard DSGE primitives:

- investment adjustment costs imply a Tobin-Q/investment relation;
- capital accumulation links next-period capital to current investment and depreciation;
- variable utilization separates physical capital from effective capital services;
- Cobb-Douglas production and cost minimization imply marginal product and marginal cost equations;
- Calvo price and wage setting imply forward-looking Phillips curves.

These are literature-template routes, not BGS truth claims.

## Current Branch Evidence

Diagnostic branches `bgs-branch-iter06-*` and `bgs-branch-iter07-*` include real-side variables
such as `i`, `q`, `k`, `keff`, `u`, `y`, `mc`, `w`, `rk`, `mpk`, and flexible-output counterparts.
The broadest branch `bgs-branch-iter07-b` reaches 75 equations and 75 variables.

## Research Result

The real-side block is no longer an undifferentiated blocker. It now decomposes into five explicit
derivation targets: investment/Q, capital/utilization, production/factor pricing, resource
constraint, and Calvo price/wage equations.

## Still Blocked

No target is fully derived from BGS-specific primitives in this pass. The next Phase 10a loop
should produce proposition packets for each target and compare coefficients against paper/YAML
witnesses.
