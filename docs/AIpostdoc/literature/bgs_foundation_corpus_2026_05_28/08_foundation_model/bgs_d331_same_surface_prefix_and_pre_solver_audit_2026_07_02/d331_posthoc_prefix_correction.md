# D331 Posthoc Prefix Correction

Date: 2026-07-02

D331's pre-solver parameter audit remains valid: the generated same-surface
Dynare object matches the D286 pydsge active-lambda primitive parameters and
selected derived bank constants before the OccBin solver.

The D331 prefix-ladder interpretation is corrected. The generated drivers
changed `options_.occbin.simul.periods`, but did not truncate
`M_.surprise_shocks`. Dynare OccBin sets the effective shock loop from
`size(opts_simul_.SHOCKS,1)`, so the D331 prefix runs still carried the full
185-row D286 surprise-shock sequence. Therefore the D331 prefix rows should not
be read as true one-period, two-period, or short-prefix shock-path tests.

Corrected interpretation:

```text
D331_PRE_SOLVER_PARAMETER_SURFACE_MATCHED
D331_PREFIX_LADDER_INVALID_SHOCK_SEQUENCE_NOT_TRUNCATED
```

Valid D331 evidence:

- pre-solver primitive parameter comparison has zero material differences;
- pre-solver derived bank constant comparison has zero material differences;
- pre-solver `oo_.dr` is not usable for row replay before `resol`;
- full D286 surprise-shock sequence still produces OccBin periodic-solution
  nonconvergence on the same-parameter Dynare object.

Invalid/overstrong D331 evidence:

- the reported `first_failing_horizon = 1` is not a true first-shock-prefix
  result because shocks for periods 2 through 185 remained in the driver.

Required next action:

Run D332 with audited truncation of the Dynare surprise-shock sequence itself,
not only `simul.periods`, before classifying any prefix boundary.
