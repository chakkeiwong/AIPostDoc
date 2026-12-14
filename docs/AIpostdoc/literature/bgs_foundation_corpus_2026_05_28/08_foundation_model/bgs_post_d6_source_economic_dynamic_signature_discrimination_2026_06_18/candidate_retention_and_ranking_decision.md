# Candidate Retention And Ranking Decision

Date: 2026-06-18

## Decision

```text
PLANNING_LEADING_CANDIDATE_REAFFIRMED_WITH_LIMITS
FINITE_CANDIDATE_FAMILY_RETAINED_FOR_FINAL_REPORT_HONESTY
```

Planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

Human-readable branch vector:

```text
L64-A code/Euler negative lagged deposit-rate banker SDF
L68-A bank-held entrant banker asset base
EQ8-A BGS/YAML capital-law investment-shock factor
```

## Ranking After D6

| rank class | candidates | reason |
| --- | --- | --- |
| planning-leading | `cand_l64a_l68a_eq8a` | A branch on every finite dimension; best combined source/code/economic planning support |
| high-rank retained | `cand_l64a_l68a_eq8b`; `cand_l64a_l68b_eq8a`; `cand_l64b_l68a_eq8a` | one branch away from planning-leading; each isolates a major live ambiguity |
| retained comparator | `cand_l64a_l68b_eq8b`; `cand_l64b_l68a_eq8b`; `cand_l64b_l68b_eq8a`; `cand_l64b_l68b_eq8b` | multi-branch comparators retained because D6 did not eliminate interaction corners |

## Why No Candidate Is Killed

| proposed kill | why not allowed |
| --- | --- |
| kill L64-B candidates | printed C.75 positive-sign witness remains live; D6 gives no runtime veto |
| kill L68-B candidates | YAML total `k,b` line-68 witness remains live; D6 gives no runtime veto |
| kill EQ8-B candidates | SW/Pfeifer no-factor executable comparator remains live; D6 gives no runtime veto |
| author `L64-C` as a ninth candidate | no precise executable equation exists |
| select singleton BGS model | source-code ambiguities and guards remain unresolved |

## Endpoint Consequence

The next report/debug surface should say:

```text
We have one planning-leading candidate and seven retained executable comparators.
```

It should not say:

```text
A unique, published-paper-faithful BGS model has been established.
```

## Recommended Use

Use `cand_l64a_l68a_eq8a` for a bounded first debug/report update only if the action states:

```text
all eight candidates remain live,
failures route back to explicit branch alternatives,
L64-C remains a source boundary,
CBL/OBC/QE guards block final claims.
```
