# D363 Phase Result: Appendix K Regularized Sampler Smoke

Date: 2026-07-03 HKT

Verdict: `D363_APPENDIX_K_REGULARIZED_SAMPLER_SMOKE_PASS_WITH_BOUNDARY_CAVEAT`

D363 ran a bounded random-walk sampler smoke test around the D361 Appendix K candidate using the D362 regularized SVD proposal. It did not edit source YAML/data/model files and did not run production MCMC, counterfactuals, Appendix table/figure replication, or final BGS truth claims.

## Baseline

- lprior: `-37.526533117462385`
- llike: `-561.245973868516`
- lprob: `-598.7725069859783`
- source guard: `True:ok`
- pac: `0.06242599999999979`
- lamb_cbl: `0.057623999999999787`

## Chain Summary

- seed `36301`: acceptance `0.30416666666666664`, finite proposal rate `0.8458333333333333`, best gain `0.0`
- seed `36302`: acceptance `0.38333333333333336`, finite proposal rate `0.8333333333333334`, best gain `0.0`
- seed `36303`: acceptance `0.37083333333333335`, finite proposal rate `0.8666666666666667`, best gain `0.0`

## Route Decision

- Route: `appendix_k_regularized_sampler_smoke_pass_with_boundary_caveat`
- Status: `weak_pass`
- Evidence: chains=3 all_finite=True moving=True acceptance=[0.3042, 0.3833, 0.3708] finite=[0.8458, 0.8333, 0.8667] guard_reject=[0.0, 0.0, 0.0] best_gain=0.0 base_lprob=-598.7725069859783 boundary=pac_lamb_cbl_remain_near_zero_source_sensitive
- Next action: plan bounded Appendix K posterior/convergence dossier; keep pac/lamb_cbl caveat live

## Artifacts

- Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d363_appendix_k_regularized_sampler_smoke_2026_07_03/run/d363_appendix_k_regularized_sampler_smoke_result.json`
- Chain summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d363_appendix_k_regularized_sampler_smoke_2026_07_03/run/d363_chain_summary.tsv`
- Trace: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d363_appendix_k_regularized_sampler_smoke_2026_07_03/run/d363_sampler_trace.tsv`
- Watched ranges: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d363_appendix_k_regularized_sampler_smoke_2026_07_03/run/d363_watched_parameter_ranges.tsv`

## Nonclaims

D363 is not posterior convergence, posterior validity, production MCMC, Appendix K replication, Dynare agreement, final BGS truth, paper-error proof, or committee submission readiness.
