# Selected Artifact PI Decision Contract

Date: 2026-06-10

## Selected Artifact

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

Artifact class:

```text
active BGS research-control artifact
```

Pilot role:

```text
first supervised PI-facing Workbench pilot target
```

## PI Decision

The PI decision is:

```text
Should the next BGS reconstruction action be authorized as a whole-paper annotation and
hypothesis-node registry pass, with line-64 demoted to a child node, or should the artifact be
blocked/repaired because it still does not make the next safe action clear enough?
```

The PI is not deciding whether BGS is correct, whether a `.mod` file should be authored, whether
pydsge/Dynare should run, or whether Snapshot 08 makes thesis progress.

## Reader

Primary reader:

```text
skeptical PI supervising BGS reconstruction and AI-agent execution
```

Secondary readers:

```text
junior researcher or agent resuming the lane
technical reviewer checking that runtime/candidate authoring remains blocked
```

## Required Workbench Behavior

Workbench must produce a pilot package that answers:

| field | required answer |
| --- | --- |
| weak artifact | what in the selected controller is still ambiguous, too broad, or too controller-like |
| block reason | why a future agent could resume from the wrong next action |
| same-artifact repair target | what precise text/block in the same controller should be repaired if blocked |
| pass condition | what makes the controller adequate for the next forensic action |
| allowed restart | one exact next action |
| forbidden restarts | runtime/debugging, candidate authoring, YAML edits, `.mod` creation, BGS correctness, thesis progress, product capability |

## Allowed Restart If Pilot Passes

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

The allowed restart is a source-forensic writing/annotation action only:

```text
create_or_update bgs_whole_paper_annotated_companion_2026_06_09.md
create_or_update bgs_hypothesis_node_registry_2026_06_09.md
create_or_update bgs_typo_ambiguity_branch_ledger_2026_06_09.md
create_or_update bgs_annotation_to_node_crosswalk_2026_06_09.md
```

## Forbidden Restarts

```text
line64_only_erratum_hunt_as_top_level_frontier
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

## Evidence Boundary

Pilot output may support:

```text
The selected controller does or does not preserve the next safe BGS forensic action clearly enough
for a PI-supervised restart.
```

Pilot output may not support:

```text
BGS model correctness
executable validation
candidate model readiness
runtime readiness
thesis progress
AI-Postdoc product capability
funding/panel readiness
unsupervised autonomy
```

## Expected Weakness To Test

The selected artifact is strong but still risky because it is a controller-like document. A future agent
could:

- treat the gate as permission to write the annotation package without a PI-readable block/pass record;
- tunnel back to line 64 as the top-level action;
- start candidate model authoring from the hypothesis-tree language;
- treat a registry or node table as scientific progress;
- resume runtime/debugging because the broader forensic gate feels accepted.

The pilot should test whether Workbench can make those routes visibly unavailable.

## Non-Claims

This decision contract does not execute the pilot and does not modify the selected artifact.
