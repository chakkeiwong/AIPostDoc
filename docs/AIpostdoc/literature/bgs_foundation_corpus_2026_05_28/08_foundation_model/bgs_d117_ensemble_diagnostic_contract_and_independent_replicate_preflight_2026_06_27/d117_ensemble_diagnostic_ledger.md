# D117 Ensemble Diagnostic Contract Ledger

Date: 2026-06-27

## Phase Context

| field | value |
| --- | --- |
| parent phase | `D116_CONTINUES_TO_D117_DIAGNOSTIC_CONTRACT_AUDIT_NOT_OVERALL_GOAL_COMPLETION` |
| active goal | D115 supervised dual-lane debugging, Lane A first then Lane B and legitimate bugs |
| diagnostic bug | walker-wise split R-hat may not be a valid primary convergence/blocking gate for emcee/DIME ensemble output |
| Lane A parent backend | `../bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/run/output/d115_lane_a_restricted_dime_96w512.h5` |
| Lane B parent backend | `../bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5` |
| nonclaim | no posterior validity, final BGS code/doc, active `lamb_cbl`, full-54 truth, shock extraction, counterfactual readiness, or final BGS truth |

## D117-A1 Diagnostic Contract Audit

| field | value |
| --- | --- |
| node_id | `D117-A1` |
| trigger | D115/D116 finite DIME artifacts were blocked by walker-wise split R-hat, while local pydsge/emcwrap code uses integrated autocorrelation reporting and DIME couples walkers |
| planned artifact | `run/d117_a1_ensemble_diagnostic_contract_audit.py` |
| planned action | no-new-MCMC code/source inspection plus backend diagnostic recomputation for Lane A and B16 |
| pass gate | classify old R-hat gate and route to Lane-A independent-replicate preflight or exact blocker |
| nonclaim | no posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D117_A1_WALKER_RHAT_GATE_DEMOTED_TO_EXPLANATORY_ONLY` |
| local pydsge/emcwrap contract | installed `pydsge.mcmc` and `emcwrap.sampler` report integrated autocorrelation time, not R-hat |
| DIME walker coupling evidence | installed `emcwrap.moves.DIMEMove` updates proposal statistics from the ensemble and proposes differential-evolution moves across walkers |
| old gate status | walker-wise split R-hat is demoted to explanatory-only for these DIME ensemble backends |
| Lane A backend status | finite/moving; walker-wise R-hat still high, but rough tau max `107.86001594020443` on `512` steps shows preflight-length chains, not posterior certification |
| Lane B B16 backend status | finite/moving; walker-wise R-hat still high, but rough tau max `55.60207381708274` on `256` steps shows preflight-length chains, not posterior certification |
| next frontier | `D117-A2` Lane-A independent-replicate preflight under repaired diagnostic contract |

## D117-A2 Lane-A Independent-Replicate Preflight

| field | value |
| --- | --- |
| node_id | `D117-A2` |
| trigger | D117-A1 demoted the old walker-wise R-hat primary gate and requires a replacement diagnostic before Lane A can be routed onward |
| planned artifact | `run/d117_a2_lane_a_independent_replicate_preflight.py` |
| planned action | run four bounded independent Lane-A DIME ensembles with package-local backend artifacts and compare finite/movement, autocorrelation adequacy, log-probability neighborhoods, and watched-parameter summaries |
| pass gate | preflight passes only if every replicate is finite/moving, rough tau is interpretable, and replicate-level posterior summaries do not show large incompatible neighborhoods; passing nominates a longer replacement posterior protocol but does not certify convergence |
| nonclaim | no posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D117_A2_LANE_A_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL` |
| finite/moving | pass: all four replicates finite with acceptance fractions `0.33642578125` to `0.3583170572916667` |
| preflight tau interpretability | pass: min `nsteps/(50*tau)` ratios `0.08579383242480285` to `0.10305567488464729`; preflight only, not convergence |
| replicate neighborhood compatibility | pass: best log-probability spread `1.4382333068583648`; worst watched median spread over pooled sd `0.6397186725327861` |
| decision | Lane A no longer has an evidence-backed blocker under the repaired diagnostic contract; it nominates a longer replacement posterior protocol but does not certify posterior validity |
| next frontier | `D117-B1` apply repaired diagnostic contract to the B16 Lane-B artifact |

## D117-B1 B16 Repaired-Contract Existing-Backend Audit

| field | value |
| --- | --- |
| node_id | `D117-B1` |
| trigger | D117-A2 passed Lane A as a preflight only; active goal requires Lane B active-`lamb_cbl`/full-54 bugs next |
| planned artifact | `run/d117_b1_b16_repaired_contract_existing_backend_audit.py` |
| planned action | no-new-MCMC comparison of B16 existing backend against D117-A2 Lane-A replacement diagnostic summaries, using finite/movement, tau, log-probability, and watched-parameter stability evidence |
| pass gate | decide whether B16 is ready for a bounded independent-replicate preflight, blocked by active `lamb_cbl`/model design, or blocked by computational/posterior geometry under the repaired contract |
| nonclaim | no posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D117_B1_B16_REPAIRED_CONTRACT_COMPARABLE_NOMINATES_BOUNDED_REPLICATE_PREFLIGHT` |
| B16 finite/moving | pass: finite log probabilities with acceptance fraction `0.35333251953125` |
| B16 tau comparability | pass for preflight: min `nsteps/(50*tau)` `0.09208289634741955`, comparable to Lane-A A2 range `0.08579383242480285` to `0.10305567488464729` |
| B16 log-probability neighborhood | best B16 log probability `-1029.8973765246585`, substantially higher than Lane-A restricted diagnostic because B16 is a different active/full-54 diagnostic surface |
| active `lamb_cbl` note | D115-B6b still says active `lamb_cbl` remains boundary/nonidentified; B1 does not repair that model-design issue |
| next frontier | `D117-B2` bounded B16 independent-replicate preflight |

## D117-B2 B16 Independent-Replicate Preflight

| field | value |
| --- | --- |
| node_id | `D117-B2` |
| trigger | D117-B1 found existing B16 backend comparable under the repaired contract |
| planned artifact | `run/d117_b2_b16_independent_replicate_preflight.py` |
| planned action | run two bounded B16 DIME ensembles from the B16 best sampled center and compare finite/movement, tau, log-probability neighborhoods, and watched-parameter summaries |
| pass gate | preflight passes only if both replicates are finite/moving, tau is interpretable, and watched-parameter median spread is not incompatible; passing nominates a longer Lane-B replacement posterior protocol but does not certify posterior validity or active `lamb_cbl` repair |
| nonclaim | no posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D117_B2_B16_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL` |
| finite/moving | pass: both replicates finite and moving, with acceptance fractions `0.3763020833333333` and `0.3603515625` |
| preflight tau interpretability | pass for preflight only: min `nsteps/(50*tau)` ratios `0.08501093455582945` and `0.07893347667511448` |
| replicate neighborhood compatibility | pass for preflight only: best log-probability spread `0.23390652187845262`; worst watched median spread over pooled sd `0.6392208452765807` |
| decision | B16 no longer has an evidence-backed method-geometry blocker under the repaired short-run diagnostic contract; it nominates a longer replacement posterior protocol but does not certify posterior convergence |
| next frontier | `D117_CLOSE_REPAIRED_DIAGNOSTIC_CONTRACT_WITH_ACTIVE_LAMBCBL_MODEL_DESIGN_BLOCKER` |

## D117 Phase Decision

| field | value |
| --- | --- |
| phase verdict | `D117_REPAIRED_DIAGNOSTIC_CONTRACT_CLOSED_WITH_ACTIVE_LAMBCBL_MODEL_DESIGN_BLOCKER` |
| diagnostic-contract repair | walker-wise split R-hat is demoted to explanatory-only for the local pydsge/emcee DIME backends because the installed sampler contract reports integrated autocorrelation time and DIME couples walkers |
| Lane A state | restricted candidate passes a bounded independent-replicate preflight under the repaired contract and nominates a longer replacement posterior protocol |
| Lane B B16 state | B16 active/full-54 diagnostic surface passes a bounded independent-replicate preflight under the repaired contract and nominates a longer replacement posterior protocol |
| remaining model-design blocker | active `lamb_cbl` remains unresolved: D115-B1/B2/B6b evidence points to boundary or weak/non-identification, not a repaired full-54 active restoration |
| next scientific move | write a source/model-design decision package for active `lamb_cbl`: fixed-low/restricted candidate as main usable lane versus a source-backed model redesign or boundary-aware parameterization as a separate research lane |
| nonclaims | no posterior validity, no final BGS code, no final BGS document, no active `lamb_cbl` repair, no full-54 BGS truth, no shock extraction, no counterfactual readiness, and no final BGS truth |
