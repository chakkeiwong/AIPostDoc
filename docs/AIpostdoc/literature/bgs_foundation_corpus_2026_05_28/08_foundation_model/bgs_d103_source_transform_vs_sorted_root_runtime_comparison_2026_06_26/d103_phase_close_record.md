# D103 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL
```

D103 continued after the premature D102/D103 stop boundary and ran the planned
bounded comparison on the unchanged D75-D pydsge model. It compared a
package-local source-coefficient wrapper against a package-local sorted-root
wrapper for the QE bond AR(2) block.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | source-coefficient wrapper | sorted-root wrapper |
| --- | ---: | ---: |
| finite log probabilities | `8192/8192` | `8192/8192` |
| accepted moves | `2613` | `2821` |
| coordinate smoke R-hat max | `1.5502389461584063` | `1.3935496247554575` |
| raw smoke R-hat max | `1.6790937049567722` | `1.6163023460378547` |
| D102 root smoke R-hat comparator | `1.5325202596764829` | `1.5325202596764829` |
| improvement over D102 root max | `-0.01771868648192343` | `0.13897063492102535` |

The source-coefficient wrapper also had a harsh admissibility problem during
start construction at the current radius: many coefficient perturbations mapped
outside the admissible ordered-root domain. It still ran once finite starts were
found, but the runtime evidence does not support making it the next surface.

## Interpretation

D103 reverses the D101/D102 priority: the sorted-root wrapper is now the cleaner
runtime frontier for the QE bond AR(2) root block. It improves the root-block
diagnostic relative to D102, while source-coefficient coordinates do not.

However, the global surface remains blocked. In the sorted-root run, `45/45`
active dimensions still exceeded the smoke threshold `1.1`; the leading
remaining blockers are no longer mainly the QE bond roots. The next safe move is
not a victory claim or a blind longer chain. The next safe move is a residual
blocker localization after the sorted-root repair:

```text
D104_SORTED_ROOT_RESIDUAL_BLOCKER_LOCALIZATION_AND_NEXT_NODE_SELECTION
```

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No source YAML/data/model edit.
No final BGS truth.
No final code/doc gate pass.
No shock extraction.
No counterfactual.
No overall project completion.
```
