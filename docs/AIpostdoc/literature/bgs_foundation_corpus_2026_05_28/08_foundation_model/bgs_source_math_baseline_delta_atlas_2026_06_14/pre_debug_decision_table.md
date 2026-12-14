# Pre-Debug Decision Table

Date: 2026-06-14

## Current Decision

Debugging `cand_l64a_l68a_eq8a` remains a separate authorization boundary.

Before debugging, the atlas should answer whether the mathematical source stack is sufficiently
clear to choose a debug target and diagnostic ladder.

## Decision Rows

| decision_id | decision | current status | evidence needed before debug |
| --- | --- | --- | --- |
| `PDD-001` | Use GK2013 as primary bank/QE baseline | `READY` | cite accepted GK2013 study-copy and reconstruction |
| `PDD-002` | Use SW/Pfeifer as macro backbone baseline | `READY_WITH_EQ8_WARNING` | consolidate SW/Pfeifer equation layer and preserve EQ8 branch |
| `PDD-003` | Treat ZLB/OBC as method layer | `READY_STATIC_NO_RUN` | summarize GI/Boehl method rows and BGS constrained-rate witness |
| `PDD-004` | Treat BGS as delta over baseline stack | `READY_TO_AUTHOR_ATLAS` | map BGS Appendix C/YAML rows to baseline layers |
| `PDD-005` | Select `cand_l64a_l68a_eq8a` for debug | `NOT_AUTHORIZED_YET_BUT_ATLAS_CAN_EXPLAIN_WHY_IT_LEADS` | future separate debug contract must state line 64, CBL, OBC/ZLB, QE/YAML success/veto criteria |
| `PDD-006` | Claim final BGS model | `BLOCKED` | source ambiguity and runtime/empirical gates unresolved |
| `PDD-007` | Produce reader-facing PDF atlas | `READY_WITH_LIMITS` | Phase 1 and Phase 2 artifacts exist; PDF must keep candidate IDs secondary and non-claims explicit |

## Current Verdict

```text
PRE_DEBUG_MATH_ATLAS_READY_FOR_READER_FACING_PDF_NO_RUNTIME
```
