# DYN-SG300-157: Component Presence Census For Iter07-b

Selected node: `CH-DYN-COMPONENT-PRESENCE-CENSUS-03`
Primary node: `DYN-SG300-ITER07B`
Operation type: `diagnostic_mod_operation`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Research Question

Which newly documented candidate components are actually present in the strongest local diagnostic
`.mod` branch, `bgs-branch-iter07-b`?

## Presence Census

| Component | Evidence in `bgs-branch-iter07-b` | Status |
| --- | --- | --- |
| C.71/C.76 local banking component | `C71_bank_asset_supply_or_incentive_foc`; `C76_old_banker_networth_law` | present |
| C.55/C.56 household portfolio | `HH_capital_share`; `HH_bond_share` with `pac*KH*kh` and `pac*BH*bh` | present |
| C.67 price Phillips | `C67_nk_phillips_curve_actual_side` | present |
| C.68 wage Phillips | `C68_wage_phillips_curve_actual_side` | present |
| C.80/OBC source placeholder | `OBC_source_constraint_placeholder`, `r = rn` | present as placeholder only |
| data/helper observation contract | not a model equation portfolio component | absent from `.mod`; data-side artifact |

## Source Paths

- `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/analyze_model_source.json`

## Claim Delta

Iter07-b is a useful diagnostic carrier for many documented components. Presence is not promotion:
the same branch report forbids paper correctness, Dynare solve readiness, OBC runtime, data
readiness, likelihood readiness, and TFP readiness.
