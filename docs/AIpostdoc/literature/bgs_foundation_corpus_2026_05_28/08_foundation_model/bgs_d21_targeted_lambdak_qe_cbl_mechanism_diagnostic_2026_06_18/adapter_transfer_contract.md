# D21 Adapter Transfer Contract

Date: 2026-06-18

D21 reuses the D20 same-name OccBin adapter in isolated package copies.

Allowed:

```text
copy D20 isolated base candidate files into the D21 package
replace the isolated placeholder `r = rn` with same-name D21 bind/relax alternatives
add `occbin_constraints` with `rn < x_bar` and `rn >= x_bar`
replace the residual/check tail with `steady`, two-period mechanism shock block,
`occbin_setup`, and `occbin_solver`
```

Forbidden:

```text
edit source `.mod` files
edit D6/D19/D20 candidate files outside the D21 package
edit YAML
change candidate equations other than the isolated OBC/ZLB adapter transfer
prune candidates
claim branch truth, policy IRF validation, QE/CBL validation, or BGS correctness
```

Stop if parser preflight fails for an isolated file or if adapter transfer
requires any source/YAML edit.
