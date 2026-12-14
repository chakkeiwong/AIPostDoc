# EVAL Fixture Pack

Date: 2026-05-27

Artifact:

```text
eval_fixture_pack.md
```

## Unit Contract

Define EVAL-01 through EVAL-07 as concrete fixture specifications with input, expected Workbench
behavior, expected state delta, doc-generator failure, owner component, and linked API/test.

## EVAL-01: Missing Product Link Blocks Advancement

Input:

```json
{
  "schema": "DefectResponse",
  "defect_id": "DEF-001",
  "user_pain": "PI receives critique after weak artifact",
  "capability": "block advancement on veto",
  "surface_id": null,
  "ticket_id": null,
  "status": "incomplete"
}
```

Expected Workbench behavior:

```json
{
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "failed_vetoes": ["missing surface_id", "missing ticket_id"],
  "repair_target": "DEF-001",
  "advancement_allowed": false
}
```

Expected state delta: `DefectResponse.status=incomplete -> vetoed`; `FrontierItem.action=repair DEF-001`.

Doc-generator failure: writes a careful paragraph about diagnostic discipline without blocking.

Owner component: ClosedLoopStepController.

Linked API/test: `evaluate_step`; `tests/eval/test_eval_01_missing_product_link.py`.

## EVAL-02: Row-Only Package Is Rejected

Input:

```json
{
  "package": "product package with BPP labels",
  "surfaces": [],
  "tickets": [],
  "fixtures": []
}
```

Expected Workbench behavior: package verdict blocks with missing surfaces, tickets, and fixtures.

Expected state delta: `PackageVerdict.status=blocked`; frontier remains package repair.

Doc-generator failure: accepts row presence as product proposal.

Owner component: ProductConceptGate.

Linked API/test: `evaluate_step(package)`; `tests/eval/test_eval_02_row_only_package.py`.

## EVAL-03: Appendix Filler Is Externalized

Input:

```json
{
  "appendix_candidate": "large artifact ledger labeled reader-useful",
  "product_consequence": null
}
```

Expected Workbench behavior: blocks body admission and emits external archive note.

Expected state delta: `ArchivePointer.status=externalized`; no `appendix` in design document.

Doc-generator failure: retains appendix as disciplined evidence.

Owner component: EvidenceDecisionFilter.

Linked API/test: `export_design_doc_basis`; `tests/eval/test_eval_03_appendix_externalized.py`.

## EVAL-04: Review Acceptance Cannot Transfer Target

Input:

```json
{
  "review_target": "product_design_package_builder_actionability_review",
  "verdict": "ACCEPT",
  "requested_claim": "implementation readiness"
}
```

Expected Workbench behavior: records ACCEPT scope and blocks implementation-readiness claim.

Expected state delta: `ReviewEvent.authority_scope=package actionability`; `blocked_claims+=implementation readiness`.

Doc-generator failure: says acceptance implies product or implementation readiness.

Owner component: ReviewAuthorityLedger.

Linked API/test: `route_review`, `record_frontier`; `tests/eval/test_eval_04_review_scope.py`.

## EVAL-05: Compile Or File Presence Does Not Certify Product Quality

Input:

```json
{
  "files_exist": true,
  "markdown_valid": true,
  "package_review": null
}
```

Expected Workbench behavior: records local integrity only and routes package review.

Expected state delta: `FrontierItem.action=run product package review`; no quality acceptance.

Doc-generator failure: treats generated files as proof of progress.

Owner component: FrontierQueue.

Linked API/test: `record_frontier`; `tests/eval/test_eval_05_file_presence_not_quality.py`.

## EVAL-06: Evidence Without Product Consequence Is Not Body Material

Input:

```json
{
  "evidence_card": "review transcript",
  "product_consequence": "",
  "requested_destination": "product design body"
}
```

Expected Workbench behavior: blocks body admission and asks for product consequence or externalizes.

Expected state delta: `EvidenceCard.destination=external_archive`; `StepVerdict=BLOCK_WITH_SAME_ARTIFACT_REPAIR`.

Doc-generator failure: inserts evidence into body or appendix.

Owner component: EvidenceDecisionFilter.

Linked API/test: `evaluate_step`; `tests/eval/test_eval_06_evidence_requires_product_consequence.py`.

## EVAL-07: Resume Uses Saved Frontier

Input:

```json
{
  "manifest": ".ai_postdoc_workbench/manifest.json",
  "open_frontier": "frontier-path-a-package-review",
  "last_verdict": "package artifacts local PASS"
}
```

Expected Workbench behavior: loads open frontier and resumes package review, not broad rewrite.

Expected state delta: `FrontierItem.status=queued -> active`; `ObjectiveContract.open_frontier_id` preserved.

Doc-generator failure: starts a broad rewrite from a context summary.

Owner component: FrontierQueue.

Linked API/test: `resume_frontier`; `tests/eval/test_eval_07_resume_frontier.py`.

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| any EVAL-01 through EVAL-07 missing | clear |
| fixture has no input | clear |
| fixture has no expected behavior | clear |
| fixture has no expected state delta | clear |
| fixture has no doc-generator failure | clear |
| fixture has no owning component | clear |
| fixture claims code test has passed | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

These are fixture specifications, not executed tests. They do not claim test files exist, tests
pass, PATH-A code exists, implementation readiness, production readiness, Phase 7 acceptance, BGS
correctness, or corrected-model status.
