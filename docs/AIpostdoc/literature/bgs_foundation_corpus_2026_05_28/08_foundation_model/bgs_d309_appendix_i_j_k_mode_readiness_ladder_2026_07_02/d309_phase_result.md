# D309 Phase Result: Appendix I/J/K Bounded Mode-Readiness Ladder

Date: 2026-07-02

Verdict: `D309_APPENDIX_I_J_K_MODE_READINESS_PASS`

D309 starts from the already finite source-backed Appendix I, strict Appendix J,
and Appendix K seeds and asks a narrower question than posterior replication:
is the local pydsge posterior kernel around the prior-mean seed regular enough
to justify a later bounded mode or posterior frontier?

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `mode_ready_candidate`, base lprob `-29288.200994726783`, finite probes `112/112`, first failing dimensions `none`.
- `appendix_j_strict_1983q1_2008q2`: `mode_ready_candidate`, base lprob `-11468.649597922258`, finite probes `90/90`, first failing dimensions `none`.
- `appendix_j_strict_1983q1_2008q3`: `mode_ready_candidate`, base lprob `-11525.097466859736`, finite probes `90/90`, first failing dimensions `none`.
- `appendix_k_extended_1983q1_2019q4`: `mode_ready_candidate`, base lprob `-35436.45157897981`, finite probes `108/108`, first failing dimensions `none`.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | mode_ready_candidate | setup=OK observables=True base_finite=True finite_probe_rate=1.0 dimension_rate=1.0 failing_dims= error= | supports later bounded mode/posterior frontier | not posterior, not mode convergence, not table/figure replication |
| appendix_j_strict_1983q1_2008q2 | mode_ready_candidate | setup=OK observables=True base_finite=True finite_probe_rate=1.0 dimension_rate=1.0 failing_dims= error= | supports later bounded mode/posterior frontier | not posterior, not mode convergence, not table/figure replication |
| appendix_j_strict_1983q1_2008q3 | mode_ready_candidate | setup=OK observables=True base_finite=True finite_probe_rate=1.0 dimension_rate=1.0 failing_dims= error= | supports later bounded mode/posterior frontier | not posterior, not mode convergence, not table/figure replication |
| appendix_k_extended_1983q1_2019q4 | mode_ready_candidate | setup=OK observables=True base_finite=True finite_probe_rate=1.0 dimension_rate=1.0 failing_dims= error= | supports later bounded mode/posterior frontier | not posterior, not mode convergence, not table/figure replication |

This diagnostic does not run MCMC or reproduce Appendix I/J/K tables, figures,
or posterior summaries. It only upgrades or preserves the Appendix I/J/K
same-object route blocker at the mechanical mode-readiness layer.
