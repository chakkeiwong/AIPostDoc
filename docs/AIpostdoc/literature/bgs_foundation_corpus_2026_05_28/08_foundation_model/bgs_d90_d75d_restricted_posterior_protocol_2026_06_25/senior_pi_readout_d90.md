# Senior PI Readout: D90

Date: 2026-06-25

## Bottom Line

D90 got us a real runnable package-local Dynare posterior code path for the
D75-D restricted candidate, but it did not get a posterior-valid final BGS
model.

The old Dynare runtime problem is fixed for this package: fresh `results.mat`,
mode, history, and chain files are now written cleanly under direct generated
driver execution with `lyapunov_db`.

The B2 posterior diagnostic is honest and useful: four chains, `28,572` draws
per chain, target acceptance around `36-37%`, all finite. But it fails the
posterior diagnostic gate: max split R-hat is `1.736`, `11/45` parameters are
above `1.1`, and ESS minimum is about `216`.

## What Is Still Blocking Final Code And Doc

The main blockers are posterior geometry, not basic code execution:

```text
rootb1/rootb2
rho_lk/e_lk
phi_y
LEV
pac
rho_p
```

For `rootb1/rootb2`, the source model only uses `rootb1+rootb2` and
`-rootb1*rootb2`. Those source-transform coordinates improve R-hat materially,
but still do not pass. The financial/CBL block also worsens in later-window
diagnostics, so this is not just a burn-in accounting mistake.

The closest source-code delta is also important: the official replication script
does not use plain Dynare RWMH. It uses pydsge plus `emcwrap.DIMEMove`, 200
walkers, prior-transformed parameters, and DIME ensemble sampling. In this
environment, `pydsge` is not importable.

## Current Best Code Artifact

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/run/d90_d75d_restricted_posterior_protocol.py
```

Best B2 package-local `.mod`:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/local_inputs/d900335_b2_d75d_j0p2.mod
```

## Recommendation

Do not spend the next phase blindly lengthening Dynare RWMH chains.

The next meaningful goal is:

```text
D91_AUTHOR_SAMPLER_PYDSGE_DIME_OR_TRANSFORMED_PARAMETER_PROTOCOL_GATE
```

Either establish the author-style pydsge/DIME environment and run a bounded
source-consistent sampler diagnostic, or write a precise no-run certificate and
build a transformed-parameter Dynare protocol that handles the root symmetry and
financial/CBL ridge explicitly.

No final BGS truth, full 54-parameter posterior, shock extraction,
counterfactual, or QE/CBL headline claim is justified yet.
