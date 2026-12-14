# BGS Process-History Inventory Schema

Date: 2026-07-07

## Schema Verdict

```text
PHASE0_INVENTORY_SCHEMA_READY_FOR_MECHANICAL_CLASSIFICATION
```

The inventory schema is a mechanical path/metadata schema. It is sufficient for
episode clustering, but it is not a substitute for reading canonical artifacts.

## Fields

| Field | Meaning |
| --- | --- |
| `path` | Repository-relative path. |
| `root` | Declared corpus root that admitted the file. |
| `size_bytes` | File size in bytes. |
| `extension` | Lowercase file extension or `[none]`. |
| `date_hint` | First `YYYY-MM-DD` or `YYYY_MM_DD` style date parsed from the path. |
| `d_number` | D-number parsed from path, normalized as `DNNN` where possible. |
| `phase_hint` | Phase/MS/snapshot/trial hint parsed from path. |
| `artifact_class` | Heuristic class such as plan, review, result, ledger, code/model, data/runtime output, report/snapshot, figure/image, document, or other. |
| `canonical_candidate` | Heuristic canonical status: likely canonical, canonical candidate, supporting witness, or derivative/support. |

## Artifact-Class Heuristic

The first inventory pass uses conservative string heuristics. These labels are
triage aids only. Phase 3 must select canonical artifacts per episode by
reading enough of the actual artifacts.

Key classes:

```text
plan_or_runbook
review
result_or_close
ledger_or_inventory
candidate_or_node
code_or_model
data_or_runtime_output
reader_report_or_snapshot
figure_or_image
document
hidden_or_build_sidecar
other
```

## Canonical-Candidate Heuristic

Likely canonical files include paths containing terms such as:

```text
master_program
result
close_record
senior_pi_readout
final
verdict
summary
report
readout
review_bundle
phase_result
reset_memo
```

The heuristic intentionally over-includes. It is better for Phase 3 to demote
a candidate than for Phase 1 to hide a likely episode anchor.

## Parse And Use Rule

The TSV inventory must parse with a header and stable tab-delimited rows.
Episode clustering should use the inventory as an index, then read canonical
candidate artifacts before writing episode dossiers.

## Nonclaims

This schema does not certify artifact importance, historical interpretation,
or monograph readiness.
