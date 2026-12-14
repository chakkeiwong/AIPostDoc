# Weak Artifact Read

Date: 2026-06-10

Selected artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_whole_paper_annotation_hypothesis_tree_controller_2026_06_09.md
```

Verdict before same-artifact repair:

```text
BLOCK_BEFORE_PI_FACING_RESTART_BOUNDARY_REPAIR
```

## PI Decision Being Tested

```text
Should the next BGS reconstruction action be authorized as whole-paper annotation and
hypothesis-node registry, with line 64 demoted to a child node, or should the artifact block because
the safe restart boundary is still not clear enough from the controller itself?
```

## What The Controller Already Did Well

| observed strength | why it mattered |
| --- | --- |
| named `NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE` | gave a real intended restart |
| demoted PATH-C/line-64 work to a child node | prevented the most obvious over-narrow restart in the body text |
| separated annotation, node registry, branch ledger, and crosswalk outputs | kept the next action source-forensic rather than runtime/model-authoring work |
| carried non-claims against BGS correctness, `.mod` readiness, runtime validation, empirical replication, thesis progress, and YAML edits | reduced scientific overclaim risk |

## Blocking Weakness

The controller was strong as a research-control note, but still weak as a PI-facing Workbench
restart artifact. A future agent could recover the intended action only by reading and interpreting
several sections together.

| weak field | blocking issue | wrong restart risk |
| --- | --- | --- |
| PI decision | no compact reader-facing statement of what the PI was deciding | controller could be treated as general permission to continue BGS work |
| forbidden restarts | runtime/model/proposal/funding boundaries were distributed across evidence-contract and non-claim prose | candidate authoring, runtime/debugging, implementation-readiness, or funding-panel language could re-enter |
| line-64 boundary | line 64 was demoted, but not repeated in a restart block | line-64-only erratum hunt could reappear as top-level action after interruption |
| same-artifact repair | no explicit rule saying ambiguity must be repaired in this controller first | a sidecar could hide that the source controller remained ambiguous |
| machine restart | no compact restart payload existed | future automation could not recover the exact allowed restart and forbidden restarts |

## Required Same-Artifact Repair

Patch the selected controller itself with a visible `PI-Facing Workbench Restart Boundary` section
that states:

```text
PI decision
exact allowed restart
allowed source-forensic operations
complete forbidden restarts
same-artifact repair rule
expanded non-claims
```

Sidecar notes are not enough. The selected artifact must carry the boundary because that is where a
future PI or junior agent will resume.

## Non-Claims

This weak read does not claim BGS is wrong, does not reject the controller, and does not authorize
runtime, YAML, `.mod`, candidate-model, thesis, product, implementation, or funding-panel work.
