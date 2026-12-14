# Canonical Notation Map

Date: 2026-07-13

Authoritative Phase 02 map:
`../../06_equation_inventory/hansen_1985_notation_map.md`

This study-copy view records only the transformations a learner must remember.

| Canonical object | Hansen notation | Code notation | Required interpretation |
| --- | --- | --- | --- |
| production capital at `t` | `k_t` | `k(-1)` | beginning-of-period state |
| capital chosen at `t` | `k_(t+1)` | `k` | end-of-period stock |
| technology | `lambda_t` | `lambda` | same level variable, different stochastic law |
| work probability | `alpha_t` | eliminated | recover as `h_t / h_0` |
| fixed work hours | `h_0` | `h_0` | printed 0.53 is rounded |
| individual leisure weight | `A` | `A` | divisible utility primitive |
| aggregate leisure coefficient | `B = -A log(1 - h_0) / h_0` | `B` | lottery-derived coefficient |
| capital rental | `r_t` | `r` | code equation correct; comment reversed |
| real wage | `w_t` | `w` | code equation correct; comment reversed |
| HP penalty | `Lambda = 1600` | literal 1600 | two-sided sample filter |

Forbidden learner shortcuts:

- reading current code `k` as Hansen's contemporaneous production state;
- treating equation (14) as an individual's utility function;
- treating the code's log shock law as the printed paper law;
- treating linear decision rules as proof that the two approximation
  algorithms are identical.
