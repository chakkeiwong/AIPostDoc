# Overturn Evidence Register

Date: 2026-06-11

## Purpose

Record exactly what would change the first-expansion decision. This prevents `L64-A` from quietly
becoming a truth claim.

## Overturn Rows

| overturn_id | evidence that would change the decision | likely action |
| --- | --- | --- |
| `OV-L64-001` | author TeX/source-generation file shows C.75 positive sign was intentional and line 64 YAML was generated from a later manual edit or distinct convention | promote `L64-B` to first-expansion candidate and demote `L64-A` |
| `OV-L64-002` | public erratum or author note states the printed C.75 sign is a typo and YAML line 64 is the intended equation | promote `L64-A` from planning-leading to source-certified, still before runtime |
| `OV-L64-003` | derivation of C.35/C.36/C.37 reveals a timing convention that makes current/lagged deposit-rate interpretation incompatible with `L64-A` | reopen `L64-C`; suspend `L64-A` expansion |
| `OV-L64-004` | runtime/parser semantics later show line-64 normalization differs from the source equation direction | reopen all line-64 branches under a runtime-entry plan |
| `OV-L64-005` | new source inspection shows C.75 positive term is on the opposite side of the equality, making it algebraically equivalent to negative RHS | demote `L64-B` as apparent layout artifact; strengthen `L64-A` |

## Non-Overturning Evidence

| evidence | reason it is not enough |
| --- | --- |
| YAML line 64 alone | official code witness, not mathematical proof |
| visible C.75 alone | source witness, but conflicts with Euler/YAML and layout hazard |
| diagnostic `.mod` portfolio alone | local downstream witness, not source-generation evidence |
| Claude acceptance alone | review witness, not branch truth |

## Register Verdict

```text
OVERTURN_REGISTER_CREATED
L64A_REMAINS_PLANNING_LEADING_ONLY
```
