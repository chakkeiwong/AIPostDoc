# Supervised PI-Facing Workbench Pilot Decision Contract

Date: 2026-06-10

Plan:

```text
docs/plans/ai_postdoc_supervised_pi_facing_workbench_pilot_preflight_2026-06-10.md
```

Selected artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

## Question

```text
Can Workbench reduce PI objective-memory loss on one live BGS controller artifact by making the
allowed restart, forbidden restarts, and same-artifact repair boundary unambiguous?
```

## PI Decision

```text
Approve the next BGS reconstruction action as whole-paper annotation plus hypothesis-node registry,
with line 64 demoted to a child node, or block/repair the controller because it still does not make
the next safe action clear enough.
```

## Baseline Comparator

The comparator is the selected controller before the pilot repair: a strong research-control note
whose restart boundary was distributed across purpose, evidence-contract, execution-order,
PATH-C-status, and non-claim sections.

## Primary Pass Criterion

The pilot passes only if the selected artifact itself, not merely a sidecar, lets a skeptical PI or
future agent recover:

```text
one exact allowed restart
complete forbidden restart set
same-artifact repair rule
no stronger scientific/product/funding claim
```

## Veto Diagnostics

| veto | status required |
| --- | --- |
| line-64-only top-level restart remains reachable | must be blocked |
| candidate model authoring is authorized | must be blocked |
| `.mod`, YAML, pydsge, Dynare, or runtime/debugging work is authorized | must be blocked |
| sidecar hides ambiguity while source artifact remains unclear | must be blocked |
| BGS correctness, thesis progress, product capability, implementation readiness, or funding-panel readiness is implied | must be blocked |

## Exact Allowed Restart

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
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

## Non-Claims

This decision contract supports only a supervised PI-facing restart-boundary decision on one
artifact. It does not certify BGS correctness, executable readiness, product capability,
implementation readiness, funding readiness, thesis progress, or unsupervised autonomy.
