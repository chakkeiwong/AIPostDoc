# Surface And Workflow Pack

Date: 2026-05-27

Artifact:

```text
surface_pack.md
```

## Unit Contract

Define concrete UI/CLI/workbench surfaces that a researcher or operator can use. Every surface must
name its goal, entry state, visible state, action path, failure recovery, and downstream artifact
consequence.

## Surface 1: Intake Contract Panel

Surface id:

```text
SURF-ICP-01
```

User goal: start or resume the correct lane without losing non-claims or frontier state.

Entry state: repository path, active artifact path, target review class, optional saved frontier.

Visible state:

```text
objective_id, lane, active_artifact, target_class, intended_reader, non_claims, stop_condition,
open_frontier
```

Action path:

```text
ai-postdoc workbench start --lane industrial-design \
  --artifact docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ \
  --target product_design_package_builder_actionability_review
```

Failure recovery:

- wrong lane returns `WRONG_LANE`;
- missing target returns `MISSING_REVIEW_TARGET`;
- ambiguous artifact returns `AMBIGUOUS_ACTIVE_ARTIFACT`;
- recovery is to repair the start payload before creating any downstream artifact.

Downstream artifact consequence: creates `ObjectiveContract` and initial `FrontierItem`.

## Surface 2: Product Response Board

Surface id:

```text
SURF-PRB-01
```

User goal: convert one case defect into a buildable product response.

Entry state: active `ObjectiveContract` plus defect text.

Visible state:

```text
defect_id, user_pain, capability, surface_id, component, data_object, api_boundary, ticket_id,
test_id, status, missing_fields, last_veto
```

Action path:

```text
ai-postdoc workbench defect add --text "diagnostics did not control execution"
ai-postdoc workbench defect fill DEF-001 --pain "accurate critique after weak artifact"
ai-postdoc workbench defect fill DEF-001 --capability "block advancement on veto"
ai-postdoc workbench defect fill DEF-001 --surface SURF-PRB-01 --component ClosedLoopStepController
ai-postdoc workbench defect fill DEF-001 --data StepVerdict --api evaluate_step --ticket S1-02 --test EVAL-01
ai-postdoc workbench diagnose DEF-001
```

Failure recovery:

- missing surface/ticket returns `BLOCK_WITH_SAME_ARTIFACT_REPAIR`;
- recovery target is the same `DefectResponse` row;
- prose generation remains unavailable.

Downstream artifact consequence: creates or repairs `DefectResponse`, `SurfaceSpec`, `MvpTicket`,
and `StepVerdict`.

## Surface 3: Diagnostic Runner

Surface id:

```text
SURF-DIAG-01
```

User goal: decide whether the current artifact can advance.

Entry state: active object id and diagnostic target.

Visible state:

```text
diagnostic_id, object_id, required_fields, failed_vetoes, repair_target, advancement_allowed
```

Action path:

```text
ai-postdoc workbench diagnose DEF-001 --target defect_response_complete
ai-postdoc workbench diagnose package --target product_design_comparator
```

Failure recovery:

- failed diagnostic returns exact object and field repair;
- recovery is same-artifact patch plus diagnostic rerun.

Downstream artifact consequence: produces `StepVerdict` or `PackageVerdict`.

## Surface 4: Review Router And Authority Ledger

Surface id:

```text
SURF-RRAL-01
```

User goal: route an artifact to review while preventing target transfer.

Entry state: artifact set, review target, comparator basis, non-claims.

Visible state:

```text
review_id, target, artifact_set, comparator_used, verdict, accepted_scope, blocked_claims,
next_frontier
```

Action path:

```text
ai-postdoc workbench review route \
  --target product_design_package_builder_actionability_review \
  --artifacts product_design_package_2026_05_27/*.md
```

Failure recovery:

- missing comparator returns `MISSING_COMPARATOR_AUTHORITY`;
- target stronger than artifact basis returns `INVALID_REVIEW_TARGET_OR_SCOPE`.

Downstream artifact consequence: creates `ReviewEvent` and scoped review prompt.

## Surface 5: Research Frontier Queue

Surface id:

```text
SURF-RFQ-01
```

User goal: resume the next safe action after review, block, outage, or context reset.

Entry state: latest `ReviewEvent`, open vetoes, package state.

Visible state:

```text
frontier_id, action, why_next, dependencies, open_vetoes, safe_to_execute, stop_reason
```

Action path:

```text
ai-postdoc workbench frontier show
ai-postdoc workbench frontier resume frontier-path-a-package-review
```

Failure recovery:

- unresolved veto keeps frontier active;
- unsafe stronger claim returns `FORBIDDEN_FRONTIER_CLAIM`;
- missing dependency returns `MISSING_FRONTIER_DEPENDENCY`.

Downstream artifact consequence: creates or updates `FrontierItem`.

## Cross-Surface Workflow

```text
Intake Contract Panel
-> Product Response Board
-> Diagnostic Runner
-> Review Router And Authority Ledger
-> Research Frontier Queue
-> product design document generation only after package review ACCEPT
```

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| fewer than three concrete surfaces | clear |
| any core surface lacks user goal | clear |
| any core surface lacks entry state | clear |
| any core surface lacks visible state | clear |
| any core surface lacks action path | clear |
| any core surface lacks failure recovery | clear |
| any core surface lacks downstream artifact consequence | clear |
| surface is only a governance label | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

These surfaces are product design artifacts. They do not claim a running UI, CLI implementation,
implementation readiness, production readiness, Phase 7 acceptance, BGS correctness, or
corrected-model status.
