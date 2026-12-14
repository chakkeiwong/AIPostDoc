# D8 Tiny Dynare OccBin Solver Smoke Result

Date: 2026-06-18

## Summary

D8 reached a bounded Dynare OccBin solver call and exited 0 after one isolated-copy repair.

The repair was not economic. It was a Dynare OccBin adapter-structure repair: the bind and relax
alternatives must share the same equation name so Dynare combines them into one regime-dependent
equation.

## Command Results

| step | exit | evidence |
| --- | ---: | --- |
| initial parser-only preflight | 0 | `parser_stdout.txt`, `parser_stderr.txt` |
| initial full Dynare run | 1 | static/dynamic marked-equation mismatch |
| initial full preprocessor | 1 | same static/dynamic mismatch |
| parser after same-name repair | 0 | `logs/d8_parser_r2_stdout.log`, `logs/d8_parser_r2_stderr.log` |
| full preprocessor after same-name repair | 0 | `logs/d8_preprocessor_full_r2_stdout.log`, `logs/d8_preprocessor_full_r2_stderr.log` |
| Dynare OccBin smoke after same-name repair | 0 | `logs/d8_dynare_r2_stdout.log`, `logs/d8_dynare_r2_stderr.log` |

## Generated Runtime Evidence

Dynare generated:

```text
run/+cand_l64a_l68a_eq8_occbin_d8/occbin_difference.m
run/cand_l64a_l68a_eq8_occbin_d8/Output/cand_l64a_l68a_eq8_occbin_d8_results.mat
```

The generated OccBin difference file contains:

```text
binding.constraint_1 = zdatalinear(:,20)<params(45);
relax.constraint_1 = zdatalinear(:,20)>=params(45);
```

Variable 20 is `rn`; parameter 45 is `x_bar`. This matches the D7b semantic audit.

The generated driver calls:

```text
occbin.setup(...)
occbin.solver(...)
```

with:

```text
options_.occbin.simul.check_ahead_periods = 8;
options_.occbin.simul.periods = 8;
```

## Runtime Path Classification

Result extraction from `oo_.occbin.simul`:

| field | value |
| --- | --- |
| `regime_history.regime` | `0` |
| `regime_history.regimestart` | `1` |
| `piecewise` size | `8 x 79` |
| `max(abs(piecewise(:)))` | `0` |
| `max(abs(linear(:)))` | `0` |
| `shocks_sequence` | `0` |
| `exo_pos` | `1` |

The first D8 smoke therefore proves only that the repaired Dynare OccBin adapter can preprocess and
call the solver. It does not demonstrate a binding ZLB path. The attempted `shocks(surprise)` entry
did not feed the OccBin simulation path as intended; the stored shock sequence is zero.

## Verdicts

```text
D8_TINY_DYNARE_OCCBIN_SOLVER_SMOKE_EXIT_0_WITH_LIMITS
D8_SAME_NAME_REGIME_ROW_REPAIR_REQUIRED_AND_APPLIED
D8_OCCBIN_DIFFERENCE_FILE_GENERATED
D8_OCCBIN_SOLVER_CALLED
D8_NO_BINDING_REGIME_DEMONSTRATED
D8_SHOCK_SEQUENCE_NOT_INJECTED_AS_INTENDED
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS
```

## Interpretation

D8 is a genuine step forward in debugging because it converts D7/D7b from parse-only semantics into
a runnable Dynare OccBin adapter surface. But it is not yet a constrained-regime test. The next
debug step should repair shock-path injection in an isolated D9 copy, likely by using the
OccBin-supported simulation shock interface rather than relying on `shocks(surprise)` alone.

