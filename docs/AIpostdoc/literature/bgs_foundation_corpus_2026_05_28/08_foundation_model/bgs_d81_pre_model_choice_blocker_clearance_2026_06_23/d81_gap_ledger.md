# D81 Gap Ledger

Date: 2026-06-23

Scope: blockers 2-6 that must be cleaned before the later two-candidate
comparison between `lambda_CBL=0` and `lambda_CBL=0.149`.

## Ledger

| blocker | D81 result | remaining work |
| --- | --- | --- |
| 2. Non-`lamb_cbl` fixed/deferred rows | Eight rows were audited with source/code/runtime provenance. None is an arbitrary hidden model-choice row. `mean_spread` and `rho_gz` are defensible source/calibration rows; `mean_term_spread`, `rho_i`, `rho_w`, `rho_z`, and `zeta_w` are necessary restrictions with known sensitivity/boundary history; `rho_g` is deferred and lower priority. | D82 must use a symmetric fixed-row policy for both `lambda_CBL` candidates, or explain any asymmetry before runtime. The final report must explain that these restrictions are part of the restricted candidate, not full BGS truth. |
| 3. Posterior convergence diagnostics | D81 confirmed the existing D77 MH200 chain can be read: `x2` is `200 x 45`, all `9000/9000` parameter entries are finite, and all `200/200` `logpo2` entries are finite. This is plumbing only. | D82 needs a real posterior protocol for each candidate: multi-chain diagnostics, acceptance behavior, trace/mixing checks, split R-hat/ESS or a documented equivalent, and an explicit convergence/nonconvergence verdict. |
| 4. pydsge-Dynare objective residual | D81 preserved the D76 certificate: likelihood residual about `0.2419`; posterior/objective residual about `2.0115`, consistent with prior-normalization/objective-accounting differences seen in D73/D74. | Do not claim exact pydsge-Dynare equivalence. If D82 posterior conclusions are sensitive to this residual, run a focused prior-normalization/objective convention audit before economic interpretation. |
| 5. D80 profile replay `-11` | D81 quarantined the D80 profile replays as sensitivity-log-only evidence: seven finite printed points, zero `results.mat`, return code `-11`. A clean one-point `lambda_CBL=0.149` replay reproduced parser success and Dynare `-11` with no `results.mat`. | The accepted runnable gate remains D75/D76/D77, not D80 profile variants. D82 may use profile logs as motivation only, not as a code/pass gate. Debug the profile writer only if it becomes necessary for a formal profile-likelihood appendix. |
| 6. Shock/counterfactual readiness | D81 wrote a readiness gate: posterior validity, candidate symmetry, target definition, shock definition, comparison metric, and nonclaim boundary. | No shock extraction or counterfactual runtime until the posterior gate passes for the candidate being analyzed and exact BGS target figures/tables/moments are named. |

## Current Verdict

```text
D81_PRE_MODEL_CHOICE_BLOCKERS_NARROWED_WITH_EXACT_REMAINING_WORK
```

No senior-PI intervention is required before drafting the D82 plan, but D82
posterior/MCMC runtime and economic analysis remain a separate authorization
boundary.
