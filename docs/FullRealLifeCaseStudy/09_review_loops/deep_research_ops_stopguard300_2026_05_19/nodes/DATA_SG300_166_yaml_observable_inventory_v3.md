# DATA-SG300-166: YAML Observable Inventory V3

Date: 2026-05-20
Operation id: `OP-166`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

What exact observable equations should the diagnostic data candidate carry forward?

## Inventory

| Observable | YAML expression | Witness lines | Class |
| --- | --- | --- | --- |
| `GDP` | `trend + dy` | `bgs_rnk_exo.yaml:146-147` | growth helper |
| `Cons` | `trend + dc` | `bgs_rnk_exo.yaml:146-148` | growth helper |
| `Inv` | `trend + di` | `bgs_rnk_exo.yaml:146-149` | growth helper |
| `Lab` | `mean_l + l` | `bgs_rnk_exo.yaml:146-150` | current state plus mean |
| `Infl` | `mean_Pi + Pi` | `bgs_rnk_exo.yaml:146-151` | current state plus mean |
| `Wage` | `trend + dw` | `bgs_rnk_exo.yaml:146-152` | growth helper |
| `FFR` | `(PI/((beta)*(gamma)^(-sig_c))-1)*100 + r` | `bgs_rnk_exo.yaml:146-153` | current policy rate plus steady nominal constant |
| `CB_Bonds_10Y` | `eps_qe_b_GDP` | `bgs_rnk_exo.yaml:146-154` | QE state |
| `CBL` | `cbl` | `bgs_rnk_exo.yaml:146-155` | liquidity state |
| `CB_Loans` | `eps_qe_k_GDP` | `bgs_rnk_exo.yaml:146-156` | QE state |
| `GZSpread` | `mean_spread + excessreturnkb` | `bgs_rnk_exo.yaml:146-157` | lead-dependent spread helper |

## Claim Delta

The inventory is now explicit enough for a documented diagnostic candidate and a future automated
checker. It is not an observation matrix because it still lacks solved-state and helper expansion
semantics.
