# Input Manifest

Date: 2026-06-13

## Baseline File

| item | value |
| --- | --- |
| source file | `../bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid.mod` |
| source sha256 | `553f27c302772277b5617107fa4c2744534b065688d1367791c0a62f9a5b9cf4` |
| source status | residual-only runtime entry accepted in 0.859AY |
| active branch vector | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L68-A_BANK_HELD_KB_BB`; `EQ8-A_BGS_SOURCE_YAML_FACTOR` |

## Source Witnesses Used For Comparator Authoring

| comparator | source witness used | authoring status |
| --- | --- | --- |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | L64B V3 stress surface and L64 source-anchor card: positive `rd(-1)` stress branch retained from printed C.75 witness | authorable as sign-flip stress comparator |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | L64C fallback boundary: `s64 in {-1,+1}` placeholder, not a single equation | not authorable as one Dynare comparator without collapsing to L64A or L64B |
| `L68-B_YAML_TOTAL_K_B` | official/public BGS YAML line 68 and line-68 diagnostic package | authorable as total `k(-1), b(-1)` entrant-net-worth comparator |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW/Pfeifer code witness package and EQ8 diagnostic package | authorable as no-extra-factor capital-law comparator |

## Probe Policy

The probes are artificial initval perturbations for static residual signatures. They are not data,
not steady states, not calibration changes, not simulations, and not branch-truth evidence.

| probe | target | explicit nonzero values |
| --- | --- | --- |
| `zero` | all-zero parity check | none |
| `l64` | line-64 sign/timing family | `rd = 0.01`, `rr = 0.01`, `r = 0.01`, `rn = 0.01`, `eps_r = 0.002`, `e_r = 0.001` |
| `l68` | entrant asset-base family | `k = 0.01`, `b = 0.02`, `kb = 0`, `bb = 0` |
| `eq8` | investment-shock capital-law family | `eps_i = 0.01`, `e_i = 0.005` |
| `guard` | QE/CBL guard rows | `eps_qe_b = 0.01`, `eps_qe_k = 0.02`, `cbl = 0.03` |

## Non-Claims

```text
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_SINGLETON_OR_CORRECTED_MODEL_CLAIM
NO_STEADY_STATE_VALIDITY_CLAIM
NO_DETERMINACY_CLAIM
NO_SIMULATION_VALIDITY_CLAIM
NO_EMPIRICAL_REPLICATION_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```
