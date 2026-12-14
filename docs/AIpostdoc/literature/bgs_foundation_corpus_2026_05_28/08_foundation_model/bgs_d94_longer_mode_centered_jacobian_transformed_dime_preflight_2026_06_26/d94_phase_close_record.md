# D94 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D94_LONGER_TRANSFORMED_DIME_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE
```

D94 is the longer bounded continuation after D93. It tests the best D93 branch:
medium-radius, Jacobian-adjusted, mode-centered reconstructed transformed-DIME
with 128 walkers and 256 steps.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| native `bptrans` | absent |
| reconstructed transform round trip | max abs error about `1.1e-16` |
| walkers / steps | `128 / 256` |
| finite starts | `128/128` |
| backend shape | `[256, 128, 45]` |
| log probabilities finite | `32768/32768` |
| accepted moves | `8974` |
| best smoke max R-hat | `1.5491` |
| smoke R-hat above 1.1 | `45/45` |
| covariance condition | about `1323.2` |

## Interpretation

D94 improves again relative to D93:

- D93 best smoke max R-hat: about `1.6377`
- D94 smoke max R-hat: about `1.5491`

So the longer mode-centered Jacobian run did help. But it still does not pass
the local posterior gate:

- every active parameter remains above `1.1`
- the worst offenders are still rooted in the financial/root block
- the chain ends farther from the mode than it starts on average, so this is
  not a clean local convergence story yet

That means the earlier stop was not due to a real blocker requiring the user's
immediate help. It was a controller mistake: a phase-close artifact was treated
like a project stop signal. The correct behavior is what D93 and D94 now do:
continue to the next bounded source-backed node until the evidence says to stop.

## Required Next Frontier

```text
NEXT: source/model geometry repair or exact author-transform parity search
```

The best current evidence says longer local transformed DIME helps but does not
solve the geometry. The next move should be one of:

1. source/model identification repair on the stuck financial/root block,
2. a sharper transformed-coordinate parity search against author-code evidence,
3. or a bounded protocol redesign that targets the remaining offenders directly.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No exact native author bptrans replication.
No pydsge-Dynare equivalence.
No full active 54-row BGS model.
No active lamb_cbl posterior.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final BGS truth.
No overall project completion.
```
