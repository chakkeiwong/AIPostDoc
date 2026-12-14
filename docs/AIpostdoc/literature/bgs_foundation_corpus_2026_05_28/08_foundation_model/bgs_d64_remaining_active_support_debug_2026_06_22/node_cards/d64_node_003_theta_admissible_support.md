# D64 Node 003: Active `theta` Admissible-Support Probe

Date: 2026-06-22

## Question

Can `theta` be estimated if the active support respects banker-admissibility
margins instead of allowing the optimizer to cross into negative banker net
worth or singular banker SDF regions?

## Source Basis

- BGS YAML calibration: `theta = 0.95`.
- BGS YAML prior: `theta: [beta,0.95,0.05]`.
- BGS paper Table 2 text extract reports posterior mean around `0.823` and
  upper tail below `0.9` for the baseline.
- D61 admissibility calculation found source `theta=0.95` admissible under the
  source-calibrated surface, while an earlier active-theta attempt crossed a
  local cap and produced negative `N_N` and negative `OM_den`.

## Authorized Local Move

Restore `theta` as an estimated parameter in a package-local D63-derived
variant, start near the paper posterior mean, and impose an upper support below
the banker-admissibility danger region. Keep `lamb_cbl` and `pac` fixed for
this one-front diagnostic.

## Pass/Block Criterion

Pass if parser and bounded mode/covariance run produce finite `xparam1`,
finite positive-definite `hh`, and the resulting `theta` remains below the
documented admissibility cap. Block if the optimizer pushes to the cap/boundary
or if banker margins become inadmissible.

## Nonclaims

No posterior validity, convergence, pydsge-Dynare equivalence, shock readiness,
or final BGS truth claim follows from this node.
