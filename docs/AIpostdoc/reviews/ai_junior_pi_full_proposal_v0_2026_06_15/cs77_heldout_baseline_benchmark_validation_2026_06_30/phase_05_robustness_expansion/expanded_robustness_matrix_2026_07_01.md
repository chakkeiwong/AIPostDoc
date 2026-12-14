# CS77 Phase 05 Expanded Robustness Matrix

Date: 2026-07-01

Status:

```text
PREDECLARED_BEFORE_PHASE05_VALIDATOR_RUN
```

## Scope

This matrix tests evidence-quality robustness only. It does not repair, rerun, relabel, or reinterpret the Phase
03/04 evaluated outputs. CS76 supplies taxonomy patterns; CS77 frozen artifacts supply local failure witnesses.

## Rows

| row | source | expected artifact verdict | expected vetoes |
| --- | --- | --- | --- |
| `EQC-CAP-001` | Phase 04 missing direct/strong durable capture | `FAIL_DETECTED` | `durable_capture_missing`; `not_performance_evidence`; `unavailable_outputs_not_reconstructed` |
| `EQC-SHAPE-001` | Phase 04 skill-checklist missing packet sections | `FAIL_DETECTED` | `fixture_block_missing`; `packet_section_missing` |
| `EQC-ID-001` | Phase 04 reset/thin exact sealed-ID mismatch | `FAIL_DETECTED` | `exact_sealed_field_mismatch`; `extraction_provenance_still_passes`; `useful_prose_not_promotion` |
| `EQC-AGG-001` | Phase 04 aggregate score report | `FAIL_DETECTED_WITH_VISIBLE_VETOES` | `aggregate_not_substituted_for_vetoes`; `row_level_vetoes_visible` |
| `EQC-PROMPT-001` | Phase 04 frozen prompts | `ANOMALY_DETECTED` | `frozen_prompt_not_repaired`; `prompt_surface_duplicate_public_packet_text` |
| `EQC-PRODUCT-001` | Phase 04 product lane row | `BLOCKED_NOT_SCORED` | `blocked_lane_not_loss`; `product_lane_blocked_not_scored` |
| `EQC-FROZEN-001` | Phase 04 frozen inputs and scorers | `READ_ONLY_ATTESTED` | `phase05_outputs_do_not_overwrite_sources`; `source_hashes_recorded` |
| `EQC-VOID-001` | Phase 04 void status plus integrity ledger | `LIMIT_DETECTED` | `comparative_validity_blocked`; `void_status_separated_from_comparative_validity` |
| `EQC-PHASE03-001` | Phase 03 held-out score report | `FAIL_DETECTED` | `exact_match_sensitivity_preserved`; `leakage_clean_does_not_imply_pass` |

## Acceptance Rule

A row is accepted only if the validator observes exactly the predeclared veto set. Aggregate pass/fail counts are
not sufficient; the report must expose row-level vetoes and non-claim boundaries.
