# D66 Gap Ledger

Date: 2026-06-22

## Final-Code Gate Status

| gate | status | evidence |
| --- | --- | --- |
| runnable package-local Dynare code | PASS_WITH_LIMITS | D63 and D64 candidate families run |
| finite/PD mode/covariance | PASS_WITH_LIMITS | D63 and D64 mode/covariance gates pass |
| bounded mechanics diagnostic | PASS_WITH_LIMITS | both families have finite 40-draw mechanics artifacts |
| parameter/observable/data mapping documented | PARTIAL | candidate active/fixed dimensions and data copies are documented; pydsge-Dynare mapping not certified |
| final unique BGS code | FAIL | no single fully active model passes |
| posterior validity/convergence | FAIL_EXPECTED | no posterior protocol run |
| pydsge-Dynare equivalence | FAIL_EXPECTED | no matching harness certificate |
| shock/counterfactual readiness | FAIL_EXPECTED | not authorized and not supported |

## Scientific Blockers

| blocker | current status | requires senior-PI direction? |
| --- | --- | --- |
| accept finite-family report vs continue active-surface rescue | open decision | yes, if project wants one final model rather than honest family report |
| active `lamb_cbl` | source-backed boundary/identification blocker | yes, if changing measurement/model/parameterization policy |
| `pac`/`LEV` joint active estimation | unresolved joint identification conflict | not necessarily; can be a future technical node |
| `theta`/`phi_y` joint active estimation | unresolved joint identification conflict | not necessarily; can be a future technical node |
| pydsge-Dynare equivalence | non-certified | no, can be a bounded matching-harness task |
| posterior/convergence | non-certified | yes before unbounded posterior/MCMC or publication-level empirical claims |

## Exact Next Possible Nodes

| node | objective | precondition |
| --- | --- | --- |
| `D67-FINITE-FAMILY-DOCUMENT` | turn D66 into a polished senior-PI/pdf-style replication-status document | accept restricted-family framing |
| `D67-LCBL-MEASUREMENT-BOUNDARY` | source/data/code audit for CBL measurement and boundary-aware `lamb_cbl` parameterization | choose to continue CBL rescue |
| `D67-PYDSGE-DYNARE-MATCHING` | build a matching harness for D63 or D64 | choose one candidate family as comparator |

## Nonclaims

```text
D66 does not produce final BGS truth.
D66 does not certify posterior validity.
D66 does not certify pydsge-Dynare equivalence.
D66 does not authorize shocks or counterfactuals.
```

