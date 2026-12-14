# Source Anchor Table

Date: 2026-06-07

## Code And Source Anchors

| anchor_id | artifact | location | role |
| --- | --- | --- | --- |
| `ANCH-SW-HDR-EQ8` | `Smets_Wouters_2007_45.mod` | header lines 18-28 | states code omits `(1+cbetabar*cgamma)` in SW equation (8) investment-shock coefficient |
| `ANCH-SW-CODE-EQ8-STICKY` | `Smets_Wouters_2007_45.mod` | lines 312-313 | sticky capital law code without the factor |
| `ANCH-SW-CODE-EQ8-FLEX` | `Smets_Wouters_2007_45.mod` | lines 250-251 | flex capital law code without the factor |
| `ANCH-BGS-C59` | BGS primary text extract | lines 3033-3058 | BGS capital accumulation equation includes `(1 + beta)` factor |
| `ANCH-BGS-YAML-L45` | `bgs_rnk_exo.yaml` | line 45 | sticky capital law includes `(1+betabar*gamma)` factor |
| `ANCH-BGS-YAML-L104` | `bgs_rnk_exo.yaml` | line 104 | flex capital law includes `(1+betabar*gamma)` factor |
| `ANCH-BGS-C25` | BGS primary text extract | lines 2728-2735 | new bankers' starting capital is a share of last period banking-sector asset holdings |
| `ANCH-BGS-C75` | BGS primary text extract | lines 3199-3206 | linearized banker SDF; extract shows deposit-rate timing/tokens unclearly |
| `ANCH-BGS-C77` | BGS primary text extract | lines 3208-3224 | new-bankers linearized equation uses `Kb`, `Bb` bank-held asset bases |
| `ANCH-BGS-YAML-L64` | `bgs_rnk_exo.yaml` | line 64 | banker SDF row uses `rd(-1)` |
| `ANCH-BGS-YAML-L66` | `bgs_rnk_exo.yaml` | line 66 | old-bank net worth row uses bank-held `kb(-1)`, `bb(-1)` |
| `ANCH-BGS-YAML-L68` | `bgs_rnk_exo.yaml` | line 68 | new-bankers row uses total `k(-1)`, `b(-1)` |
| `ANCH-BGS-YAML-L76-L77` | `bgs_rnk_exo.yaml` | lines 76-77 | market clearing separates total `k,b` from `kh,bh,kb,bb` and QE shocks |
| `ANCH-BGS-SLICE-C75` | `bgs_bank_shadow_value_linearization_second_slice.md` | C.75 map and timing note | records YAML line-64 timing warning |
| `ANCH-BGS-SCALE-C77` | `bgs_bank_scaling_and_runtime_readiness_bundle.md` | C.77 section | derives bank-holdings version and records line-68 mismatch |

## Anchor Verdict

```text
SOURCE_ANCHORS_SUFFICIENT_FOR_NO_RUNTIME_STATIC_PASS
LINE64_TIMING_REMAINS_POTENTIALLY_UNRESOLVED
```

