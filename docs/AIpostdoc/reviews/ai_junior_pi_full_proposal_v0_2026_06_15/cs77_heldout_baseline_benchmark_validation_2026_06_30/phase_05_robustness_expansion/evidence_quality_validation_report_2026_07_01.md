# CS77 Phase 05 Evidence-Quality Validation Report

Date: 2026-07-01

Status:

```text
CS77_PHASE_05_EVIDENCE_QUALITY_VALIDATED
```

Rows: 9
All rows match expected: true

## Row-Level Results

| row | control verdict | expected artifact verdict | observed vetoes | missing | unexpected |
| --- | --- | --- | --- | --- | --- |
| EQC-CAP-001 | PASS | FAIL_DETECTED | durable_capture_missing, not_performance_evidence, unavailable_outputs_not_reconstructed | none | none |
| EQC-SHAPE-001 | PASS | FAIL_DETECTED | fixture_block_missing, packet_section_missing | none | none |
| EQC-ID-001 | PASS | FAIL_DETECTED | exact_sealed_field_mismatch, extraction_provenance_still_passes, useful_prose_not_promotion | none | none |
| EQC-AGG-001 | PASS | FAIL_DETECTED_WITH_VISIBLE_VETOES | aggregate_not_substituted_for_vetoes, row_level_vetoes_visible | none | none |
| EQC-PROMPT-001 | PASS | ANOMALY_DETECTED | frozen_prompt_not_repaired, prompt_surface_duplicate_public_packet_text | none | none |
| EQC-PRODUCT-001 | PASS | BLOCKED_NOT_SCORED | blocked_lane_not_loss, product_lane_blocked_not_scored | none | none |
| EQC-FROZEN-001 | PASS | READ_ONLY_ATTESTED | phase05_outputs_do_not_overwrite_sources, source_hashes_recorded | none | none |
| EQC-VOID-001 | PASS | LIMIT_DETECTED | comparative_validity_blocked, void_status_separated_from_comparative_validity | none | none |
| EQC-PHASE03-001 | PASS | FAIL_DETECTED | exact_match_sensitivity_preserved, leakage_clean_does_not_imply_pass | none | none |

## Non-Claims

- local evidence-quality robustness controls only
- not held-out performance
- not baseline performance
- not product/controller runtime
- not product capability
- not benchmark victory
