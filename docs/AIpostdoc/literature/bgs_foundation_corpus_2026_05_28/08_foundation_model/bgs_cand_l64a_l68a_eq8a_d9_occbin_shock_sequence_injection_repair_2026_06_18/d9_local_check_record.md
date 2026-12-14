# D9 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| plan exists before execution | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_plan_2026_06_18.md` |
| master row patched | PASS | row `0.859CW` added |
| isolated copy only | PASS | D9 copy under this package; no source YAML or source candidate edit |
| final D9 hash recorded | PASS | `run/d9_adapter.sha256` |
| parser accepted final copy | PASS | `logs/d9_parser_r2_stdout.log`, `logs/d9_parser_r2_stderr.log` |
| Dynare/OccBin exit 0 | PASS_WITH_ENVIRONMENT_WARNINGS | `logs/d9_dynare_stdout.log`, `logs/d9_dynare_stderr.log` |
| saved result exists | PASS | `run/cand_l64a_l68a_eq8_occbin_d9/Output/cand_l64a_l68a_eq8_occbin_d9_results.mat` |
| nonzero intended shock injected | PASS | `exo_pos=5`, `exo_names=e_r`, `shocks_sequence=[-2;0]` |
| binding spell demonstrated | PASS_WITH_LIMITS | `rn < x_bar` in first periods and `r=x_bar` over those periods |
| forbidden claims avoided | PASS | result and close record carry non-claims |

Environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
Octave "ignoring const execution_exception" on exit
```

These match prior D5-D8-style environment warnings and are not treated as D9 blockers because the
target parser, solver, result save, and extraction checks passed.

