# D10 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| plan exists before execution | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_plan_2026_06_18.md` |
| master row patched | PASS | row `0.859CX` added before ladder execution |
| isolated variants only | PASS | D10 variants under `run/`; no source candidate or YAML edit |
| shock ladder manifest exists | PASS | `shock_ladder_manifest.tsv` |
| parser exits | PASS | all nine parser exits 0 |
| Dynare/OccBin exits | PASS_WITH_ENVIRONMENT_WARNINGS | all nine Dynare exits 0 |
| standardized extraction | PASS_AFTER_LOCAL_EXTRACTOR_REPAIR | zero-shock baseline had empty `exo_pos`; extractor was repaired and table updated |
| intended shock column for nonzero shocks | PASS | all nonzero rows have `exo_pos=5`, `exo_name=e_r` |
| threshold bracket | PASS | no binding at `-1.25`; binding at `-1.50` |
| monotonicity | PASS_WITH_LIMITS | `min(rn-x_bar)` decreases monotonically; binding count weakly increases |
| clamp behavior | PASS | max clamp error at binding rows is near floating-point zero |
| forbidden claims avoided | PASS | result and close record carry non-claims |

Environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
Octave "ignoring const execution_exception" on exit
```

These match prior D5-D10 warnings and are not treated as model blockers because parser, solver,
save, and extraction checks passed.

Exploratory nonblocking note: an attempted Octave `tdfread` check was abandoned because the
statistics package was not loaded. It was not part of the evidence contract and the TSV was
validated through direct extraction and shell display.

