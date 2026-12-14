# Senior PI Readout: D22

Date: 2026-06-18

D22 turns the D17-D21 diagnostics into a next-run decision.

The selected D23 ladder set is:

```text
cand_l64a_l68a_eq8a
cand_l64b_l68a_eq8a
cand_l64a_l68b_eq8a
cand_l64a_l68a_eq8b
```

That is the planning-leading candidate plus one isolated comparator for each
live branch dimension. The combined corners stay in reserve; they are not
pruned.

Why this is useful:

- L64-B is too dynamically important to omit from policy-binding tests.
- L68-B matters under QE-bond/QE-capital mechanism shocks.
- EQ8-B is silent under D21 but visible under D20 investment shocks, so it
  remains an investment-channel comparator.
- The source-favored branch vector still controls the planning-leading
  candidate.

The next large useful step is D23: a bounded policy-binding/OBC ladder using
the selected four candidates and monetary shocks from nonbinding through
multi-period binding.
