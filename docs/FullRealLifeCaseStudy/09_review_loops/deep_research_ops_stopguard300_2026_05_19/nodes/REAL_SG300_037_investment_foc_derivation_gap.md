# REAL-SG300-037: Investment FOC Derivation Gap

Date: 2026-05-19
Operation id: `OP-037`
Selected node: `REAL-C58-FOC-DERIVE-01`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

Why does the C.11 source witness not yet prove C.58?

## Gap

The source gives the nonlinear capital accumulation object and the steady-state curvature
conditions, but a full FOC derivation must still specify:

1. the exact capital producer objective and discounting object;
2. the derivative of `S(I_t/I_{t-1}) I_t` with respect to current and lagged investment;
3. the loglinearization around `S=0`, `S'=0`, `S''>0`;
4. the mapping into Tobin's q and `betabar*gamma`;
5. the investment shock term in C.59.

## Claim Delta

The real-side candidate has a stronger primitive witness but still no full primitive proof.
