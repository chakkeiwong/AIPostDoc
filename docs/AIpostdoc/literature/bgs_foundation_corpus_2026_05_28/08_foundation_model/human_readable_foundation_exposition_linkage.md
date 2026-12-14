# Human-Readable Foundation Exposition Linkage Sidecar

Date: 2026-06-01
Artifact: `08_foundation_model/human_readable_foundation_exposition.md`
Micro-step: `MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_FROM_ACCEPTED_RECONSTRUCTION`

## Authority Boundary

This sidecar provides audit grounding for displayed equations in the reader-facing exposition. It
is not main prose and must not be copied into the reader-facing artifact.

## Displayed Equation Linkage

| foundation_equation_id | exposition_label | visible source reference in prose | source_id | source_equation_id | notation_ids_or_resolution | derivation_obligation_id | code_alignment_id_or_certificate | accepted_substrate_resolution | pass_fail |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `FEQ-MS08-001` | `eq:sdf` | Gertler and Karadi (2013, eq. 4) | `SRC-BGS-001` | `SEQ-GK2013-004` | `source_grounded_notation_contract.md` | `DER-DU-006` | `ALIGN-007` | MS01-MS06 plus substrate gate accepted | PASS |
| `FEQ-MS08-002` | `eq:bank-balance-net-worth` | Gertler and Karadi (2013, eqs. 7-8) | `SRC-BGS-001` | `SEQ-GK2013-007`; `SEQ-GK2013-008` | `source_grounded_notation_contract.md` | `DER-DU-009`; `DER-DU-010` | `ALIGN-002`; `ALIGN-010` | MS01-MS06 plus substrate gate accepted | PASS |
| `FEQ-MS08-003` | `eq:banker-value` | Gertler and Karadi (2013, eq. 9) | `SRC-BGS-001` | `SEQ-GK2013-009`; `SEQ-GK2013-D069` | `source_grounded_notation_contract.md`; delta notation | `DER-DU-011`; `DER-DU-069`; `DER-DU-070` | `ALIGN-003`; no direct GK code | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-004` | `eq:incentive` | Gertler and Karadi (2013, eq. 10) | `SRC-BGS-001` | `SEQ-GK2013-010`; `SEQ-GK2013-D072` | `source_grounded_notation_contract.md` | `DER-DU-012`; `DER-DU-072` | `ALIGN-003` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-005` | `eq:bank-sdf` | Gertler and Karadi (2013, eqs. 11 and 16) | `SRC-BGS-001` | `SEQ-GK2013-011`; `SEQ-GK2013-017`; `SEQ-GK2013-D073`; `SEQ-GK2013-D074` | `source_grounded_notation_contract.md`; delta notation | `DER-DU-013`; `DER-DU-019`; `DER-DU-073`; `DER-DU-074` | `ALIGN-009` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-006` | `eq:spread-focs` | Gertler and Karadi (2013, eqs. 12-13) | `SRC-BGS-001` | `SEQ-GK2013-012`; `SEQ-GK2013-013`; `SEQ-GK2013-D077`; `SEQ-GK2013-D078` | `source_grounded_notation_contract.md` | `DER-DU-014`; `DER-DU-015`; `DER-DU-077`; `DER-DU-078` | `ALIGN-004`; `ALIGN-005` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-007` | `eq:relative-spreads` | Gertler and Karadi (2013, eq. 22) | `SRC-BGS-001` | `SEQ-GK2013-014`; `SEQ-GK2013-024`; `SEQ-GK2013-D079` | `source_grounded_notation_contract.md` | `DER-DU-016`; `DER-DU-026`; `DER-DU-079` | `ALIGN-005` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-008` | `eq:leverage` | Gertler and Karadi (2013, eqs. 14-15) | `SRC-BGS-001` | `SEQ-GK2013-015`; `SEQ-GK2013-016`; `SEQ-GK2013-D082`; `SEQ-GK2013-D083` | `source_grounded_notation_contract.md` | `DER-DU-017`; `DER-DU-018`; `DER-DU-082`; `DER-DU-083` | `ALIGN-003` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-009` | `eq:aggregate-bank-constraint` | Gertler and Karadi (2013, eq. 17) | `SRC-BGS-001` | `SEQ-GK2013-018`; `SEQ-GK2013-D084` | `source_grounded_notation_contract.md` | `DER-DU-020`; `DER-DU-084` | `ALIGN-003`; `ALIGN-012` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-010` | `eq:aggregate-net-worth` | Gertler and Karadi (2013, eq. 18) | `SRC-BGS-001` | `SEQ-GK2013-019`; `SEQ-GK2013-D085`; `SEQ-GK2013-D086` | `source_grounded_notation_contract.md` | `DER-DU-021`; `DER-DU-085`; `DER-DU-086` | `ALIGN-010` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-011` | `eq:cb-balance-sheet` | Gertler and Karadi (2013, eqs. 19-20) | `SRC-BGS-001` | `SEQ-GK2013-020`; `SEQ-GK2013-021`; `SEQ-GK2013-022`; `SEQ-GK2013-D087`; `SEQ-GK2013-D088` | `source_grounded_notation_contract.md` | `DER-DU-022`; `DER-DU-023`; `DER-DU-024`; `DER-DU-087`; `DER-DU-088` | `ALIGN-012` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-012` | `eq:qe-inequality` | Gertler and Karadi (2013, eq. 21) | `SRC-BGS-001` | `SEQ-GK2013-023`; `SEQ-GK2013-D089` | `source_grounded_notation_contract.md` | `DER-DU-025`; `DER-DU-089`; `DER-DU-090`; `DER-DU-091`; `DER-DU-092` | `ALIGN-012`; `ALIGN-004`; `ALIGN-005` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-013` | `eq:household-asset-demands` | Gertler and Karadi (2013, eq. 23) | `SRC-BGS-001` | `SEQ-GK2013-026`; `SEQ-GK2013-D094`; `SEQ-GK2013-D095`; `SEQ-GK2013-D098` | `source_grounded_notation_contract.md`; delta notation | `DER-DU-028`; `DER-DU-094`; `DER-DU-095`; `DER-DU-098` | `ALIGN-013` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-014` | `eq:household-market-clearing` | Gertler and Karadi (2013, eqs. 24-25) | `SRC-BGS-001` | `SEQ-GK2013-027`; `SEQ-GK2013-028`; `SEQ-GK2013-D096`; `SEQ-GK2013-D097` | `source_grounded_notation_contract.md` | `DER-DU-029`; `DER-DU-030`; `DER-DU-096`; `DER-DU-097` | `ALIGN-012` | MS01-MS06 plus delta accepted | PASS |
| `FEQ-MS08-015` | `eq:capital-accumulation` | Gertler and Karadi (2013, eq. 32) | `SRC-BGS-001` | `SEQ-GK2013-032`; `SEQ-GK2013-D099` | `source_grounded_notation_contract.md` | `DER-DU-034`; `DER-DU-099` | `ALIGN-015` | MS01-MS06 plus delta accepted | PASS |

## Reader-Facing Metadata Pollution Check

| forbidden raw metadata pattern | found in main exposition? | evidence | verdict |
| --- | --- | --- | --- |
| `foundation_equation_id` | no | only in sidecar | PASS |
| `source_id` / `source_id=` | no | only in sidecar | PASS |
| `source_equation_id` | no | only in sidecar | PASS |
| `notation_id` / `notation_ids` | no | only in sidecar | PASS |
| `derivation_obligation_id` | no | only in sidecar | PASS |
| `code_alignment_id` | no | only in sidecar | PASS |
| raw NC01-NC10 rows | no | not present in main exposition | PASS |

## Non-Claims

```text
not_thesis_progress
not_Snapshot_08_authorized
not_executable_validation
not_benchmark_completion
not_product_capability
```
