# BGS Paper/YAML Branch Witness Map

Date: 2026-06-11

## Purpose

Map BGS paper/YAML witnesses to the source-led baseline construction without promoting the BGS YAML
to conceptual baseline or choosing a singleton corrected model.

## Witness Families

| witness_family | controlling artifacts | baseline role | branch status |
| --- | --- | --- | --- |
| `BGS-COMPOSITION` | BGS source text and prior lineage matrix | target combines SW macro and GK financial intermediaries | supports SW+GK baseline path |
| `BGS-YAML-PUBLIC` | `../bgs_public_foundation_code_discovery_2026_06_11/public_witness_registry.md`; `PUB-WIT-BGS-YAML` | official target implementation witness | strong audit witness, not oracle |
| `BGS-L64` | line-64 witness packages; `BREAK-L64-001`; `BGS-NODE-L64-C75-SIGN` | banker SDF timing/sign branch | live branch; preserve printed-positive, YAML/Euler-negative, and timing-hazard worlds |
| `BGS-L68` | line-68/C.77 witness package; `BREAK-L68-001`; `BGS-NODE-L68-C77-ASSET-BASE` | entrant new-bankers' asset-base branch | live sibling branch; source-static evidence favors bank-held assets, YAML comparator remains live |
| `BGS-EQ8` | SW/Pfeifer header warning; BGS YAML capital-law row; `BREAK-EQ8-001` | inherited macro capital-law branch | dormant but live source/code branch |
| `BGS-CBL` | liquidity note and GK-BGS deltas | liquidity relaxation/scaling target delta | executable/measurement convention flag unless state-definition inconsistency appears |
| `BGS-OBC` | BGS constrained-rate rows and method papers | method/runtime boundary | no-run guard |
| `BGS-QE-OBS` | QE observable rows and YAML observables | measurement/observable delta | measurement flag until runtime/data plan |

## Branch Map

| branch_id | source-led baseline element | BGS paper witness | BGS YAML/code witness | current action |
| --- | --- | --- | --- | --- |
| `BRANCH-EQ8` | SW capital law / installed capital accumulation | SW paper and Pfeifer discrepancy note; BGS C.59/C.70 family | YAML capital law rows with paper-corrected-looking factor | carry both source/code variants into authoring plan; do not select now |
| `BRANCH-L64` | GK/BGS banker SDF and shadow values | BGS C.34/C.75 rendered sign/timing evidence | YAML line 64 negative lagged deposit-rate term | require branch-preserving row metadata; no sign correction claim |
| `BRANCH-L68` | GK/BGS old/new banker net worth and holder-specific assets | BGS C.25/C.77 bank-held `Kb,Bb` language | YAML line 68 total `k,b` tokens | require branch-preserving row metadata; no YAML bug claim |
| `BRANCH-CBL` | GK incentive constraint plus BGS liquidity relaxation | BGS C.27/C.71/C.81/C.96 | YAML liquidity and observable rows | flag scaling/convention; no branch expansion unless candidate fails |
| `BRANCH-OBC` | policy constraint method layer | BGS C.80 and methods | YAML constrained-rate declaration | guard runtime drift; not a source-static candidate branch |

## Map Verdict

```text
BGS_BRANCH_WITNESS_MAP_PASS
BGS_YAML_TARGET_WITNESS_NOT_CONCEPTUAL_BASELINE
LINE64_LINE68_EQ8_REQUIRE_BRANCH_PRESERVING_AUTHORING_METADATA
CBL_OBC_QE_OBSERVABLES_REMAIN_FLAGS_OR_GUARDS
```

