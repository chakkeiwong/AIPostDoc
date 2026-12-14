# Source Anchor Card: BGS-NODE-L64-C75-SIGN

Date: 2026-06-09

## Node Question

Does the BGS banker-SDF linearization around C.75 support the YAML line-64 negative lagged deposit
rate term, the printed-positive C.75 reading, or an unresolved source/layout hazard?

## Anchors

| anchor_id | local source | inspected content | branch role |
| --- | --- | --- | --- |
| `BGS-C24-TIMING` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:2713-2727` | old-bank net worth repays lagged deposits; text notes deposit interest is chosen in the prior period | supports lagged `rd(-1)` timing |
| `BGS-C34-SDF` | same file, `2810-2819` | banker SDF uses household multiplier ratio and continuation bracket | starting point for linearization |
| `BGS-C37-NUN` | same file, `2840-2846` | net-worth shadow value uses next-period SDF and current deposit rate | checks adjacent timing convention |
| `BGS-C75-HAZARD` | same file, `3199-3206`; `line64_c75_pdf_layout_reinspection_2026_06_08.md` | rendered C.75 sign/layout is hazardous | prevents certification |
| `YAML-L64` | `03_code_and_replication_sources/bgs_rnk_exo.yaml:64` | `omeg*OM = -rd(-1)*OM + ...` | YAML/code witness for negative branch |
| `L64-OLD-PACKAGE` | `bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/` | earlier timing audit and local partial pass | provenance, not full certification |

## Candidate Worlds

| branch_id | formula sign for lagged deposit contribution | status |
| --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `-OM*rd(-1)` | leading no-run hypothesis, plausible but not certified |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `+OM*rd(-1)` | retained because C.75 is the disputed source line |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | unresolved sign placeholder | conservative branch for future candidate-spine writing |

## Branch Verdict

```text
NODE_DERIVATION_STATUS: SOURCE_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
LEADING_BRANCH: L64-A_CODE_EULER_NEGATIVE_RD_LAG
RETAINED_BRANCHES: L64-B_PRINTED_C75_POSITIVE_RD_LAG; L64-C_C75_IDENTITY_TIMING_HAZARD
NO_CLAUDE_ACCEPT_CLAIM_YET
NO_YAML_EDIT_AUTHORIZED
```

## Misuse Guard

This card cannot be used to claim that YAML line 64 is correct. It only says that the negative
lagged deposit-rate term is the leading source-static hypothesis and that the printed C.75 hazard
still blocks singleton-model authoring.
