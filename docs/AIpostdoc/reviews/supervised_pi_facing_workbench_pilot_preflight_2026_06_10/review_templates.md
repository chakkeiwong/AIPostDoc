# Review Templates For Supervised PI-Facing Pilot

Date: 2026-06-10

## Checklist Validation Template

Use this checklist on the generated pilot package.

| check | verdict | note |
| --- | --- | --- |
| selected artifact path present | PASS/BLOCK | exact path to BGS whole-paper annotation controller |
| PI decision present | PASS/BLOCK | one-sentence approve/block decision |
| weak artifact or current artifact summary present | PASS/BLOCK | artifact failure or already-sufficient boundary visible |
| block reason present if weak artifact blocks | PASS/BLOCK | wrong-next-action risk named |
| same-artifact repair target present | PASS/BLOCK | no broad sidecar-only repair |
| allowed restart exact | PASS/BLOCK | `NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE` |
| `restart.json` present | PASS/BLOCK | machine-readable restart record exists |
| forbidden restarts complete | PASS/BLOCK | runtime/debugging, candidate authoring, YAML edits, `.mod`, BGS correctness, thesis/product/funding claims |
| supervision-loss metric evaluated | PASS/BLOCK | reader can recover decision without repo-history rescue |
| non-claims explicit | PASS/BLOCK | no scientific/product/funding/thesis overclaim |

Top-level verdict:

```text
PASS
PASS_WITH_LIMITS
BLOCK
```

## Local Common-Sense Review Template

Review target:

```text
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/record.md
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/restart.json
selected artifact after any allowed same-artifact patch
```

Questions:

1. Can a PI state the decision in one sentence?
2. Can a future agent name the allowed restart without opening prior repo history?
3. Are the tempting wrong restarts visibly unavailable?
4. If the pilot blocked, is the repair same-artifact and concrete?
5. Does any wording imply BGS correctness, model-file readiness, runtime readiness, thesis progress,
   product capability, implementation readiness, or funding/panel readiness?
6. Would a PI need another meeting to rediscover what the artifact was supposed to decide?

Verdict:

```text
PASS / PASS_WITH_LIMITS / BLOCK
```

## Fresh Reviewer Prompt Template

```text
Read-only review. Target pilot package:
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_2026_06_10/

Selected source artifact:
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md

Question: Does the pilot package reduce PI objective-memory loss for the selected BGS controller
artifact? A PASS means a skeptical PI can tell what decision is being made, why wrong restarts are
blocked, what exact next action is allowed, and what claims remain forbidden. Do not judge BGS
scientific correctness or product capability.

Required checks:
- exact allowed restart is NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE;
- forbidden restarts include line64-only top-level restart, candidate model authoring, clean .mod
  creation, YAML edits, pydsge/Dynare/runtime work, BGS correctness, thesis progress, product
  capability, implementation readiness, and funding/panel readiness;
- same-artifact repair if blocked;
- no sidecar-only hiding of source artifact ambiguity;
- no overclaim.

Return TOP_VERDICT: PASS, PASS_WITH_LIMITS, or BLOCK. List blockers first.
```

## Close Record Template

Required fields:

```text
plan
selected_artifact
PI_decision
weak_verdict
repaired_or_confirmed_verdict
allowed_restart
forbidden_restarts
supervision_loss_metric_status
review_verdicts
source_artifact_patch_status
next_frontier
non_claims
```
