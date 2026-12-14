# Input Manifest

Date: 2026-06-14

## Baseline And Source Inputs

| input_id | path | role |
| --- | --- | --- |
| `IN-GK-STUDY-SEQUENCE` | `../canonical_study_copy/canonical_equation_sequence.md` | accepted GK2013 source-led equation order |
| `IN-GK-ANNOTATED` | `../canonical_study_copy/annotated_source_equations.md` | GK2013 annotated source equations |
| `IN-GK-NOTATION` | `../canonical_study_copy/canonical_notation_map.md` | GK2013 notation map |
| `IN-GK-CODE-ALIGN` | `../canonical_study_copy/canonical_to_code_alignment.md` | GK2013/BGS no-direct-code and static alignment |
| `IN-SOURCE-INVENTORY` | `../../source_equation_inventory.md` | accepted source equation rows for GK, SW, BGS, OBC/ZLB |
| `IN-NOTATION-CONTRACT` | `../../source_grounded_notation_contract.md` | source-grounded notation rows and ambiguity controls |
| `IN-DERIVATION-LEDGER` | `../../derivation_obligation_ledger.md` | derivation obligations tied to source rows |
| `IN-EXTENSION-MAP` | `../project_extension_map.md` | BGS extension map from accepted GK2013 foundation |
| `IN-SW-PI-NOTE` | `../../05_pi_reading_notes/sw2007_ecbwp722_pi_reading_note.md` | SW technical reading note |
| `IN-SW-MOD-SEQUENCE` | `../bgs_historical_predecessor_baseline_2026_06_07/sw2007_mod_study_copy/sw2007_mod_equation_sequence.md` | SW/Pfeifer executable macro-backbone study copy |
| `IN-SW-REFRESH` | `../bgs_source_led_baseline_construction_2026_06_11/sw2007_pfeifer_equation_order_refresh.md` | refreshed SW/Pfeifer public witness status |
| `IN-GI-NOTE` | `../../05_pi_reading_notes/gi2015_occbin_pi_reading_note.md` | OBC/OccBin method reading note |
| `IN-BS2020-NOTE` | `../../05_pi_reading_notes/boehl_strobel_2020_zlb_pi_reading_note.md` | ZLB closed-form spell/inference method note |
| `IN-BOEHL2021-NOTE` | `../../05_pi_reading_notes/boehl_2021_obc_pi_reading_note.md` | OBC computational method note |
| `IN-BGS-PI-NOTE` | `../../05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md` | BGS primary paper technical reading note |
| `IN-BGS-YAML` | `../../03_code_and_replication_sources/bgs_rnk_exo.yaml` | BGS static code/YAML witness |
| `IN-SW-MOD` | `../../03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod` | SW/Pfeifer executable macro-backbone witness, not run |
| `IN-BGS-DELTA-CONTRACT` | `../bgs_historical_predecessor_baseline_2026_06_07/bgs_delta_contract_from_baseline.md` | existing BGS delta contract |
| `IN-BRANCH-WITNESS` | `../bgs_survivor_source_dynamic_signature_discrimination_gate_2026_06_14/survivor_discrimination_matrix.md` | current branch/candidate implication source |
| `IN-FINITE-FAMILY-REPORT` | `../bgs_finite_family_non_identifiability_report_2026_06_14/bgs_finite_family_non_identifiability_report.md` | actual-reader-repaired finite-family human summary |

## Boundary

Every input is source or static alignment evidence only. None authorizes runtime debugging,
singleton model claims, BGS correctness, or executable readiness.
