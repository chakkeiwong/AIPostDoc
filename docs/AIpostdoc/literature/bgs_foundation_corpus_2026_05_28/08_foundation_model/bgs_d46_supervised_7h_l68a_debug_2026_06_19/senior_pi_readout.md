# D46 Senior-PI Readout

D46 made real progress toward a final BGS model, but it did not prove the final
model.

We created a package-local pydsge L68-A variant, changing only the new-bankers
net worth row from the official YAML total-asset branch:

```text
k(-1), b(-1)
```

to the source-favored/planning-leading bank-held branch:

```text
kb(-1), bb(-1)
```

The source YAML and data hashes are unchanged. The official L68-B YAML copy is
retained as comparator.

The main result:

```text
D46_L68A_EXECUTABLE_MECHANICS_PASS_WITH_LIMITS
```

L68-A loads in pydsge with the same 54-dimensional prior/start contract and the
same 11 observables as L68-B. A same-start likelihood comparison showed a real
difference: L68-A had 87/108 finite likelihoods, while L68-B had 107/108. That
is a warning, not a blocker. After a supervised node-card repair, L68-A
finite-start filtering collected 108 finite starts after 108 attempts and ran a
bounded 5-step sampler:

```text
chain shape:      5 x 108 x 54
log-prob shape:   5 x 108
finite log-probs: 540 / 540
accepted moves:   98
```

So we now have executable pydsge evidence for the planning-leading
`L64-A/L68-A/EQ8-A` lane, not only for the official YAML
`L64-A/L68-B/EQ8-A` lane.

The next decision is not "run a long posterior." The next decision is to compare
the two executable L68 lanes against source authority and Dynare branch evidence
and decide whether we can promote one final candidate with limits, or must write
an honest finite-family/non-identifiability report.
