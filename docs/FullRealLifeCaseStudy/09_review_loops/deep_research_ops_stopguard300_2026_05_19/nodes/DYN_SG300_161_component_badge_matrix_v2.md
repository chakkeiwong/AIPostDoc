# DYN-SG300-161: Component Badge Matrix V2

Selected node: `CH-DYN-COMPONENT-PRESENCE-CENSUS-03`
Primary node: `DYN-SG300-ITER07B`
Operation type: `mod_badge_operation`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Badge Matrix

| Component | parse | count | timing | residual | steady_state | determinacy | OBC_runtime | data_contract | likelihood |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C.71/C.76 banking | pass | pass | diagnostic_pass | partial_smoke | blocked | blocked | blocked | blocked | blocked |
| C.55/C.56 portfolio | pass | pass | diagnostic_pass | partial_smoke | blocked | blocked | blocked | blocked | blocked |
| C.67 price Phillips | pass | pass | diagnostic_pass | partial_smoke | blocked | blocked | blocked | blocked | blocked |
| C.68 wage Phillips | pass | pass | diagnostic_pass | partial_smoke | blocked | blocked | blocked | blocked | blocked |
| C.80/OBC placeholder | pass | pass | diagnostic_pass | partial_smoke | blocked | blocked | blocked | blocked | blocked |
| data/helper contract | not_applicable | not_applicable | not_applicable | not_applicable | blocked | blocked | blocked | blocked | blocked |

## Evidence Paths

- branch report: `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md`;
- timing JSON: `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/inspect_timing.json`;
- residual JSON: `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/evaluate_residuals_zero_placeholders.json`;
- component candidate records in Stopguard300.

## Claim Delta

The badge matrix makes the diagnostic value of iter07-b more precise without promoting the branch.
The strongest current status is:

```text
diagnostic_component_carrier_with_parse_count_timing_smoke_and_blocked_runtime_data_solution_gates
```
