# D20 Adapter Transfer Contract

Date: 2026-06-18

D20 reuses the D17/D19 same-name OccBin adapter in isolated package copies.

Allowed:

```text
copy D19 isolated base candidate files into the D20 package
replace the isolated placeholder `r = rn` with same-name D20 bind/relax alternatives
add `occbin_constraints` with `rn < x_bar` and `rn >= x_bar`
replace the residual/check tail with `steady`, two-period `e_i` shock block,
`occbin_setup`, and `occbin_solver`
```

Forbidden:

```text
edit source `.mod` files
edit D6 or D19 candidate files outside the D20 package
edit YAML
change candidate equations other than the isolated OBC/ZLB adapter transfer
prune candidates
claim branch truth, policy IRF validation, QE validation, or BGS correctness
```

Stop if parser preflight fails for an isolated file or if adapter transfer
requires any source/YAML edit.
