# Born-Pfeifer Source-Code Alignment Matrix

Date: 2026-07-13

Status: `TABLE2_NUMERICAL_ALIGNMENT_COMPLETE_COMPOSITE_DEFINITION_CONFLICT_EXPOSED`

| Alignment ID | Source object | Source location | Code block | Alignment | Consequence |
| --- | --- | --- | --- | --- | --- |
| `BP-CA-001` | adjustment-cost share | WP51 eq. (2.21) | `compute_Rotemberg_parameter.m:27-32` | exact for fixed/no-fixed branches | both branches tested |
| `BP-CA-002` | EHL Calvo slope | WP51 eq. (2.14) coefficient | mapping code line 34 | exact under declared `MRS_elasticity` | formula-identity veto passes |
| `BP-CA-003` | EHL implied cost | WP51 eqs. (2.22)-(2.23) | mapping code line 35 | exact | all Table 2 EHL cells match |
| `BP-CA-004` | SGU implied cost | WP51 eq. (3.7) | `EHL_dummy=0` | exact | all Table 2 SGU cells match |
| `BP-CA-005` | Table 2 baseline alpha | WP51 Table 2 note/prose | mapping main file line 40 | paper prints `0.3`; code and table use `1/3` | retain both branches; no silent default |
| `BP-CA-006` | Gali cross-weight composite | Gali eqs. (18), (20), (36) | historical/pre-fix welfare lines 315/327 | exact exponent assignment and zero wage-gap residual | required runtime comparator |
| `BP-CA-007` | corrigendum/current same-slope composite | corrigendum eq. (5.6) | current welfare lines 325/337 | exact exponent assignment; nonzero Gali residual | required source/result branch, not correctness default |
| `BP-CA-008` | fixed wage-PC slope | current welfare code `lambda_w` | WP51 EHL slope with `theta_w=.75`, `epsilon_w=4.5`, `varphi=5` | derived difference `4.54e-16` | slope constant accepted for static diagnostic |
| `BP-CA-009` | Gali price PC sign | Gali eq. (18) | `Born_Pfeifer_2018_MP.mod:152-153` | `+lambda_p*w_gap` | cross-weight derivation anchor |
| `BP-CA-010` | Gali wage PC sign | Gali eq. (20) | `Born_Pfeifer_2018_MP.mod:154-155` | `-lambda_w*w_gap` | cross-weight derivation anchor |
| `BP-CA-011` | correction patch scope | public commit `ed412266...` | two strict/flexible exponent swaps plus comments | selected active equations differ only by target exponents | price/wage invariants still required at runtime |

Static and independent-formula alignment do not establish second-order welfare
validity, Dynare compatibility, Table 4 output, or exact replication.

