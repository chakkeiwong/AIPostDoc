# Senior PI Readout: D54-A 100-Step Benchmark Posterior Ladder

Date: 2026-06-19

## Bottom Line

D54-A passed with limits. The two benchmark lanes, L68-A planning lead and
L68-B official YAML comparator, both ran 100-step stored pydsge backends on
common finite starts.

This is a successful posterior-ladder mechanics rung. It is not convergence and
not posterior validity.

| lane | backend | finite log-probs | accepted moves | acceptance |
| --- | --- | ---: | ---: | ---: |
| `l68b_benchmark` | `100 x 108 x 54` | 10800 / 10800 | 1520 | 0.14074074 |
| `l68a_benchmark` | `100 x 108 x 54` | 10800 / 10800 | 2001 | 0.18527778 |

Source YAML/data hashes remained unchanged. Activated QE diagnostic lanes were
not included in the benchmark posterior-ladder rung.

## What This Adds

Before D54-A, D52 showed that the two benchmark lanes could carry a 50-step
posterior-entry preflight. D54-A doubles that rung and shows both benchmark
lanes can carry 100 stored pydsge steps with readable backends, finite stored
log probabilities, and nonzero movement.

The run took about 2.78 hours. That is a real long-run block, but it finished
inside the four-hour D54-A envelope and produced the required final-report gap
matrix.

## Still Not Claimed

```text
posterior validity
convergence
parameter estimates
shock extraction
counterfactual replication
benchmark endogenous-QE validation
QE/CBL headline validity
pydsge-Dynare equivalence
branch truth
final BGS model
```

## Next

The next move is D55: a pydsge-Dynare alignment certificate or non-certificate.
D54-A makes that worth doing because the pydsge evidence is now stronger, but
the final report still needs to know whether pydsge posterior-ladder evidence
and Dynare candidate evidence can be placed on the same footing.
