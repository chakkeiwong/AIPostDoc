# D374 Phase Result: Appendix K Source-Block Geometry Audit

Date: 2026-07-03 HKT

Verdict: `D374_APPENDIX_K_SOURCE_BLOCK_GEOMETRY_NODES_READY`

D374 profiled named source blocks around the D361 Appendix K candidate and tested QE root sum/gap moves. It is a bounded source-block diagnostic, not a posterior run.

## Route Decision

- Route: `appendix_k_blockwise_source_geometry_nodes_ready`
- Status: `d375_targeted_source_model_or_mode_refinement_next`
- Evidence: flat_nodes=6; sharp_nodes=0; root_nodes=2; total_nodes=9
- Next action: Patch D375 to prioritize weak/flat source blocks and transformed root handling before any new posterior sampler.

## Hypothesis Nodes

- `D374-flat_financial_cbl`: `weak_or_flat_source_block` for `flat_financial_cbl`; best gain `-0.12105191944715443`, comparable points `8`; next `source/model identification audit and possible prior/observable contract check`
- `D374-flat_measurement_trend`: `weak_or_flat_source_block` for `flat_measurement_trend`; best gain `-0.01380084346806143`, comparable points `12`; next `source/model identification audit and possible prior/observable contract check`
- `D374-flat_nominal_investment`: `weak_or_flat_source_block` for `flat_nominal_investment`; best gain `-0.008384822004359194`, comparable points `12`; next `source/model identification audit and possible prior/observable contract check`
- `D374-flat_shock_scale`: `weak_or_flat_source_block` for `flat_shock_scale`; best gain `-0.018964002911616262`, comparable points `8`; next `source/model identification audit and possible prior/observable contract check`
- `D374-sharp_markup_nominal`: `weak_or_flat_source_block` for `sharp_markup_nominal`; best gain `-0.0999823518031917`, comparable points `8`; next `source/model identification audit and possible prior/observable contract check`
- `D374-sharp_banker_technology`: `support_or_coordinate_blocker` for `sharp_banker_technology`; best gain `-3.710462557483652`, comparable points `0`; next `inspect support/source bounds before runtime`
- `D374-mixed_consumption_labor_curvature`: `weak_or_flat_source_block` for `mixed_consumption_labor_curvature`; best gain `0.022106180926471097`, comparable points `12`; next `source/model identification audit and possible prior/observable contract check`
- `D374-bond_qe_roots`: `root_sum_gap_coordinate_node` for `bond_qe_roots`; best gain `0.05614750978656957`, comparable points `12`; next `use sum/gap transformed root handling; avoid independent raw-root moves`
- `D374-capital_qe_roots`: `root_sum_gap_coordinate_node` for `capital_qe_roots`; best gain `0.0052139348558739584`, comparable points `12`; next `use sum/gap transformed root handling; avoid independent raw-root moves`

## Nonclaims

No posterior convergence, Appendix K same-object replication, final BGS truth, or paper-error claim.
