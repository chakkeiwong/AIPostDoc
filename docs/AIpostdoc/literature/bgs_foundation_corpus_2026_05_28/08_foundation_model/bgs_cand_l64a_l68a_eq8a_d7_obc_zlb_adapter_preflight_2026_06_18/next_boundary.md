# Next Boundary

Date: 2026-06-18

## Current State

D7 parser preflight passed. The isolated adapter parses and exposes an explicit ZLB slack/binding
surface for the planning-leading candidate.

## Next Debug Block

Recommended next block:

```text
BGS_CAND_L64A_L68A_EQ8A_D7B_OBC_ZLB_SEMANTICS_AND_SOLVER_SMOKE_PLAN
```

## Required Entry Conditions

Before any solver-smoke:

1. audit `x_bar` against the BGS YAML parafunc formula and BGS source max row;
2. audit bind/relax inequalities against GI2015 OccBin and Boehl notation;
3. decide whether the next execution surface is Dynare OccBin or pydsge/OBC;
4. declare one tiny shock path and simulation horizon if a solver command is run;
5. state veto diagnostics and non-claims before execution.

## Hard Stop Conditions

Stop if the next plan treats parser success as OBC validation, runs a solver without a shock/path
contract, silently changes YAML or the source D6 candidate, drops the finite-family guards, or
claims BGS correctness from a solver smoke.

## Non-Claims Carried Forward

```text
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_OBC_ZLB_VALIDATION_YET
NO_POLICY_SIMULATION_VALIDITY_YET
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

