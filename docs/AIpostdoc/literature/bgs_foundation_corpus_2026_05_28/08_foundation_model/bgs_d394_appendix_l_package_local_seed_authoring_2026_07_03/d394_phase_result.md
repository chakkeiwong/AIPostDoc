# D394 Appendix L Package-Local Seed Authoring Result

Date: 2026-07-03 HKT

Verdict:

```text
D394_APPENDIX_L_APPROXIMATION_SEED_STATIC_PREFLIGHT_READY
```

## Artifacts

- Baseline copy: `local_inputs/d394_baseline_bgs_rnk_exo.yaml`
- Appendix L approximation seed: `local_inputs/d394_appendix_l_node001_baa_replace_small_stock.yaml`
- Data copy: `local_inputs/BGS_est_data_d394.csv`

## Interpretation

D394 created a package-local approximation seed for D393 Node 001. It did not
edit source YAML or data. The seed uses `BAASpread` in place of the benchmark
`GZSpread`, adds borrower/private-loan variables, and encodes the D391
steady-state bridge for `RP`, `QP`, `NU_P`, `lambda_p`, and `BBP_Y`.

The static gate is sufficient to authorize only a D395 bounded parser/setup
diagnostic. It is not evidence of model correctness, likelihood validity,
posterior replication, or Appendix L author equivalence.

## Next Frontier

D395 should run bounded parse/setup/static/loglike diagnostics if the pydsge or
Dynare environment is available. If parsing fails, D395 should localize the
failure to equation closure, timing syntax, parafunc evaluation, or observable
wiring before expanding nodes.

## Nonclaims

No exact Appendix L, Table L, Figure L.21, paper-error, structural QE effect,
or final BGS claim is made.
