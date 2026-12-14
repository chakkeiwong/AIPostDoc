# D116 B16 Method-Geometry Localization Ledger

Date: 2026-06-26

## Phase Context

| field | value |
| --- | --- |
| parent phase | `D115_DUAL_LANE_CLOSED_WITH_POSTERIOR_METHOD_GEOMETRY_BLOCKER` |
| parent close record | `../bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/d115_phase_close_method_geometry_blocker.md` |
| best parent backend | `../bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5` |
| continuation reason | D115 phase close is not overall 8-hour goal completion; B16 still has a legitimate no-new-MCMC method-geometry localization bug. |
| nonclaim | D116 does not assume final BGS code/doc readiness, posterior validity, active `lamb_cbl` repair, full-54 truth, shock extraction, or counterfactual readiness. |

## D116-A1 B16 Window And Representation Localization

| field | value |
| --- | --- |
| node_id | `D116-A1` |
| trigger | B16 finite/moving recentered backend still failed R-hat gate; B17 cleared transform-accounting bug and identified expected sorted-root quotient geometry |
| planned artifact | `run/d116_a1_b16_window_representation_localization.py` |
| planned action | no-new-MCMC localization of B16 by raw sorted parameters, original coordinates, canonical sorted-root coordinates, and source root/coefficient coordinates |
| pass gate | classify as early-window artifact, coordinate artifact, localized offender block, or persistent method-geometry blocker |
| nonclaim | no posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D116_A1_B16_LOCALIZATION_PERSISTENT_DRIFT_OR_MULTIMODAL_GEOMETRY` |
| full raw max R-hat | `1.4101998942246547` |
| drop50 raw max R-hat | `1.9330082991300548` |
| last25 raw max R-hat | `2.611407885758942` |
| full canonical-coordinate max R-hat | `1.4344950658576356` |
| full source-coordinate max R-hat | `1.3620667484067872` |
| decision | not a longer-chain nomination; late windows worsen across representations |
| next frontier | `D116-A2` terminal cluster and drift decomposition |

## D116-A2 Terminal Cluster And Drift Decomposition

| field | value |
| --- | --- |
| node_id | `D116-A2` |
| trigger | D116-A1 showed late-window worsening consistent with persistent drift or multimodal geometry |
| planned artifact | `run/d116_a2_terminal_cluster_drift_decomposition.py` |
| planned action | no-new-MCMC terminal high/low log-probability group comparison, parameter/source-coordinate separation, and per-walker drift decomposition |
| pass gate | classify separation as localized block, broad method geometry, or insufficient evidence |
| nonclaim | no posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D116_A2_TERMINAL_SEPARATION_WEAK_OR_INSUFFICIENT_LOCALIZATION` |
| high-minus-low terminal log probability mean | `9.387772348859698` |
| parameters with abs standardized high-low difference >= 1 | `0` |
| parameters with abs terminal log-prob correlation >= 0.55 | `0` |
| source coordinates with abs standardized high-low difference >= 1 | `0` |
| top weak separators | `sig_z,sig_w,mu_w,rootk2,phi_sprd,rho_lk,phi_pi,i_w` |
| decision | no source-backed local block nominated; next justified node is bounded sampler-geometry preflight |
| next frontier | `D116-A3` bounded sampler-geometry preflight |

## D116-A3 Bounded Sampler-Geometry Preflight

| field | value |
| --- | --- |
| node_id | `D116-A3` |
| trigger | D116-A2 found terminal log-probability separation without a small localized parameter/source-coordinate block |
| planned artifact | `run/d116_a3_bounded_sampler_geometry_preflight.py` |
| planned action | four short package-local DIME diagnostics centered at the best B16 sampled point, varying only start radius and AIMH probability |
| pass gate | nominate confirmatory method protocol only if a config materially improves R-hat without late-window worsening; otherwise close as method-geometry blocker |
| nonclaim | short method preflight does not certify posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D116_A3_SAMPLER_GEOMETRY_PREFLIGHT_NO_SAFE_PROMOTION` |
| best config by full max R-hat | `wide_radius` |
| B16 full max R-hat | `1.4101998942246547` |
| best A3 full max R-hat | `1.4560258645169526` |
| best minus B16 full max R-hat | `0.045825970292297846` |
| late-window status | all four A3 configs worsen in late windows; last25 max R-hat ranges from `2.502521832440512` to `3.3425549094880034` |
| decision | no D116-A3 method setting is promoted; D116 cannot close as final code/doc |
| next frontier | `D117` diagnostic-contract audit, because walker-wise split R-hat may not be an authoritative primary gate for an emcee/DIME ensemble sampler |

## D116 Continuation Decision

D116-A1, D116-A2, and D116-A3 repeatedly show that the current finite DIME
artifacts fail the existing walker-wise split R-hat gate. However, local
`pydsge`/`emcwrap` code inspection shows that their own ensemble-MCMC reporting
contract emphasizes integrated autocorrelation time and summary stability, while
`DIMEMove` updates proposals from the ensemble itself. Therefore D116 should
not stop the active 8-hour goal by treating walker-wise R-hat as a proven
posterior/method blocker until D117 audits whether that gate was semantically
valid.

Continuation verdict:

```text
D116_CONTINUES_TO_D117_DIAGNOSTIC_CONTRACT_AUDIT_NOT_OVERALL_GOAL_COMPLETION
```
