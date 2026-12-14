# WP4 Fixed-Baseline Smoke Result

Date: 2026-07-29

Status: `PASSED_ENGINEERING_SMOKE_TARGETS_SEPARATED`

## Pre-Run Contract

This was the smallest post-repair CPU run. It tested finite training behavior,
fixed-shape graph construction, target-label separation, and finite held-out
policy/finite-difference diagnostics. It did not test downstream likelihood,
posterior recovery, HMC, or method superiority.

The source was a commit-pinned archive of `dsge_hmc` commit
`66a2bdfa75e4ed563817d4fc9802cd9448b8788e` under `/tmp`; the dirty shared
checkout was not edited. Matching compiled artifacts were copied from the
shared build and hashed before execution.

## Results

| Target branch | Epochs | Batch | Seed | Initial loss | Final loss | Held-out finite | Concrete graphs | Status |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| `canonical_small_nk_target` | 200 | 64 | 20260729 | 7.733e-3 | 5.968e-4 | yes | 1 | passed engineering smoke |
| `neural_aio_target` | 200 | 64 | 20260729 | 2.877e-2 | 1.315e-3 | yes | 1 | passed engineering smoke |

Both runs used tanh `(32,32)`, Adam `1e-3`, fresh independent LHS shock
batches, CPU-only TensorFlow, and XLA. The smoke source hash was
`e1e4c2117c6de2c7193789c9a9e0cd2d8b2a05251b3f16e2251eff7db4447439`.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Continue the fixed-parameter calibration rung | Both declared branches are finite; graph count is one; held-out values/Jacobians are finite | No engineering veto in the repaired snapshot | One seed and 200 epochs are too small for a scientific ranking | Run the predeclared 1,000-epoch, three-seed calibration and fresh nested-MC evaluation | No solver accuracy or superiority |
| Keep canonical and neural-AiO results separate | Explicit branch selector and separate artifacts | Target-mixing veto clear | Full downstream relation remains unknown | Evaluate each branch against its own declared residual and independently against canonical residuals | No equivalence claim |

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard engineering veto screen | Clear for this isolated smoke |
| Statistically supported ranking | None; one seed, short run, no uncertainty analysis |
| Descriptive-only differences | Loss and runtime differ descriptively across branches |
| Default readiness | Not evaluated |
| Next evidence needed | Three-seed 1,000-epoch calibration, fresh nested-MC residuals, checkpoint/reload parity, and canonical residual evaluation |

## Non-Claims

- The lower smoke loss is not evidence that one target is economically better.
- The canonical branch has not been compared to an independent solution on a
  held-out residual surface.
- Neither branch has been connected to filtering or HMC.
- No improvement family has been selected and no default or publication claim
  is opened.
