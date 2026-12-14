# Senior PI Readout

Date: 2026-06-13

## Decision

```text
BGS_RESIDUAL_ONLY_RUNTIME_ENTRY_REPAIRED_AND_CLASSIFIED_WITH_LIMITS
```

The first residual-only Dynare/Octave runtime gate succeeded after one source-neutral packaging
repair. Dynare refused the long filename on attempt 01; the byte-identical short file `bgs_resid.mod`
ran successfully on attempt 02.

## Main Evidence

- Runtime route: Octave plus Dynare 5.0 from `/usr/lib/dynare/matlab`.
- Active model command: only `resid(1);`.
- Dynare preprocessing completed.
- Dynare added four auxiliary equations for second lags and lagged exogenous shocks, reporting 79
  equations total.
- The printed residual table for the 75 original tagged equations is all zero at explicit zero
  initvals and zero shocks.

## What This Means

This is meaningful mechanical progress: the branch-preserving draft can enter Dynare runtime and
produce a residual table without immediate equation-family residual blockers under the zero
linearized baseline.

It is not a correctness result. It does not validate L64-A, L68-A, EQ8-A, CBL scaling, OBC/ZLB
method, QE measurement, steady state, determinacy, simulation, or empirical replication.

## Recommended Next Frontier

```text
BGS_POST_RESIDUAL_RUNTIME_EVIDENCE_INTERPRETATION_AND_NEXT_GATE_SELECTION
```

The next senior-PI decision is not "we have the model." The next decision is which stronger gate is
scientifically justified: generated-code/auxiliary inspection, `check` authorization planning,
branch-stress residual-only comparators, or source-led derivation repair before more runtime.
