# D12 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| plan exists before execution | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_plan_2026_06_18.md` |
| master row patched | PASS | row `0.859CZ` added before execution |
| isolated variants only | PASS | D12 variants under `run/`; no source candidate or YAML edit |
| watchlist and shock manifest exist | PASS | `watchlist.md`, `shock_manifest.tsv` |
| parser exits | PASS | all four parser exits 0 |
| Dynare/OccBin exits | PASS_WITH_ENVIRONMENT_WARNINGS | all four Dynare exits 0 |
| extraction tables populated | PASS_AFTER_FORMAT_REPAIR | `path_summary.tsv`, `path_values.tsv`; initial spacing issue repaired |
| ZLB interface still coherent | PASS | binding counts and clamp errors match D11 expectations |
| QE/CBL guard | PASS_WITH_LIMITS | QE/CBL variables remain near zero for `e_r`-only diagnostic shock |
| financial-block magnitude | BLOCKER | `mu` global max abs exceeds 100; bank net worth `n` watchlist max exceeds 19 |
| forbidden claims avoided | PASS | result and close record carry non-claims |

Environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
Octave "ignoring const execution_exception" on exit
```

These match prior D5-D12 warnings and are not treated as D12 blockers because parser, solver, save,
and extraction checks passed.

