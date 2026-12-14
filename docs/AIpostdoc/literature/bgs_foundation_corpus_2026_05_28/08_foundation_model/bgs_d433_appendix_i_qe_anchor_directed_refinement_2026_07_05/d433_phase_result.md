# D433 Phase Result: Appendix I QE-Anchor Directed Refinement

Date: 2026-07-05 HKT

Verdict: `appendix_i_qe_anchor_improved_but_posterior_output_blocked`

D433 starts from the D353 Appendix I source-root candidate with official
Appendix I shock-scale means for `sig_cbl`, `sig_qe_b`, and `sig_qe_k`, then
runs bounded deterministic coordinate refinement only on the D432-nominated QE
and shock-scale/root directions. It does not run covariance construction,
posterior sampling, MCMC, counterfactuals, or Appendix I table/figure output.

## Result

D433 finite candidate gained 24.917 log units, but final cloud best gain is 0.823; top remaining directions are sig_qe_k:plus:0.82331143;sig_w:plus:0.30969672;rootk1:plus:0.28916242;rho_u:plus:0.28676173;rootk2:plus:0.26056476;theta:minus:0.24801685;trend:minus:0.18134534;rho_z:plus:0.16805978;sig_p:minus:0.16467034;alpha:minus:0.1433796;rho_cbl:minus:0.14272154;rho_i:plus:0.14031841.

Committee effect: Appendix I remains constructible but posterior/output blocked; the remaining named directions must be resolved or certified.

Start lprob: `-659.6221660475567`. Final lprob: `-634.7046758707371`. Final cloud finite
rate: `1.0`. Final best remaining gain:
`0.8233114269074804`.

Top remaining directions:

```text
sig_qe_k:plus:0.82331143;sig_w:plus:0.30969672;rootk1:plus:0.28916242;rho_u:plus:0.28676173;rootk2:plus:0.26056476;theta:minus:0.24801685;trend:minus:0.18134534;rho_z:plus:0.16805978;sig_p:minus:0.16467034;alpha:minus:0.1433796;rho_cbl:minus:0.14272154;rho_i:plus:0.14031841
```

## Candidate

- JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.json`
- NPZ: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05/local_outputs/appendix_i_qe_anchor_d433_candidate.npz`

## Nonclaims

No Appendix I posterior mode, covariance matrix, MCMC convergence, Tables
I.2--I.3 replication, Figures I.9--I.10 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
