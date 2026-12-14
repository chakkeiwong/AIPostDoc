# D404 Appendix L Source-Preferred Mode/Readiness Result

Date: 2026-07-04 HKT

Verdict:

```text
D404_APPENDIX_L_SOURCE_PREFERRED_MODE_READINESS_PASS_D405_NOMINATED
```

D404 evaluated the D402/D403 source-preferred Appendix L candidate
`d401_v2_forward_rp_qp` at the prior-mean vector and ran bounded one-sided
local perturbations for every estimated parameter.

Primary numerical status:

```text
mode_readiness_status = mode_frontier_ready_candidate
base_lprior = 47.858641282031016
base_llike = -31193.183711612935
base_lprob = -31145.325070330906
finite_probe_count = 111/112
dimension_with_finite_side = 56/56
appendix_l_finite_probe_count = 4/4
best_dimension = sig_qe_b
best_direction = plus
best_lprob_minus_base = 2464.581951109074
first_failing_dimensions = none
```

Primary diagnostics:

```text
run/d404_mode_readiness_summary.tsv
run/d404_local_prior_mean_probe_table.tsv
run/d404_appendix_l_parameter_slice.tsv
run/d404_stop_audit.tsv
run/d404_appendix_l_source_preferred_mode_readiness_result.json
```

Next frontier: D405 bounded source-preferred mode-candidate construction plan for Appendix L candidate.

Stop audit: D404 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D404 does not establish posterior convergence, a mode estimate,
MCMC readiness, exact Appendix L author implementation, Table L.8 replication,
Figure L.16--L.17 replication, paper error, or final BGS committee-submission
completion.
