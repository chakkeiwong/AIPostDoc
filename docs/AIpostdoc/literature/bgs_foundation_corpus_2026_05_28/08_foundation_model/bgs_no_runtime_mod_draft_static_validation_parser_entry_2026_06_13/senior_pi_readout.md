# Senior PI Readout

Date: 2026-06-13

## Bottom Line

The first BGS `.mod` draft passed a no-runtime static validation package with limits. The next
reasonable decision is whether to authorize a narrowly scoped parser/preprocessor gate.

## What Improved Since The First Draft

The first draft is no longer just a source/branch-fidelity artifact. We now have static evidence
that it is structurally coherent enough to deserve a parser-entry attempt:

```text
75 endogenous variables
75 model equations
0 undeclared lexical symbols found by text scan
0 duplicate declarations found
0 unassigned parameters found
0 unused endogenous variables found
branch and guard sidecars synchronized
```

We also repaired stale package metadata that still said local checks were pending.

## What This Still Does Not Mean

This does not mean the BGS reconstruction is correct. It does not even mean the `.mod` parses.
Parser/preprocessor, residual, steady-state, branch-stress, OBC/QE, and empirical checks have not
been run.

## Recommended Next Decision

```text
AUTHORIZE_BGS_PARSER_PREPROCESSOR_ENTRY_GATE
```

The gate should be parser/preprocessor only. It should not include residuals, steady-state, solver,
simulation, estimation, likelihood, posterior, MCMC/HMC, or empirical code unless separately
authorized with a new evidence contract.

## Main Open Risks

| risk | why it remains |
| --- | --- |
| Dynare/pydsge parser rejects syntax | no parser/preprocessor run was allowed |
| equation system has semantic mistakes | static syntax cannot validate economics |
| L64/L68/EQ8 branch choices are wrong | branch truth is not certified |
| CBL scaling is wrong | CBL convention remains guarded |
| OBC/ZLB method is wrong | constrained-rate semantics remain guarded |
| QE observables are wrong | measurement/data contract not run |
