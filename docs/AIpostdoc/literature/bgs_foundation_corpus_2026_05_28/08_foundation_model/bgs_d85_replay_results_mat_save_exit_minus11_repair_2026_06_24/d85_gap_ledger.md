# D85 Gap Ledger

Date: 2026-06-24

| gap | status after D85 | evidence | next action |
| --- | --- | --- | --- |
| stale replay artifact contamination | closed | D85D showed historical D76 `*_results.mat` and `*_pindx.mat` were stale; fresh direct-driver artifacts are now required | keep freshness checks in all replay/mechanics gates |
| replay exit `-11` after Laplace output | closed as runtime backend issue | D85F localized live exit to `lyapunov_solver(T,R,Q,options_)`; D85G/H showed documented `lyapunov_db` backend writes fresh `results.mat` | carry `lyapunov_db` driver patch into paper-zero candidate runtime variants |
| clean H2/H3 replay artifacts | closed | D85H clean `lyapunov_db` replay wrote fresh binary MAT `results.mat` for D76/H2/H3 | use D85H artifacts as replay gate evidence |
| H2/H3 bounded MH mechanics | closed with limits | D85I `mh_replic=40`, one-chain mechanics wrote fresh result, mode, history, and chain files for H2/H3; `x2=1800/1800` finite and `logpo2=40/40` finite for both | proceed to posterior-protocol preflight only; do not treat 40 draws as posterior evidence |
| posterior validity/convergence | still open | D85I stdout reports modified harmonic mean `Log data density is -Inf`; the run is intentionally too short for posterior claims | create a separate posterior protocol with convergence diagnostics before economic comparison |
| H2 versus H3 model-choice comparison | still open | both H2/H3 now pass mode, replay, and bounded mechanics gates; no fair posterior/economic comparison yet | next phase should compare H2/H3 under a reviewed posterior/economic protocol |
| full 54-row BGS surface | still open | D85 works on the restricted 45-estimated-row paper-zero variants | defer until restricted paper-zero candidate family is stable |
| shock/counterfactual readiness | still blocked | no posterior/convergence/economic gate passed | requires explicit authorization and protocol after posterior gates |
| final BGS truth/final model | still blocked | D85 is an engineering mechanics repair phase only | final report must state remaining nonclaims |
