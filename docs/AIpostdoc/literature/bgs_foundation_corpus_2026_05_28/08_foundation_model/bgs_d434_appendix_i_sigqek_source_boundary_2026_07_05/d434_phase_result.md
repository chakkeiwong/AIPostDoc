# D434 Phase Result: Appendix I Sigma-QE-K Source Boundary

Date: 2026-07-05 HKT

Verdict: `appendix_i_sigqek_source_surface_tension`

D434 profiles the single dominant D433 residual direction, `sig_qe_k`, against
the official Appendix I Table I.3 interval. It does not run covariance
construction, posterior sampling, MCMC, counterfactuals, or Appendix I
table/figure output.

## Result

Profile keeps improving beyond official 95 percent endpoint: best inside value 0.162 has lprob -633.3647524939273, but best overall value 0.19 has lprob -623.4901384923756.

Committee effect: Preserve Appendix I posterior/output blocker as source-surface tension around sigma_qe_k.

## Profile

- `outside_0p190` `0.19` (outside_source_interval_probe): lprob `-623.4901384923756`, gain vs D433 `11.214537378361456`.
- `outside_0p175` `0.175` (outside_source_interval_probe): lprob `-627.9048452155677`, gain vs D433 `6.799830655169444`.
- `just_outside_0p166` `0.166` (outside_source_interval_probe): lprob `-631.4924590132472`, gain vs D433 `3.2122168574899206`.
- `official_95pct` `0.162` (inside_source_interval): lprob `-633.3647524939273`, gain vs D433 `1.339923376809793`.
- `d433_current` `0.15936270591999993` (inside_source_interval): lprob `-634.7046758707371`, gain vs D433 `0.0`.
- `official_mean` `0.128` (inside_source_interval): lprob `-659.6221660475567`, gain vs D433 `-24.91749017681957`.
- `official_mode` `0.125` (inside_source_interval): lprob `-663.208812878893`, gain vs D433 `-28.504137008155908`.
- `official_5pct` `0.089` (inside_source_interval): lprob `-739.9774620145215`, gain vs D433 `-105.2727861437844`.

## Final Cloud

Final cloud best gain: `0.7712867102288783`.

Top remaining directions:

```text
sig_qe_k:plus:0.77128671;sig_w:plus:0.30970743;rho_u:plus:0.28684546;rootk1:plus:0.27690901;theta:minus:0.25020263;rootk2:plus:0.24924737;trend:minus:0.18133878;rho_z:plus:0.16806459;sig_p:minus:0.1646801;alpha:minus:0.14298438;rho_cbl:minus:0.14263704;rho_i:plus:0.13998371
```

## Nonclaims

No Appendix I posterior mode, covariance matrix, MCMC convergence, Tables
I.2--I.3 replication, Figures I.9--I.10 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
