# Branch Decision Docket

Date: 2026-06-11

## Decision

| docket field | value |
| --- | --- |
| `decision_id` | `BGS-L64-FIRST-EXPANSION-20260611` |
| `selected_first_expansion_surface` | `SURFACE-L64A-V2` |
| `selected_branch` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` |
| `decision_status` | `PLANNING_LEADING_NOT_SOURCE_CERTIFIED` |
| `retained_branches` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `model_file_status` | `NOT_AUTHORIZED_TO_CREATE_EXECUTABLE_MODEL_FILE` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |

## Evidence For First Expansion

| evidence_id | evidence | effect |
| --- | --- | --- |
| `EV-L64-C24` | old-bank net worth repays predetermined deposits using lagged deposit return | supports lagged deposit timing |
| `EV-L64-C34` | banker SDF contains one-period household multiplier ratio times continuation bracket | starting point for SDF linearization |
| `EV-L64-EULER` | deposit Euler identity gives linearized household-SDF contribution `-rd_{t-1}` | supports negative sign under reconstructed identity |
| `EV-L64-C37` | adjacent net-worth shadow-value FOC uses next-period SDF and current deposit return | supports time-shift consistency with YAML lines 62/64 |
| `EV-L64-YAML` | local and official public YAML line 64 are negative and byte-identical | strengthens official-code branch |
| `EV-L64-DIAG-CENSUS` | prior diagnostic portfolio mostly used YAML-minus branch | weak supporting witness, not proof |

## Evidence Against Certification

| evidence_id | evidence | consequence |
| --- | --- | --- |
| `ANTI-L64-C75-POSITIVE` | visible C.75 in public/local paper extracts appears positive | retain `L64-B` |
| `ANTI-L64-NO-TEX` | no local TeX/source-generation witness adjudicates the sign | retain `L64-C` |
| `ANTI-L64-NO-ERRATUM` | bounded public search found no erratum/source note resolving C.75 | no source-certification |

## Branch Roles After Decision

| branch | role after docket | promote condition | demote condition | reopen condition |
| --- | --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | first expansion branch | source-led derivation remains coherent across SDF-dependent rows and no source witness contradicts the Euler reconstruction beyond known C.75 print hazard | derivation creates timing contradiction with C.35/C.36/C.37 or old-bank net-worth timing | new source/erratum/TeX witness explains printed C.75 as not a typo and rejects negative branch |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | stress comparator | source-generation witness, erratum, or author note says printed positive sign is intentional | expanded derivation shows it violates deposit Euler and adjacent FOCs with no compensating convention | runtime/source semantics later show equation normalization that makes visible plus compatible with negative RHS |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | fallback uncertainty branch | no first expansion can explain all source/code witnesses | L64A or L64B becomes source-certified by stronger evidence | any new evidence changes the source/code conflict |

## Docket Verdict

```text
FIRST_EXPANSION_SURFACE_SELECTED_L64A
L64A_IS_PLANNING_LEADING_NOT_TRUE
L64B_AND_L64C_RETAINED_AS_LIVE_BRANCHES
NO_MODEL_OR_RUNTIME_AUTHORIZED
```
