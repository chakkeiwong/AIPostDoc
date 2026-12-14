# BGS D104 Sorted-Root Residual Blocker Localization Plan

Date: 2026-06-26

## Phase Objective

D104 follows:

```text
D103_SORTED_ROOT_WINS_FOR_NEXT_PROTOCOL
```

The objective is to inspect the residual blocker surface after the sorted-root
repair, classify the remaining high-smoke-R-hat dimensions by source/YAML role,
and select the next source-backed debugging node. It must not stop at a table if
a safe next runtime node is clear.

## Evidence Contract

| field | contract |
| --- | --- |
| question | After the QE sorted-root repair, what blocker family remains most responsible for the failed global surface? |
| baseline/comparator | D94 longer transformed-DIME baseline and D103 sorted-root runtime result. |
| primary criterion | ranked residual blocker table with source/YAML role, prior family, equation anchor, D94-to-D103 movement, and next-node recommendation. |
| veto diagnostics | missing D103 artifacts, missing source/YAML anchors, or a recommendation that does not follow from the residual evidence. |
| explanatory diagnostics | top R-hat movement, watched-parameter movement, whether QE root block fell out of the leading blockers, and whether CBL/LEV or nominal/policy/investment block now dominates. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source/model edits. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d104_sorted_root_residual_blocker_localization_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| treating D103 sorted-root as posterior success | PASS: D104 treats it only as a coordinate repair and keeps global surface blocked. |
| blind longer chain after one improvement | PASS: D104 first localizes residual blockers and chooses a source-backed node. |
| overreacting to one top parameter | PASS: classify top blocker families, not only the maximum R-hat row. |
| governance drift | PASS: D104 must produce a next executable/source-backed debugging frontier if evidence permits. |

Audit verdict:

```text
D104_PLAN_AUDITED_RESIDUAL_BLOCKER_LOCALIZATION_ONLY
```

## Close Conditions

```text
D104_NOMINAL_POLICY_INVESTMENT_NODE_NOMINATED
D104_CBL_LEV_STATE_OBSERVATION_NODE_NOMINATED
D104_QE_CAPITAL_ROOT_COMPANION_NODE_NOMINATED
D104_LONGER_SORTED_ROOT_RUNTIME_NOMINATED_WITH_LIMITS
D104_RESIDUAL_LOCALIZATION_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
