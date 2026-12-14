# D310 Phase Result: Appendix I/J/K Bounded Mode Candidates

Date: 2026-07-02

Verdict: `D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PASS`

D310 starts from the D309 mode-ready seeds and runs a transparent bounded
coordinate search. The output is a set of candidate vectors and objective
improvement diagnostics. These candidates are useful starting points for a
future appendix posterior or table-replication plan, but they are not posterior
modes and they do not certify convergence.

## Candidate Results

- `appendix_i_endogenous_qe_source_seed`: `improved_candidate`, lprob gain `17173.708467886492`, evals `233`, accepted steps `109`.
- `appendix_j_strict_1983q1_2008q2`: `improved_candidate`, lprob gain `7029.258913283996`, evals `185`, accepted steps `90`.
- `appendix_j_strict_1983q1_2008q3`: `improved_candidate`, lprob gain `7074.017261399022`, evals `185`, accepted steps `88`.
- `appendix_k_extended_1983q1_2019q4`: `improved_candidate`, lprob gain `20521.56922398047`, evals `223`, accepted steps `107`.

## Route Matrix

| seed | status | evidence | nonclaim |
| --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | improved_candidate | base=-29288.200994726783 candidate=-12114.492526840293 gain=17173.708467886492 evals=233 accepted=109 moved=54 error= | bounded candidate only; not posterior mode, convergence, table, or figure replication |
| appendix_j_strict_1983q1_2008q2 | improved_candidate | base=-11468.649597922258 candidate=-4439.390684638262 gain=7029.258913283996 evals=185 accepted=90 moved=39 error= | bounded candidate only; not posterior mode, convergence, table, or figure replication |
| appendix_j_strict_1983q1_2008q3 | improved_candidate | base=-11525.097466859736 candidate=-4451.080205460714 gain=7074.017261399022 evals=185 accepted=88 moved=41 error= | bounded candidate only; not posterior mode, convergence, table, or figure replication |
| appendix_k_extended_1983q1_2019q4 | improved_candidate | base=-35436.45157897981 candidate=-14914.882354999338 gain=20521.56922398047 evals=223 accepted=107 moved=52 error= | bounded candidate only; not posterior mode, convergence, table, or figure replication |
