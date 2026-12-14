# D36 Decision Record

Date: 2026-06-18

## Decision

```text
MOVE_TO_ISOLATED_PYDSGE_PREFLIGHT_BEFORE_MORE_LOCAL_DYNARE_EXPANSION
```

## Reason

D34 and D35 closed the nearest local-Dynare uncertainties:

1. direct QE/CBL measurement and local sign checks pass for covered small
   shocks;
2. ZLB adapter prevalidation passes for covered diagnostic shocks;
3. the local adapter can expose Appendix I endogenous QE feedback direction in
   a separate activated scenario.

More local Dynare diagnostics could broaden coverage, but they would not answer
the endpoint-blocking questions for the BGS headline claims:

1. can the original pydsge YAML be parsed and instantiated under appropriate
   pydsge semantics?
2. can the local BGS data be loaded with the correct observable contract and
   lower-bound handling?
3. can a bounded no-MCMC pydsge smoke/prep path run before any posterior or
   counterfactual work?

## Current Blocker

```text
PYDSGE_ENVIRONMENT_MISSING_FOR_EXECUTABLE_SEMANTICS_PREFLIGHT
```

The active environment lacks `pydsge`, `grgrlib`, `econsieve`, and `emcwrap`.
The BGS YAML requires the pydsge parser; generic PyYAML fails as expected.

## Next Concrete Block

```text
BGS_D37_ISOLATED_PYDSGE_IMPORT_PARSE_DATA_PREFLIGHT
```

D37 should create or use an isolated environment, not the active `tfgpu`
environment, then perform only:

1. package import/version checks;
2. `DSGE.read` on the local BGS YAML;
3. data-load preflight on local `BGS_est_data.csv`;
4. lower-bound/observable contract check;
5. no MCMC, no posterior, no counterfactual, no branch truth, no final BGS
   claim.

If installation or network access is required, D37 crosses an authorization
boundary.

