# Senior PI Readout: D85

Date: 2026-06-24

D85 solved the D84 replay crash. The problem was not specific evidence against
the H2/H3 paper-zero candidates. Once stale D76 files were excluded, the live
runtime crash reproduced for D76, H2, and H3 and was localized to Dynare's
default Lyapunov solver inside `DsgeSmoother`.

The package-local repair is to run the generated driver with Dynare's
documented `lyapunov_db` backend and Octave MAT save defaults. With that repair,
clean H2 and H3 replays write standard binary MAT `results.mat` files.

I also ran the bounded mechanics gate requested after replay passed:

| candidate | mechanics result |
| --- | --- |
| H2: `lamb_cbl=0`, `NU_CBL=0`, lagged CBL cashflow retained | pass: 40 x 45 finite chain entries; 40/40 finite log-kernel values |
| H3: `lamb_cbl=0`, `NU_CBL=0`, lagged CBL cashflow removed | pass: 40 x 45 finite chain entries; 40/40 finite log-kernel values |

Important limitation: the 40-draw run is mechanics only. Dynare's short-chain
modified harmonic mean attempt reports `Log data density is -Inf`, so D85 does
not provide posterior comparison evidence.

Current best code artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/d85i031715_h2mh40_db.mod
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/d85i031715_h3mh40_db.mod
```

Next technical step: write and audit a posterior-protocol preflight for H2 vs
H3. That protocol must set chain budgets, seeds, convergence diagnostics, and
veto criteria before any longer MCMC or economic analysis.
