# BGS D272 Appendix Historical Decomposition Reconstruction Plan

Date: 2026-07-01

## Objective

Continue the final scientific BGS replication goal by attacking the next
published-object blocker after D271: Appendix Figures F.4--F.5, the
historical shock decompositions. The phase objective is to determine whether
the missing saved decomposition object can be reconstructed from the captured
author sampler and author extraction route, and if feasible to generate
bounded sampler-backed candidate F.4--F.5 diagnostics.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | The baseline is the author witness `shock_decomposition.py`, not a generic historical decomposition. It requires `mod.load_rdict()`, `mod.nhd(epsd0)`, and `sort_nhd`. |
| proxy metric | A plotted decomposition is not enough. A valid D272 artifact must record whether the `rdict` object was recreated through `mod.extract(...)` and whether `mod.nhd(...)` ran. |
| hidden assumption | The original `rdict` was created from 2,000 posterior draws. A bounded reconstruction with fewer draws is a diagnostic, not exact Appendix F identity. |
| stale context | D271 already generated E/H mechanism diagnostics. D272 must not redo IRFs. |
| environment mismatch | The route must use the historical Python 3.8 pydsge environment and D270 captured sampler/meta files. |
| meaningless artifact risk | If extraction fails, D272 should produce a blocker with the traceback and source implication, not a fake decomposition plot. |
| OBC overclaim | Historical decompositions may invoke OBC-aware extraction. A bounded pass does not close the official-mask OBC structural counterfactual boundary. |

Audit verdict: proceed with a bounded smoke-first reconstruction. If the
one-draw extraction fails, stop this phase with a concrete blocker. If it
passes, attempt a bounded multi-draw reconstruction and generate candidate
F.4--F.5 figures.

## Evidence Contract

Scientific question:

Can Appendix Figures F.4--F.5 be regenerated, or at least meaningfully bounded,
from the captured author sampler and the author extraction/decomposition code
path?

Baseline/comparator:

- official RES appendix item Figures F.4--F.5;
- author code witnesses `estimation.py` and `shock_decomposition.py`;
- D270 captured `bgs_final0_meta.npz`, `bgs_final0_res.npz`, and
  `bgs_final0_sampler.h5`;
- pydsge methods `extract`, `save_rdict`, `load_rdict`, `nhd`, and `sort_nhd`.

Primary criterion:

Produce either:

1. a bounded reconstructed `rdict` object plus generated F.4/F.5 candidate
   figures, with draw counts, flags, variable mapping, and nonclaims; or
2. a source-backed blocker explaining why the missing `rdict` cannot be
   reconstructed under bounded conditions.

Veto diagnostics:

- `mod.extract(...)` fails on the one-draw smoke test;
- `mod.nhd(...)` fails on the reconstructed `rdict`;
- generated figures use a decomposition method other than the author
  `nhd/sort_nhd` route without explicit demotion to non-replication;
- bounded output is described as exact published Appendix F identity.

Explanatory diagnostics:

- draw count and sampler window;
- extraction flags and flag summary;
- residual/init/parameter array shapes;
- generated figure paths and rendered PNG dimensions;
- runtime and environment manifest.

Nonclaims:

- D272 does not close OBC exactness;
- D272 does not select final full-BGS;
- D272 does not validate official QE/CBL effect sizes;
- a bounded F.4/F.5 diagnostic is not exact Appendix F identity.

## Execution

1. Create the D272 package-local directory.
2. Write a package-local script that:
   - loads the D270 author sampler/model;
   - draws a bounded posterior subset from the last-tune window;
   - runs a one-draw `mod.extract(..., nsamples=1, bound_sigma=6)` smoke test;
   - if the smoke passes, runs a bounded multi-draw extraction;
   - saves the reconstructed `rdict`;
   - runs `mod.nhd(...)` and `sort_nhd`;
   - generates two candidate historical-decomposition figures corresponding
     to the author script's two 4-panel figures.
3. Inspect figure files and status tables.
4. Update the D272 phase result and, if the scientific evidence is real, patch
   the monograph.

