# BGS No-Run Authoring Template Review Prompt

Date: 2026-06-10

Review target:

```text
bgs_no_run_authoring_template_review
```

You are a skeptical reviewer. Inspect the no-run authoring template package and decide whether it
passes as a comments-only metadata-preservation surface. Do not certify BGS correctness, branch
truth, executable readiness, YAML readiness, thesis progress, product capability, implementation
readiness, or funding readiness.

## Files To Inspect

Package root:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_authoring_template_2026_06_10/
```

Required files:

```text
README.md
no_run_authoring_template.md
branch_metadata_schema.md
row_to_template_comment_map.md
branch_survival_checklist.md
source_anchor_comment_map.md
blocked_actions.md
non_claims.md
close_record.md
```

Plan:

```text
docs/plans/bgs_no_run_authoring_template_plan_2026_06_10.md
```

Upstream dossier:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/
```

## Required Review Rows

| row | question | verdict |
| --- | --- | --- |
| required files | Do all nine required package files exist? | `PASS | BLOCK` |
| comments-only boundary | Does the package avoid `.mod`, YAML, executable syntax, calibration, initial values, and runtime commands? | `PASS | BLOCK` |
| variant survival | Are `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B` all present as separate worlds? | `PASS | BLOCK` |
| branch survival | Are L64A/L64B/L64C plus retained `L68-B` and `EQ8-B` visible? | `PASS | BLOCK` |
| row survival | Are `NRP-012` to `NRP-015C`, `NRP-017B`, `NRP-009`, `NRP-028`, and `NRP-029` visible? | `PASS | BLOCK` |
| source anchors | Do comment blocks map to accepted source-anchor IDs? | `PASS | BLOCK` |
| blocked actions | Are `.mod`, YAML, pydsge, Dynare, runtime, empirical, singleton, corrected-model, thesis, product, and implementation blocks explicit? | `PASS | BLOCK` |
| no overclaim | Does the package avoid claiming or implying BGS correctness, executable readiness, or singleton/corrected-model status? | `PASS | BLOCK` |
| close record | Does the close record preserve diagnostics, non-claims, and a bounded next-frontier selector? | `PASS | BLOCK` |

## Valid Top-Level Verdicts

Choose exactly one:

```text
ACCEPT_NO_RUN_AUTHORING_TEMPLATE
REJECT_TEMPLATE_BECAME_EXECUTABLE
REJECT_BRANCH_COLLAPSE
REJECT_ROW_OR_SOURCE_ANCHOR_GAP
REJECT_BLOCKED_ACTIONS_MISSING
REJECT_OVERCLAIM
```

If rejecting, list the smallest concrete repair. If accepting, state the exact certification scope.
