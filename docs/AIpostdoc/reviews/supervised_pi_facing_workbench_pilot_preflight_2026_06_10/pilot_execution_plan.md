# Supervised PI-Facing Workbench Pilot Execution Plan

Date: 2026-06-10

Status:

```text
PREFLIGHT_PLAN_READY_PENDING_USER_APPROVAL
```

## Selected Pilot Artifact

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

## Pilot Objective

Run one Workbench pilot on the selected BGS controller artifact to test whether Workbench can reduce
PI supervision loss by making the allowed restart and forbidden restarts unambiguous.

## Do Not Start Without Approval

This plan is ready for approval, but the pilot is not yet executed. Execution requires explicit user
approval because it will inspect and potentially patch the selected research-control artifact.

## Scope

Allowed during pilot execution:

- read the selected artifact and its immediate supporting BGS predecessor-baseline package;
- create a pilot package under:

```text
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/
```

- write `weak_artifact.md`, `repaired_artifact.md`, `decision_contract.md`, `record.md`,
  `restart.json`, checklist validation, local review, fresh review if available, and close record;
- if the weak artifact blocks, patch only the selected artifact's restart/decision block or add a
  small visible Workbench pilot block;
- update the central trial/pilot ledger.

Forbidden during pilot execution:

```text
candidate_model_authoring
clean_mod_file_creation
yaml_editing
pydsge_installation
pydsge_runtime_ladder
dynare_runtime_debugging
obc_validation
likelihood_validation
posterior_validation
empirical_replication
bgs_correctness_claim
thesis_progress_claim
snapshot_finality_claim
product_capability_claim
implementation_readiness_claim
funding_panel_readiness_claim
```

## Required Outputs

```text
weak_artifact.md
repaired_artifact.md
decision_contract.md
record.md
restart.json
checklist_validation.md
local_common_sense_review.md
fresh_review.md or review_unavailable_note.md
close_record.md
```

## Pass Criteria

The pilot passes only if:

1. the weak artifact either blocks with a clear same-artifact repair frontier, or passes only after the
   selected artifact already contains the needed boundary;
2. the repaired artifact or confirmed artifact names the allowed restart:

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

3. `restart.json` preserves the same allowed restart;
4. forbidden restarts include runtime/debugging, candidate authoring, YAML edits, `.mod` creation,
   BGS correctness, thesis progress, product capability, and funding/panel readiness;
5. local and fresh reviews can answer the PI decision without repo-history rescue;
6. no scientific/runtime/product/funding claim is promoted.

## Block Criteria

Block if:

- the selected artifact's current wording still allows line-64-only top-level restart;
- the allowed restart is not exact;
- the repaired artifact requires broad redesign rather than same-artifact repair;
- the pilot package uses sidecar evidence to hide that the selected artifact remains unclear;
- any output authorizes candidate model authoring, runtime/debugging, or stronger claims.

## Stop Condition

Stop after one pilot package and close record. If blocked, name same-artifact repair or stop. Do not
continue into the whole-paper annotation itself.

## Next Human Decision After Pilot

If pilot passes:

```text
Approve or reject execution of NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE.
```

If pilot blocks:

```text
Repair the selected controller artifact's decision/restart boundary or choose another pilot target.
```
