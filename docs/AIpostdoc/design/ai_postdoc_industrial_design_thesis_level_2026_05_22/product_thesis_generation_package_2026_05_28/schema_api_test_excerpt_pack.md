# Schema/API/Test Excerpt Pack

## Unit Contract

Create concrete schema, API, and test examples that the thesis can quote.

## Schema Example

```json
{
  "object": "ObjectiveContract",
  "objective_id": "OC-2026-05-28-v4",
  "lane": "industrial-design",
  "artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target": "v4_product_design_thesis_pdf_review",
  "reader": "PI/product lead/research engineer",
  "required_delta": "product-first thesis PDF with deletion authority and concrete examples",
  "non_claims": ["implementation readiness", "production readiness", "BGS correctness"],
  "status": "active"
}
```

Invalid example:

```json
{
  "lane": "BGS foundation control",
  "target": "implementation readiness"
}
```

Expected error:

```text
WRONG_LANE_OR_FORBIDDEN_TARGET
```

## API Example

Request:

```json
{
  "api": "evaluate_step",
  "contract_id": "OC-2026-05-28-v4",
  "object_type": "DefectResponse",
  "object_id": "DR-old-lineage"
}
```

Passing result:

```json
{
  "verdict": "PASS",
  "advancement_allowed": true,
  "failed_vetoes": [],
  "repair_target": null
}
```

Failing result:

```json
{
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "advancement_allowed": false,
  "failed_vetoes": ["missing API example", "missing EVAL linkage"],
  "repair_target": "schema_api_test_excerpt_pack.md"
}
```

## Test Examples

EVAL-01:

```text
Input: DefectResponse missing surface and ticket.
Expected Workbench behavior: StepVerdict blocks advancement and names the same DefectResponse row
as repair target.
Doc-generator failure: writes careful prose about the defect and advances anyway.
```

EVAL-07:

```text
Input: event_log.jsonl contains open FrontierItem after review block.
Expected Workbench behavior: resume_frontier returns the open same-artifact repair action.
Doc-generator failure: starts a broad rewrite because the context changed.
```

PDF-COMP-03:

```text
Input: inherited chapter has no named product tie.
Expected thesis generator behavior: cut or demote chapter before PDF generation.
Failure: retain chapter because it existed in the prior PDF.
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Object payload examples present | PASS |
| API request/result/failure examples present | PASS |
| Test inputs and expected behavior present | PASS |
| EVAL-01 details present | PASS |
| EVAL-07 details present | PASS |
| First-sprint linkage present | PASS |

## Same-Artifact Repair Log

```text
No repair required.
```

## Final Verdict

```text
PASS
```
