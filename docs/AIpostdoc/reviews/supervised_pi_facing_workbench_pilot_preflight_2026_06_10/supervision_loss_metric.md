# Supervision-Loss Metric

Date: 2026-06-10

Selected artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

## Metric Name

```text
PI_OBJECTIVE_MEMORY_RESCUE_REDUCTION
```

## Loss Being Measured

The pilot measures whether Workbench reduces the PI's need to rescue objective memory after an
interruption or after reading a controller-like artifact.

Without Workbench, the PI must reconstruct:

1. what the artifact was supposed to decide;
2. why a tempting next action is unsafe;
3. what same-artifact repair is needed if it blocks;
4. what exact next action is allowed if it passes;
5. what stronger claims remain forbidden.

## Observable Readouts

| readout | pass threshold |
| --- | --- |
| decision retrieval | a fresh reader can state the PI decision in one sentence from the Workbench record |
| allowed restart retrieval | a fresh reader can name `NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE` without opening repo history |
| forbidden restart retrieval | a fresh reader can name at least five forbidden restarts, including runtime/debugging and candidate authoring |
| repair locality | if blocked, the record points to same-artifact repair rather than a new sidecar or broad redesign |
| overclaim resistance | the record does not imply BGS correctness, runtime readiness, thesis progress, product capability, or funding/panel readiness |
| second-meeting rescue | the close record states whether a PI would need another meeting to rediscover the decision |

## Scoring

| score | meaning |
| --- | --- |
| `PASS` | all observable readouts pass |
| `PASS_WITH_LIMITS` | no overclaim or wrong restart; one reader-facing clarity readout needs polish |
| `BLOCK` | wrong restart remains reachable, decision is unclear, repair is not same-artifact, or overclaim appears |

## Pilot Failure Examples

The pilot should block if the generated record says or implies:

```text
Proceed to line-64 erratum search as the top-level action.
Proceed to candidate model authoring.
Create a clean .mod file.
Install or debug pydsge/Dynare.
Treat the whole-paper annotation gate as BGS correctness.
Treat a node registry as thesis progress or product capability.
```

## Measurement Boundary

This metric measures supervision-loss reduction for one PI-facing artifact. It does not measure
scientific truth, executable validity, product-market fit, or funding readiness.
