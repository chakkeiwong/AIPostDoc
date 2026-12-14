# D318 Same-Surface Official-Mask OccBin Preflight Certificate

Date: 2026-07-02

Verdict:

```text
D318_SAME_SURFACE_OFFICIAL_MASK_OCCBIN_PREFLIGHT_PASS_NEEDS_EXACTNESS_BOUND
```

D318 generates a package-local same-surface Dynare/OccBin preflight from the
D285 active-lambda runtime and the D286 active-lambda residual path. This is a
constructibility probe, not a final OBC validation. The key scientific guard is
that the high-level Dynare OccBin route still uses its own zero/steady initial
state convention, while the D286 pydsge extraction has a nonzero initial state.
The pydsge residual units are also not yet proven identical to Dynare surprise
shock units.

## Route Matrix

| route | status | gate effect | next action |
| --- | --- | --- | --- |
| R1 generated 185-period shock-path syntax | pass | required_precondition_only | if blocked, use direct MATLAB options_.occbin.simul.SHOCKS injection route |
| R2 baseline and official-mask Dynare/OccBin runtime | pass | constructibility_preflight | if pass, compare headline paths and classify initial-state/shock-unit blockers |
| R3 lower-bound binding/clamp sanity | pass | sanity_only | binding/clamp sanity is not exact OBC equivalence |
| R4 headline extraction | pass | nominates_exactness_bound_frontier | requires same-object pydsge comparator path and quantitative error bound |
| R5 same-object initial-state and shock-unit contract | blocked | prevents_structural_promotion | derive direct OccBin solver call with D286 initial state and audited shock-unit mapping, or compute accepted approximation error bound |
| R6 D293 exact-OBC/accepted-approximation gate | opened_next_frontier_not_passed | not_final_gate_pass | do not claim structural QE/CBL effect sizes until R5 and exactness/error-bound checks pass |

## Runtime Summary

| mask | Dynare/extract exits | finite piecewise | binding count | clamp ok |
| --- | --- | --- | --- | --- |
| baseline | 0/0 | 1 | 7 | 1 |
| official_no_e_r_from_2007q4 | 0/0 | 1 | 7 | 1 |
| official_no_cbl | 0/0 | 1 | 7 | 1 |
| official_no_cbl_no_qe_b | 0/0 | 1 | 7 | 1 |
| official_no_cbl_no_qe_b_no_qe_k | 0/0 | 1 | 7 | 1 |

## Nonclaims

- no final BGS truth;
- no paper-error claim;
- no publication-grade posterior or MCMC claim;
- no exact pydsge-vs-Dynare OBC equivalence;
- no accepted approximation-error bound;
- no independently validated structural QE/CBL effect sizes.
