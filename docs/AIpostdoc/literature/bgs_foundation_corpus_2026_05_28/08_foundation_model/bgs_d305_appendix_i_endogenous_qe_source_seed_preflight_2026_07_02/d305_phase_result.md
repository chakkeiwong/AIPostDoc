# D305 Phase Result: Appendix I Endogenous-QE Source Seed

Date: 2026-07-02

Verdict: `D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_PASS`

D305 constructs a package-local Appendix I seed by starting from the captured
public YAML and adding only the two Appendix I feedback-parameter priors:
`phi_qeb` and `phi_qek`, both beta with mean `0.900` and standard deviation
`0.050`, as reported in Appendix I's parameter tables. The source YAML already
contains the endogenous-QE rule equations, but calibrates both feedback
parameters at zero and omits their priors.

The source-seed setup status is `OK`. Its
finite-probability status is `OK` with
`lprior=48.01232482315119`, `llike=-41560.219745974246`,
and `lprob=-41512.20742115109` at the declared prior-mean test
vector. The loaded pydsge window contains `187`
rows. The captured raw data cover `1973Q2` to
`2019Q4`; current public pydsge estimation starts at
`1998Q1`, while an older captured
author script records a broader 1973--2019 loading route.

No repaired-surface fallback was run because the raw source seed reached the declared preflight frontier.

This is not an Appendix I posterior result. It does not reproduce Tables
I.2--I.3 or Figures I.9--I.10. It only determines whether the Appendix I route
has a legitimate package-local pydsge seed.

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
| official_appendix_i_source_anchor | pass | official appendix text contains equations I.1-I.2 and Tables I.2-I.3 | text anchors do not provide posterior/output objects | use source anchors only to justify local seed construction |
| package_local_phi_priors | pass | local YAML docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml has phi_qeb/phi_qek beta priors at mean 0.900 std 0.050 | does not reproduce Appendix I posterior | parse/setup source seed |
| source_seed_parse_setup | OK | ndim=56 priors=56 rows=187 | setup pass is not posterior, mode, table, or figure replication | evaluate finite prior/likelihood/probability at declared prior-mean vector |
| source_seed_finite_probability | OK | lprior=48.01232482315119 llike=-41560.219745974246 lprob=-41512.20742115109 error= | finite probability at one vector is a route seed only | if pass, plan bounded Appendix I mode/posterior frontier separately |
