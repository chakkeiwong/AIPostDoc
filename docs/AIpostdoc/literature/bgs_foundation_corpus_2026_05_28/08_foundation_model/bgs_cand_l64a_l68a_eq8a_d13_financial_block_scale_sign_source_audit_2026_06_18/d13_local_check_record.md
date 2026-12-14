# D13 Local Check Record

Date: 2026-06-18

## Checks

| check | status | evidence |
| --- | --- | --- |
| D13 plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_plan_2026_06_18.md` |
| master row added | PASS | `0.859DA` in `docs/plans/ai_postdoc_master_program_2026-05-25.md` |
| output package exists | PASS | this directory |
| source anchor map written | PASS | `source_anchor_map.md` |
| financial equation map written | PASS | `financial_block_equation_map.md` |
| D12 financial paths extracted | PASS | `run/d12_financial_path_extract.tsv`, 81 lines |
| steady-state scale coefficients extracted | PASS | `run/steady_state_scale_coefficients.tsv`, 28 lines |
| no YAML edit | PASS | D13 only read `bgs_rnk_exo.yaml` |
| no source `.mod` edit | PASS | D13 only read D12 isolated runtime artifacts |
| no candidate-family pruning | PASS | result preserves all eight finite candidates and L64C source boundary |

## Extraction Warnings

Octave emitted class-conversion warnings while loading saved Dynare result
objects:

```text
warning: no constructor for class dates
warning: load: element has been converted to a structure
warning: no constructor for class dseries
```

These warnings are from saved Dynare helper objects. The extracted arrays
`M_.endo_names`, `M_.params`, and `oo_.occbin.simul.piecewise` were present and
usable.

## Verdict

```text
LOCAL_CHECK_PASS_D13_FINANCIAL_BLOCK_SCALE_SIGN_SOURCE_AUDIT_WITH_LIMITS
```

