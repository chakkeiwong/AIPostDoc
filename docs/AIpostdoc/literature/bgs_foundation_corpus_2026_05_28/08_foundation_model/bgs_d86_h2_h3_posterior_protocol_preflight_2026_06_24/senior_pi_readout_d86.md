# Senior PI Readout: D86

Date: 2026-06-24

D86 moved the H2/H3 paper-zero candidates past the runtime mechanics stage but
did not reach posterior/model-choice readiness.

The good news: both candidates now run fresh finite Dynare MH chains under the
D85 `lyapunov_db` repair. The final bounded diagnostic used two chains of 4000
draws per candidate at `mh_jscale=0.15`; all chain and log-kernel entries are
finite.

The blocking result: convergence still fails broadly.

| candidate | max split R-hat | parameters above 1.1 | verdict |
| --- | ---: | ---: | --- |
| H2: paper-zero with lagged CBL cashflow retained | `1.8773` | `26/45` | not posterior-ready |
| H3: paper-zero with lagged CBL cashflow removed | `1.8769` | `27/45` | not posterior-ready |

Top remaining offenders:

| candidate | leading offender parameters |
| --- | --- |
| H2 | `rho_lk`, `theta`, `LEV`, `e_z`, `kap_tau`, `rho_r` |
| H3 | `phi_pi`, `theta`, `rho_u`, `mean_l`, `phi_y`, `e_i` |

The tail/burn-in audit made the verdict stronger: dropping 25/50/75 percent of
each chain did not rescue R-hat. This is not just a start-up accounting issue.

Current best code artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24/local_inputs/d86053240f15_h2_mh4000.mod
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24/local_inputs/d86053240f15_h3_mh4000.mod
```

Next technical step: do not simply run longer chains. The next useful block is
a proposal-covariance / transformed-parameter / parameter-blocking audit, using
Dynare and closest source-model practice, then a repaired bounded convergence
protocol if that audit finds a justified move.

D86 does not provide posterior validity, H2/H3 model selection, economic
comparison, shock/counterfactual readiness, or final BGS truth.
