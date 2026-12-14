# End-To-End User Workflow Walkthrough

## Unit Contract

Create one concrete walkthrough from user action to persisted frontier.

## Walkthrough

1. User action:

```text
ai-postdoc workbench start \
  --lane industrial-design \
  --artifact docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ \
  --target v4_product_design_thesis_pdf_review
```

2. State change:

`IntakeContractController` writes `ObjectiveContract OC-2026-05-28-v4` with lane, artifact,
target, intended reader, required delta, stop condition, and non-claims.

3. User adds one defect:

```text
ai-postdoc workbench defect add OC-2026-05-28-v4 \
  "Later chapters preserve old repair lineage and dominate the product thesis."
```

4. Initial `DefectResponse`:

```json
{
  "defect_id": "DR-old-lineage",
  "pain": "Reader cannot tell whether this is a product proposal or case repair history.",
  "capability": "Delete, merge, or demote inherited chapters unless tied to product function.",
  "surface": null,
  "component": "ThesisStructureGenerator",
  "data_object": "ChapterRetentionDecision",
  "api": "generate_thesis(structure_map)",
  "ticket": null,
  "test": "PDF-COMP-03",
  "status": "incomplete"
}
```

5. Diagnostic:

```json
{
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "failed_vetoes": ["missing surface", "missing ticket"],
  "repair_target": "DR-old-lineage",
  "advancement_allowed": false
}
```

6. Same-artifact repair:

```json
{
  "surface": "Chapter Retention Matrix",
  "ticket": "S1-STRUCT-02",
  "status": "ready_for_review"
}
```

7. Rerun diagnostic:

```json
{
  "verdict": "PASS",
  "failed_vetoes": [],
  "repair_target": null,
  "advancement_allowed": true
}
```

8. Review/frontier:

`ReviewAuthorityLedger` records `ReviewEvent RV-v4-package` with target
`product_thesis_generation_package_review`. `FrontierQueue` records `FrontierItem FI-v4-builder`
only if package review accepts. If review blocks, the frontier points back to the same artifact row.

9. Doc-generator contrast:

A rule-governed document generator can write a paragraph saying old chapters are demoted. The
Workbench changes whether builder generation is reachable until the matrix row passes.

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Concrete user action present | PASS |
| State change present | PASS |
| Diagnostic verdict present | PASS |
| Same-artifact repair present | PASS |
| Review/frontier event present | PASS |
| Doc-generator contrast present | PASS |

## Same-Artifact Repair Log

```text
No repair required.
```

## Final Verdict

```text
PASS
```
