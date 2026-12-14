# Phase 10a Trial-2 Cross-Package Synthesis Notation And Gate Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Integration Status Terms

| Term | Meaning |
| --- | --- |
| `accepted_narrow` | Claude accepted a local package under explicit limits |
| `broad_parent_blocked` | the full parent chapter/model block remains unaccepted |
| `upstream_discharge_witness` | exact evidence that would close a blocked gate |
| `frontier_chapter` | reader-facing section that explains current candidate worlds and limits |
| `final_claim` | corrected model, implementation-ready Dynare, likelihood, TFP, or author-error claim |

## Current Package Map

| Area | Current admitted object | Broad gate |
| --- | --- | --- |
| household | habit-growth and portfolio local subclaims | full household derivation blocked |
| banking | C.71/C.76 local subclaims | C.75/C.77/global settlement blocked |
| real side | selected C.58-C.68 local subclaims | full investment/Calvo derivations blocked |
| policy/OBC | C.80 semantics subclaims | runtime OBC validation blocked |
| data | final CSV/static-script/partial measurement subclaims | raw parity/covariance/state mapping blocked |
| atlas | branch-conditioned frontier | singleton corrected model blocked |
| Dynare | diagnostic candidate portfolio | implementation-ready model blocked |
| TFP | readiness contract | production likelihood/TFP blocked |

## Cross-Package Gate Dependencies

| Gate | Upstream package/witness that can discharge it |
| --- | --- |
| full household chapter | household primitive derivation packet plus source/YAML/branch comparison |
| full banking chapter | C.75/C.77 settlement proof plus C.71/C.76 global derivation |
| full real-side chapter | investment adjustment-cost and Calvo price/wage coefficient derivations |
| OBC runtime | typed OBC metadata and supported runtime diagnostic fixture |
| corrected model atlas | all block gates plus closed branch consistency proof |
| implementation-ready Dynare | corrected/reduced branch, steady state, determinacy, OBC/data gates |
| production data contract | raw-source parity, vintage/source IDs, missingness, covariance, observable order |
| likelihood readiness | solved state order, transition, observation, covariance, parameters, reference parity |
| TFP readiness | likelihood readiness plus generated scaffold/test-plan gates |
| thesis final assembly | enough admitted chapter packages and no unsupported global claims |

## Rule

When an upstream witness is absent, write the missing witness as the next research task. Do not
convert missing witness into a final blocker unless all safe candidate worlds have been exhausted.

