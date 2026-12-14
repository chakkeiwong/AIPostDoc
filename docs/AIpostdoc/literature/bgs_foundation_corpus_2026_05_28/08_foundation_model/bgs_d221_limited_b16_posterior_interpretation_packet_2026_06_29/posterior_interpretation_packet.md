# Limited-B16 Posterior Interpretation Packet

Decision: the existing D136 posterior summaries now support a limited, human-readable posterior interpretation for the D219 limited-B16 surface of record. This narrows the publication-grade posterior blocker by retiring the specific missing row `no posterior moments or economic interpretation` for limited B16.

This is not final BGS posterior validation. The two D136 chains are append-only continuations of D132 chains, not a fresh independent posterior campaign, and the surface remains the limited-B16 bridge rather than the selected final BGS model.

## Sampler Evidence Being Interpreted

- surface of record: limited B16 bridge
- combined seeds: 2
- active steps per seed: 16384
- acceptance range: 0.1845-0.186
- minimum steps over 50 tau: 1.124
- best log-probability spread: 0.1196
- worst watched median spread over pooled posterior sd: 0.06971

## Parameter-Family Interpretation

| family | n parameters | parameters | widest sd parameters | min steps over 50tau | interpretation |
| --- | --- | --- | --- | --- | --- |
| QE/OBC law-of-motion roots | 7 | kap_tau, pac, phiss, rootb1, rootb2, rootk1, rootk2 | phiss sd=0.956, kap_tau sd=0.09908, rootb2 sd=0.05291 | 1.124 | The QE/OBC root and lower-bound objects are finite and stable enough to describe the restricted surface. They do not close the exact-OBC comparator or accepted-approximation-standard blocker. |
| financial-intermediary and liquidity block | 4 | LEV, rho_cbl, rho_lk, theta | LEV sd=0.6787, theta sd=0.07445, rho_lk sd=0.04485 | 1.518 | The financial block is the most important limited-B16 interpretation boundary. Leverage and banker survival/persistence objects are finite, and CBL-shock persistence is stable, but active lambda_CBL remains outside the validated surface. |
| investment and capital adjustment | 1 | psi | psi sd=0.06793 | 2.076 | The investment-adjustment block is finite and stable in the limited-B16 posterior summaries. This matters because investment is one of the headline variables in the LSAP counterfactual replay, but D221 still does not authorize counterfactual truth claims. |
| markup shocks and indexation | 2 | mu_p, mu_w | mu_w sd=0.06306, mu_p sd=0.04924 | 1.868 | Markup-shock persistence/indexation objects are finite and stable enough for the restricted surface. D221 does not claim that these recover the paper's full estimated posterior. |
| policy and conventional persistence | 8 | phi_dy, phi_pi, phi_sprd, phi_y, rho, rho_p, rho_r, rho_u | phi_pi sd=0.1414, rho_u sd=0.1041, rho_r sd=0.08885 | 1.293 | The Taylor-rule and persistence parameters are interpretable: inflation response is above one, output-growth response is positive, and spread response is positive. The level-output response has uncertainty around zero, so it should not be overread. |
| preferences and household block | 4 | h, sig_c, sig_l, tpr_beta | sig_l sd=0.3274, sig_c sd=0.05638, tpr_beta sd=0.04053 | 1.68 | The limited-B16 posterior keeps the household block in a familiar Smets-Wouters-like range: habit is high, intertemporal curvature is above one, and labor disutility curvature is imprecise but finite. This supports the restricted bridge as a plausible macro block, not a final BGS validation. |
| production and price/wage rigidities | 5 | Phi_p, alpha, i_p, i_w, zeta_p | i_w sd=0.1015, i_p sd=0.1003, Phi_p sd=0.06956 | 1.891 | The real and nominal rigidities are stable across the two D136 replicates. They provide the sticky-price/sticky-wage backbone needed before interpreting financial and policy shocks. |
| shock scales | 11 | sig_cbl, sig_g, sig_i, sig_lk, sig_p, sig_qe_b, sig_qe_k, sig_r, sig_u, sig_w, sig_z | sig_u sd=0.3697, sig_lk sd=0.1598, sig_i sd=0.05193 | 1.494 | The shock scales are finite and positive in the limited-B16 posterior summaries. They support mechanics for the restricted bridge, while the synthetic known-truth and posterior validation blockers remain separate. |
| trend and steady-state means | 3 | mean_Pi, mean_l, trend | mean_l sd=1.116, mean_Pi sd=0.08628, trend sd=0.01961 | 1.758 | The steady-state and trend objects are estimated as accounting anchors for the observed series. Their posterior summaries should be read as part of the measurement contract, not as independent evidence about the BGS financial mechanism. |

## Most Sensitive Watched Replicate Comparisons

| parameter | family | spread over pooled sd | status | reader meaning |
| --- | --- | --- | --- | --- |
| rho_r | policy and conventional persistence | 0.06971 | stable | replicate medians are close relative to posterior dispersion |
| theta | financial-intermediary and liquidity block | 0.05424 | stable | replicate medians are close relative to posterior dispersion |
| rho_cbl | financial-intermediary and liquidity block | 0.053 | stable | replicate medians are close relative to posterior dispersion |
| rootk1 | QE/OBC law-of-motion roots | 0.04823 | stable | replicate medians are close relative to posterior dispersion |
| sig_i | shock scales | 0.0386 | stable | replicate medians are close relative to posterior dispersion |
| kap_tau | QE/OBC law-of-motion roots | 0.03209 | stable | replicate medians are close relative to posterior dispersion |
| LEV | financial-intermediary and liquidity block | 0.03018 | stable | replicate medians are close relative to posterior dispersion |
| psi | investment and capital adjustment | 0.0282 | stable | replicate medians are close relative to posterior dispersion |
| zeta_p | production and price/wage rigidities | 0.02171 | stable | replicate medians are close relative to posterior dispersion |
| rho_lk | financial-intermediary and liquidity block | 0.01957 | stable | replicate medians are close relative to posterior dispersion |
| rootb1 | QE/OBC law-of-motion roots | 0.01924 | stable | replicate medians are close relative to posterior dispersion |
| rho | policy and conventional persistence | 0.01917 | stable | replicate medians are close relative to posterior dispersion |

## Committee Interpretation

The limited-B16 posterior is coherent enough to describe the restricted executable bridge. The household, nominal-rigidity, policy, financial-intermediary, QE/OBC-root, and shock-scale families have finite posterior summaries, and the watched replicate medians are close relative to posterior dispersion. The most sensitive watched comparison is the monetary-policy persistence parameter, and even that spread is about 0.07 pooled standard deviations.

The economic interpretation is therefore bounded but useful. Limited B16 behaves like a Smets-Wouters/Gertler-Karadi-style restricted macro-financial bridge with high habit, an inflation response above one, positive spread response, finite leverage and banker-survival objects, persistent CBL-shock dynamics, and positive QE shock scales. Those statements are about the restricted surface only.

The interpretation cannot be upgraded to final BGS posterior validation without either a reviewed append-only equivalence defense or fresh independent posterior replicates, plus closure of the separate final-candidate, OBC/effect-size, synthetic known-truth, and end-to-end regeneration blockers.
