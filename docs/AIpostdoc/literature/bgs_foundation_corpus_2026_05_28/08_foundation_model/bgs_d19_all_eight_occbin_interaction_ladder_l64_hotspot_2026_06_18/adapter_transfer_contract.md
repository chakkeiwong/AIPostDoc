# D19 Adapter Transfer Contract

Date: 2026-06-18

D19 reuses the D17 transfer pattern in isolated all-eight candidate copies.

Allowed:

```text
copy D6 candidate files into D19 package
replace the isolated placeholder `r = rn` with same-name D19 bind/relax alternatives
add `occbin_constraints` with `rn < x_bar` and `rn >= x_bar`
replace residual/check tail with `steady`, two-period `e_r` shock block, `occbin_setup`, and `occbin_solver`
```

Forbidden:

```text
edit source `.mod` files
edit D6 candidate files
edit YAML
change candidate equations other than the isolated OBC/ZLB adapter transfer
prune candidates
claim branch truth, policy IRF validation, QE validation, or BGS correctness
```

Stop if parser preflight fails for an isolated file or if adapter transfer
requires any source/YAML edit.
