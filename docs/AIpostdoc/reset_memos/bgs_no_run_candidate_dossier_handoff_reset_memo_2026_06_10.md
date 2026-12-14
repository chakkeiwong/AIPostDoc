# BGS No-Run Candidate Dossier Handoff Reset Memo

Date: 2026-06-10

## Current State

The live BGS reconstruction lane is not at the whole-paper annotation gate anymore. That gate has
already been materially executed and refreshed.

The current accepted chain is:

```text
supervised PI-facing Workbench pilot
-> PI-approved whole-paper annotation gate refresh
-> existing whole-paper annotation/node/crosswalk package verified
-> no-run candidate-authoring protocol accepted with limits
-> no-run candidate variant dossier accepted for planning only
```

The current next frontier is:

```text
PI_SELECT_NO_RUN_AUTHORING_TEMPLATE_OR_LINE64_SOURCE_CODE_WITNESS_PACKAGE
```

Default recommendation:

```text
NO_RUN_AUTHORING_TEMPLATE
```

Use `LINE64_SOURCE_CODE_WITNESS_PACKAGE` instead only if the PI decides line-64 uncertainty is too
infectious for even a no-run, model-file-shaped template.

## Main Handoff Artifacts

Supervised Workbench pilot:

```text
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/close_record.md
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/restart.json
docs/AIpostdoc/reviews/ai_postdoc_workbench_real_artifact_trial_ledger_2026_06_09.md
```

BGS package root:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
```

Approved annotation-gate refresh:

```text
docs/plans/bgs_whole_paper_annotation_gate_approved_refresh_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_gate_approved_refresh_close_2026_06_10.md
```

No-run candidate protocol and review:

```text
docs/plans/bgs_no_run_candidate_authoring_protocol_plan_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_close_record_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_candidate_authoring_protocol_review_2026_06_10.md
```

Candidate variant dossier:

```text
docs/plans/bgs_candidate_variant_dossier_plan_2026_06_10.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/close_record.md
docs/plans/reviews/bgs_candidate_variant_dossier_2026_06_10/review_round_01_accept.md
```

Master-program navigation:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
```

## Do Not Rewind

Do not restart from:

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
line64_only_erratum_hunt_as_top_level_frontier
candidate_model_authoring
clean_mod_file_creation
yaml_editing
pydsge_installation
pydsge_runtime_ladder
dynare_runtime_debugging
```

The whole-paper annotation companion, node registry, ambiguity ledger, and crosswalk already exist.
The refresh close record explicitly says the lane should not rewind to that gate.

## Evidence And Checks

Local verification run after the latest patches:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py
```

Result:

```text
19 passed
```

Claude reviews:

```text
supervised PI-facing pilot fresh review: PASS
no-run candidate-authoring protocol review: ACCEPT_WITH_LIMITS
candidate variant dossier review: ACCEPT
```

All acceptances are bounded. They do not certify BGS correctness, branch truth, mathematical
correctness, executable readiness, product capability, implementation readiness, funding readiness,
or thesis progress.

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```

## Recommended Next Action

Write a short plan for:

```text
NO_RUN_AUTHORING_TEMPLATE
```

The template may be model-file-shaped only in the sense of comments, row IDs, branch metadata, and
source anchors. It must not be a `.mod`, must not edit YAML, must not execute pydsge/Dynare, and
must not choose a singleton BGS model.

The template should test whether the branch metadata from:

```text
VAR-BASE-C
VAR-L64A
VAR-L64B
```

survives in a future authoring surface before any actual candidate file exists.
