# Senior-PI Readout: D59

Date: 2026-06-21

## Bottom Line

D59 did not finish the BGS model. It did make real progress.

We now have a better finite/PD diagnostic base than D58: source `mean_spread`
and source `rho_gz` can be fixed together, as long as `mean_term_spread` remains
estimated. From that base, active `rho_g` can be restored and still passes.

Five dimensions remain blocked: `LEV`, `phi_y`, `theta`, `lamb_cbl`, and `pac`.

## What We Learned

1. `rho_gz=0.01` is not the problem.
2. Source `mean_spread=0.5739` is not fundamentally blocked; it needed better
   starts for the companion `mean_term_spread` row.
3. Source `mean_term_spread=0.1975` is a real current-bridge problem. Fixing it
   repeatedly gives finite modes but nonfinite Hessians.
4. The improved base repairs `rho_g`: active `rho_g` passes finite/PD from the
   D59F base.
5. `LEV`, `phi_y`, `theta`, `lamb_cbl`, and `pac` still fail finite/PD from the
   improved base.

## Current Best Code

Best finite base:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d59_source_code_alignment_repair_2026_06_21/local_inputs/d59f_spreadgz_termsrc46_m4cov.mod
```

Best repaired candidate:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d59_source_code_alignment_repair_2026_06_21/local_inputs/d59g_rhog_from_f46_m4cov.mod
```

## Decision For Next Phase

Do not keep broad-searching from old D58 bridges. Start D60 from D59F/D59G and
work on the remaining five blockers, with the term-spread interaction treated
as the main suspect.

Recommended next node:

```text
D60 term-spread/leverage/policy/banking interaction repair
```

First target should be `LEV` plus `mean_term_spread`, because D59 shows that
`LEV` still fails with nonfinite Hessian entries involving both `LEV` and
`mean_term_spread`.

## Nonclaims

This is not final code. This is not the final BGS report/doc. It is a useful
phase close with one repaired dimension and a cleaner next debugging frontier.
