# Senior PI Readout: D47

Date: 2026-06-19

## Bottom Line

D47 succeeded. We now have a fair matched pydsge mechanics comparison between
the source/Dynare planning-leading L68-A branch and the official YAML L68-B
branch.

Both branches pass:

```text
same data/setup
same 54-dimensional parameter/start contract
same 11 observables
same 108 common finite starts
same 5-step pydsge mechanics pilot
all stored log probabilities finite
nonzero accepted moves
```

The concrete runtime comparison is:

| branch | accepted moves | finite stored log-probs | backend shape |
| --- | ---: | ---: | --- |
| L68-A | 95 | 540/540 | `5 x 108 x 54` |
| L68-B | 93 | 540/540 | `5 x 108 x 54` |

This removes the earlier concern that we only had pydsge executable evidence
for the official L68-B YAML lane. L68-A is now executable in the pydsge lane
under a matched branch-comparison contract.

## What It Means

The planning-leading candidate remains:

```text
cand_l64a_l68a_eq8a
```

But it is still not a final BGS model. D29/D32 already showed that L68-B and
the other retained branches cannot be demoted by source authority. D47 does not
change that; it only strengthens the executable support for the L68-A planning
lead.

The honest state is:

```text
planning-leading candidate with matched executable support,
retained finite comparator family,
no singleton final model claim.
```

## Next

Stop the L68 mechanics loop. The next useful debugging block is a D48
policy/QE/CBL validation contract that defines expected variables, signs, shock
paths, and veto diagnostics before new policy-validation runtime.
