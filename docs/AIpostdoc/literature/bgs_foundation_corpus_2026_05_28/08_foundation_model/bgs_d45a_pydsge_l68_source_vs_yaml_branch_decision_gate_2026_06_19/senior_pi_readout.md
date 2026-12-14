# D45A Senior-PI Readout

Date: 2026-06-19

D45A made the next debugging decision.

We should not blindly extend the pydsge MCMC run yet. D43 sampled the official
YAML branch world:

```text
L64-A / L68-B / EQ8-A
```

But our planning-leading Dynare candidate is:

```text
L64-A / L68-A / EQ8-A
```

So the next main final-model lane should be a package-local, branch-preserving
pydsge L68-A variant/alignment preflight. The official YAML L68-B lane remains
valuable as the author-code comparator, but it cannot be allowed to masquerade
as validation of `cand_l64a_l68a_eq8a`.

Next block: D46 should create the L68-A pydsge variant/alignment package and
preflight contract. No MCMC should run until that package passes parser/data/setup
checks under its own evidence contract.
