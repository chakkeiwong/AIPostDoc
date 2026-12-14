# D414 Appendix L Remaining Mode/Proposal Repair Result

Date: 2026-07-04 HKT

Verdict:

```text
D414_APPENDIX_L_CANDIDATE_IMPROVED_PROPOSAL_STILL_BLOCKED_D415_NOMINATED
```

D414 continued the bounded deterministic repair from the D413 candidate using
only the remaining finite uphill rows in D413's smallest scaled proposal cloud.
It did not run an optimizer, MCMC, counterfactuals, shock extraction, or
Appendix L replication.

Primary numerical status:

```text
d413_lprob = -11005.593512865174
post_lprob = -10956.812133817963
post_lprob_gain_vs_d413 = 48.781379047211885
accepted_step_count = 16
offender_count = 20
best_scale = 0.025
best_scale_finite_rate = 1.0
best_scale_improving_rate = 0.5
best_scale_best_gain = 7.054465578949021
best_scale_top_improvers = theta:plus:7.0544656;chi:plus:0.87104459;rho_w:plus:0.8238192;rho_u:plus:0.67777572;sig_lk:plus:0.65115025;sig_i:plus:0.38597459;h:minus:0.34895202;sig_u:plus:0.31421754;sig_w:plus:0.24129691;sig_cbl:plus:0.1982161
```

Route decision:

```text
route = candidate_improved_but_proposal_still_blocked
status = blocked_with_progress
next_action = patch D415 bounded continuation or blocker-classifier around remaining D414 small-cloud offenders
```

Nonclaims: D414 is not posterior convergence, a certified mode, a posterior
covariance, Table L.8 replication, Figure L.16--L.17 replication, exact author
code, paper-error proof, or final BGS committee-submission completion.
