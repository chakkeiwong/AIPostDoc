# BGS D102 QE Root Source-Transform Runtime Diagnostic Plan

Date: 2026-06-26

## Phase Objective

D102 follows:

```text
D101_SOURCE_TRANSFORM_PARAMETERIZATION_NOMINATED_FOR_LONGER_PROTOCOL
```

The objective is to run the bounded runtime diagnostic nominated by D101 on the
same D75-D restricted pydsge surface, changing only the root-block coordinate
treatment through a package-local source-transform wrapper. The comparison is
against the existing primitive root-label baseline evidence from D99/D100.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the source-transform root coordinate run materially improve movement and smoke geometry relative to primitive root labels on the same restricted surface? |
| baseline/comparator | D99 primitive root-label smoke: worst R-hat `1.7782`; D100/D101 source-transform evidence: source-transform coordinate geometry materially cleaner than primitive labels. |
| primary criterion | A bounded runtime with finite HDF/logprob artifacts, nonzero movement, and improved root-block smoke diagnostics relative to primitive labels. |
| veto diagnostics | nonfinite targets, zero movement, missing backend files, or no improvement over primitive labels. |
| explanatory diagnostics | root-block R-hats, acceptance, start feasibility, and source-transform vs primitive-coordinate summaries. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source YAML/data/model edit. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d102_qe_root_source_transform_runtime_diagnostic_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| turning a runtime diagnostic into a posterior claim | PASS: D102 only nominates or rejects the coordinate move. |
| repeating primitive-label geometry | PASS: source-transform wrapper is the only intended change. |
| hidden model edits | PASS: no source YAML/data/model edits. |
| controller collapse into short steps | PASS: D102 is a single meaningful runtime package, not a ten-minute fragment. |

Audit verdict:

```text
D102_PLAN_AUDITED_SOURCE_TRANSFORM_RUNTIME_ONLY
```

## Close Conditions

```text
D102_SOURCE_TRANSFORM_RUNTIME_NOMINATED_FOR_FURTHER_PROTOCOL
D102_SOURCE_TRANSFORM_RUNTIME_NOT_SUPPORTED_MOVE_TO_CBL_LEV_NODE
D102_SOURCE_TRANSFORM_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
