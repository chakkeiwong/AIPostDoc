# BGS D103 Source-Transform vs Sorted-Root Runtime Comparison Plan

Date: 2026-06-26

## Phase Objective

D103 follows:

```text
D102_SOURCE_TRANSFORM_RUNTIME_NOMINATED_FOR_FURTHER_PROTOCOL
```

The objective is to compare two clean root-coordinate runtime surfaces on the
same D75-D restricted pydsge block:

1. source-transform coordinates based on `rho_qe_b1 = rootb1 + rootb2` and
   `rho_qe_b2 = -rootb1*rootb2`;
2. sorted-root coordinates as a label-symmetry diagnostic.

The point is not to claim posterior validity. The point is to decide which root
coordinate surface is the cleaner next runtime frontier, if either.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which root-coordinate surface is cleaner: source-transform or sorted-root? |
| baseline/comparator | D102 source-transform runtime; D100/D101 root-coordinate evidence; D99 primitive-label root smoke baseline. |
| primary criterion | finite backend, nonzero movement, and lower root-block smoke R-hat on one coordinate surface relative to the other and relative to primitive labels. |
| veto diagnostics | missing finite starts, nonfinite log probs, no movement, or no measurable improvement over D102. |
| explanatory diagnostics | root-pair R-hats, acceptance, start feasibility, Jacobian/domain audit, and comparison against D102 result. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source YAML/data/model edit. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d103_source_transform_vs_sorted_root_runtime_comparison_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| rebranding D102 instead of comparing surfaces | PASS: D103 must run a true sorted-root comparator. |
| confusing weighted diagnostics with runtime diagnostics | PASS: D103 is runtime-only. |
| hidden model edits | PASS: no source YAML/data/model edit. |
| controller collapse into short steps | PASS: one bounded comparison package with explicit close conditions. |

Audit verdict:

```text
D103_PLAN_AUDITED_SOURCE_TRANSFORM_VS_SORTED_ROOT_ONLY
```

## Close Conditions

```text
D103_SOURCE_TRANSFORM_WINS_FOR_NEXT_PROTOCOL
D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL
D103_BOTH_ROOT_COORDINATES_STILL_BLOCKED
D103_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
