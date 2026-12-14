# Candidate Rank Or Retain Decision

Date: 2026-06-14

## Decision

```text
PLANNING_LEADING_SURVIVOR_SELECTED_WITH_LIMITS
FINITE_CANDIDATE_FAMILY_RETAINED_FOR_FINAL_REPORT_HONESTY
```

## Planning-Leading Survivor

```text
cand_l64a_l68a_eq8a
```

Branch vector:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L68-A_BANK_HELD_KB_BB
EQ8-A_BGS_SOURCE_YAML_FACTOR
```

## Why It Leads

| branch | planning evidence | limit |
| --- | --- | --- |
| L64-A | official/public YAML line 64 uses negative `rd(-1)` and dependency/timing evidence supports the code/Euler branch | printed C.75 and `L64-C` prevent source certification |
| L68-A | source-static C.25/C.77 evidence favors bank-held `kb,bb` entrant asset base | YAML total `k,b` comparator remains live |
| EQ8-A | BGS source/YAML factor branch is favored for the BGS target | SW/Pfeifer no-factor executable comparator remains live |

## Ranking

| rank class | candidates |
| --- | --- |
| planning-leading | `cand_l64a_l68a_eq8a` |
| high-rank retained | `cand_l64a_l68a_eq8b`; `cand_l64a_l68b_eq8a`; `cand_l64b_l68a_eq8a` |
| retained comparator | `cand_l64a_l68b_eq8b`; `cand_l64b_l68a_eq8b`; `cand_l64b_l68b_eq8a`; `cand_l64b_l68b_eq8b` |

## What Was Not Done

No candidate was killed. No branch was certified true. No singleton/corrected BGS model was
claimed.

The ranking is a planning ranking for the next report/model-debug direction.

