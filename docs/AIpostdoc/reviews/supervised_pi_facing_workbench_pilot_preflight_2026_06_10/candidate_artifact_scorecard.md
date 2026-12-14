# Candidate Artifact Scorecard

Date: 2026-06-10

Preflight plan:

```text
docs/plans/ai_postdoc_supervised_pi_facing_workbench_pilot_preflight_2026-06-10.md
```

## Selection Criteria

| criterion | meaning |
| --- | --- |
| active research artifact | artifact is part of a live lane, not archival cleanup |
| PI decision exists | a PI can approve, block, or redirect a concrete next action |
| wrong-next-action risk | artifact can plausibly cause a future agent to resume from a tempting but invalid action |
| bounded pilot fit | Workbench can produce a useful weak/repair/restart record without editing science in preflight |
| supervision-loss value | pilot would test whether Workbench reduces repo-history rescue, second-meeting rediscovery, or wrong-next-action drift |
| non-runtime safety | pilot can run without pydsge/Dynare/GPU/long scientific runtime |

Scoring: 0 low, 1 partial, 2 strong.

## Candidates

| candidate | artifact | active | PI decision | wrong-next-action risk | bounded fit | supervision-loss value | non-runtime safety | total | verdict |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md` | 2 | 2 | 2 | 2 | 2 | 2 | 12 | SELECT |
| B | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/source_static_model_file_readiness_gate_2026_06_08.md` | 2 | 2 | 2 | 1 | 2 | 2 | 11 | DEFER |
| C | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08e_source_led_dense_closure_polish_close.md` | 1 | 1 | 1 | 1 | 1 | 2 | 7 | REJECT_FOR_PILOT |
| D | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08f_first_year_self_contained_foundation_close.md` | 1 | 1 | 1 | 1 | 1 | 2 | 7 | REJECT_FOR_PILOT |
| E | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md` | 1 | 1 | 2 | 2 | 1 | 2 | 9 | REJECT_ALREADY_TRIALED |

## Selected Candidate

```text
Candidate A: BGS whole-paper annotation and hypothesis-tree controller
```

Selected artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

## Why Candidate A Wins

Candidate A is the best first supervised PI-facing pilot target because it is a live research-control
artifact at a real decision point. It corrected an over-narrow PATH-C line-64 frontier by requiring a
whole-paper annotation and hypothesis-tree gate. That is exactly the kind of place where a future agent
can lose objective memory:

```text
line-64 erratum hunt
-> candidate model authoring
-> pydsge/Dynare/runtime debugging
-> BGS correctness or thesis progress claim
```

The PI decision is concrete:

```text
Should the next BGS reconstruction action be the whole-paper annotation and hypothesis-node registry,
with line-64 demoted to a child node, or is the artifact still too controller-like to authorize even
that bounded forensic action?
```

Candidate A is also safe for preflight: it can be scored, contracted, and prepared for Workbench
without editing BGS equations, authoring `.mod` files, running pydsge/Dynare, or claiming scientific
correctness.

## Why Candidate B Is Deferred

The source-static model-file readiness gate is also strong. It has major wrong-next-action risk around
model-file authoring and runtime semantics. It is deferred because it is more downstream and more
tempting to treat as model-file readiness. Candidate A is a better first pilot because it asks whether
Workbench can preserve the higher-level forensic gate before row-level model-file planning begins.

## Why Candidates C And D Are Rejected For This Pilot

MS08E and MS08F are accepted reader-facing Chapter 1 repairs. They are useful scholarly artifacts, but
their next decisions are less risky for the specific PI-facing pilot goal. They are closer to chapter
polish/readability than to active wrong-next-action prevention.

## Why Candidate E Is Rejected

The BGS pydsge runtime-readiness memo already served as Trial A. Reusing it would not test the next
adoption promise. A supervised PI-facing pilot should use a different live artifact.

## Non-Claims

This scorecard does not execute the pilot, certify BGS correctness, authorize candidate model files,
authorize runtime/debugging, or claim product capability.
