# D90 Gap Ledger

Date: 2026-06-25

| gap | status after D90 | evidence | next action |
| --- | --- | --- | --- |
| Dynare `exit -11` / missing fresh `results.mat` | closed for D90 package-local posterior runner | direct generated-driver execution with `lyapunov_db` produced fresh B1/grid/B2 result, mode, history, and chain files with return code 0 | preserve runner patch |
| D75-D restricted posterior mechanics | closed as runnable | B2 four-chain artifacts finite; target acceptance `0.363-0.373` | use as current runnable Dynare restricted code artifact |
| D75-D restricted posterior validity | blocked | B2 max R-hat `1.736`; `11/45` above 1.1; ESS min `215.6` | D91 author-sampler/pydsge-DIME or transformed-parameter protocol |
| rootb1/rootb2 label/source-transform geometry | narrowed, not closed | source coordinates `rootb1+rootb2` and `-rootb1*rootb2` improve R-hat to about `1.13` but still fail | consider source-transform parameterization or report label-invariant diagnostics |
| financial/CBL ridge (`rho_lk/e_lk`, `LEV`, `phi_y`, `pac`) | active blocker | B2 and windowed diagnostics show persistent drift after burn-in | inspect author sampler and source priors/support; avoid blind chain lengthening |
| author-code sampler parity | newly explicit blocker | official script uses `pydsge`, `emcwrap.DIMEMove`, 200 walkers, prior transform; current env lacks `pydsge` | create D91 environment/protocol gate |
| final code/doc gate | blocked | runnable restricted Dynare code exists, but posterior validity and source-consistent sampler evidence missing | final report must be honest resolved-or-blocked, not final BGS truth |
