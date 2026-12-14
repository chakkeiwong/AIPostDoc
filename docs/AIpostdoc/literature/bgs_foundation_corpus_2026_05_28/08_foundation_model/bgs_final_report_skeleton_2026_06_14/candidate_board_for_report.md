# Candidate Board For Report

Date: 2026-06-14

## Planning-Leading Candidate

```text
cand_l64a_l68a_eq8a
```

Branch vector:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L68-A_BANK_HELD_KB_BB
EQ8-A_BGS_SOURCE_YAML_FACTOR
```

Status:

```text
PLANNING_LEADING_SURVIVOR_WITH_LIMITS
```

## Full Finite Candidate Family

| report class | candidate | branch vector | why it remains |
| --- | --- | --- | --- |
| planning-leading | `cand_l64a_l68a_eq8a` | L64-A / L68-A / EQ8-A | all three branches carry strongest current planning evidence |
| high-rank retained | `cand_l64a_l68a_eq8b` | L64-A / L68-A / EQ8-B | EQ8-B remains SW/Pfeifer executable comparator |
| high-rank retained | `cand_l64a_l68b_eq8a` | L64-A / L68-B / EQ8-A | L68-B remains YAML comparator |
| high-rank retained | `cand_l64b_l68a_eq8a` | L64-B / L68-A / EQ8-A | L64-B remains printed-source stress branch |
| retained comparator | `cand_l64a_l68b_eq8b` | L64-A / L68-B / EQ8-B | combines retained L68/EQ8 comparators |
| retained comparator | `cand_l64b_l68a_eq8b` | L64-B / L68-A / EQ8-B | combines printed L64 stress with EQ8 comparator |
| retained comparator | `cand_l64b_l68b_eq8a` | L64-B / L68-B / EQ8-A | combines printed L64 stress with L68 comparator |
| retained comparator | `cand_l64b_l68b_eq8b` | L64-B / L68-B / EQ8-B | low-rank but still live finite comparator |

## Non-Executable Boundary

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
```

`L64-C` is still a source-boundary item, not a ninth executable candidate.

