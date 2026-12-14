# Senior PI Readout: D48-A / D48-B / D49 / D50 Continuation

Date: 2026-06-19

## Bottom Line

You were right that stopping after D47 was premature. I patched the supervised
worker protocol to say that an early subgate close is not a valid stop while a
safe named frontier remains inside the authorized timebox.

Then I continued into D48-A, D48-B, D49, and D50.

D48-A passed setup/loglike preflight. D48-B then passed bounded stored-runtime
mechanics for all four benchmark/activated L68-A/L68-B pydsge lanes. D49
extended the same four-lane family to a 10-step mechanics pilot. D50 extended
it to a 20-step mechanics pilot and closes the current short-runtime mechanics
ladder.

## Concrete Result

All four lanes loaded in pydsge and ran 20-step stored backends:

```text
l68b_benchmark
l68a_benchmark
l68b_activated
l68a_activated
```

All have 54 dimensions and 11 common observables. D50 collected 108 common
finite starts after 133 attempts.

| lane | backend shape | finite log-probs | accepted moves |
| --- | --- | ---: | ---: |
| `l68b_benchmark` | `20 x 108 x 54` | 2160 / 2160 | 356 |
| `l68a_benchmark` | `20 x 108 x 54` | 2160 / 2160 | 352 |
| `l68b_activated` | `20 x 108 x 54` | 2160 / 2160 | 323 |
| `l68a_activated` | `20 x 108 x 54` | 2160 / 2160 | 332 |

Source YAML/data hashes stayed unchanged.

## What This Adds

D47 gave us matched L68 pydsge mechanics. D48-A added that activated-QE feedback
variants are pydsge setup/loglike feasible. D48-B adds that the activated
variants also survive bounded stored sampler mechanics through the 20-step
short-runtime rung.

That connects the D35 local Dynare activated-feedback diagnostic to the pydsge
executable lane more strongly than setup smoke alone.

Still not claimed:

```text
benchmark endogenous QE validation
QE transmission validation
posterior or convergence validity
counterfactual replication
pydsge-Dynare equivalence
headline QE claim
final BGS model
```

## Next

The next move should not be another automatic longer mechanics run. The current
mechanics ladder has done its job. The next useful artifact is a D51 synthesis
and authorization packet: what D46-D50 have established, what they have not,
and what exact posterior/convergence/counterfactual protocol would be needed
before the work can claim more.
