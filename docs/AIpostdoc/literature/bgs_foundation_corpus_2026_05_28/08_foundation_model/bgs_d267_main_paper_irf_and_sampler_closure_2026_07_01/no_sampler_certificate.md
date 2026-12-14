# D267 No-Sampler Certificate For Exact Tables 1--2

Date: 2026-07-01

## Question

Can the official author `mcmc_summary()` path be used to regenerate the
published RES Tables 1--2 exactly from the captured public BGS package?

## Finding

The required sampler file is `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output/bgs_final0_sampler.h5`.

Status: `absent`.

The captured D140 output directory contains:

```text
bgs_final0_meta.npz
bgs_final0_res.npz
```

Exact-name scan under the active BGS foundation corpus found:

```text
NO_EXACT_NAME_HITS
```

## Consequence

Exact author `mcmc_summary()` regeneration of Tables 1--2 is blocked unless
`bgs_final0_sampler.h5` is supplied or retrieved. The existing D266 table is a
stored-draw comparison against the 2,000 parameter draws in
`bgs_final0_res.npz`; it is useful evidence, but it is not exact sampler-backed
table regeneration and does not reproduce Appendix N traceplots.

## Nonclaims

This certificate does not claim that the official posterior is invalid. It
only records that the captured public package does not contain the exact
sampler artifact needed for the original table-summary route.
