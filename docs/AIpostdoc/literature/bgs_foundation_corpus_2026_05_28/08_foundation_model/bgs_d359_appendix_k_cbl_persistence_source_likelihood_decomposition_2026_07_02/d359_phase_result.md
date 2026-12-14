# D359 Phase Result: Appendix K CBL/Persistence Decomposition

Date: 2026-07-02 / 2026-07-03 HKT

Verdict: `D359_APPENDIX_K_CBL_LIKELIHOOD_PRESSURE_CLASSIFIED`

D359 decomposes the D357 Appendix K source-root-guarded local-cloud pressure
into prior and likelihood components and compares the active dimensions with
the Appendix K local YAML/data witness. It does not run MCMC, covariance,
counterfactuals, or Appendix table/figure replication.

## Route Decision

- Route: `appendix_k_cbl_likelihood_pressure_pre_mode_node`
- Status: `pre_mode_likelihood_pressure`
- Evidence: sig_cbl_plus_class=likelihood_dominated; sig_cbl_candidate=0.1976501919328525; sig_cbl_prior_center=0.1; sig_cbl_calibration=10.0; CBL_nonzero=63/148; CBL_max=7.912128831
- Next action: build a bounded likelihood-profile/mode-construction node for Appendix K, with explicit nonclaim that this is not sampler readiness

## Top Direction Decomposition

| parameter | direction | gain | prior delta | likelihood delta | classification |
| --- | --- | --- | --- | --- | --- |
| sig_cbl | plus | 1.9034092382980816 | -0.005067211961414131 | 1.9084764502595135 | likelihood_dominated |
| rho_z | plus | 0.35445835157884176 | -0.007805173197279913 | 0.36226352477615364 | likelihood_dominated |
| mean_term_spread | plus | 0.18649828968818838 | -0.07994565383950203 | 0.26644394352774725 | mixed_prior_likelihood |
| zeta_p | plus | 0.17373323837728094 | -0.03640429322032546 | 0.21013753159763837 | likelihood_dominated |
| rho_g | plus | 0.17341495765640502 | -0.005961305499564418 | 0.179376263155973 | likelihood_dominated |
| trend | minus | 0.16609962376469412 | -0.034522706811305426 | 0.20062233057592493 | likelihood_dominated |
| LEV | minus | 0.14155672060246616 | -0.004576811431622474 | 0.1461335320341277 | likelihood_dominated |
| sig_p | minus | 0.13934654283207237 | 0.014152940085363497 | 0.12519360274677638 | likelihood_dominated |
| h | plus | 0.11668117750264173 | 0.015088859935424637 | 0.10159231756733789 | likelihood_dominated |
| sig_w | plus | 0.11297153999612419 | -0.006519717503110201 | 0.1194912574992486 | likelihood_dominated |
| psi | plus | 0.1124157066215048 | -0.03669066802744325 | 0.14910637464890897 | mixed_prior_likelihood |
| lamb_cbl | minus | 0.10445279772670801 | 0.019208000000002556 | 0.08524479772677296 | mixed_prior_likelihood |
| sig_qe_k | plus | 0.09038455377663013 | -0.004046693743628538 | 0.09443124752033327 | likelihood_dominated |
| rho_u | plus | 0.0705377715044051 | -0.03560532564630137 | 0.10614309715083436 | mixed_prior_likelihood |
| mu_p | plus | 0.05642549422668708 | 0.0002410567172077549 | 0.05618443750950064 | likelihood_dominated |
| sig_u | minus | 0.051681580866898 | 0.00911427157382505 | 0.04256730929319019 | mixed_prior_likelihood |

## Parameter Source Comparison

| parameter | candidate | prior center | prior spread | calibration | calibration line | prior line |
| --- | --- | --- | --- | --- | --- | --- |
| sig_cbl | 0.1976501919328525 | 0.1 | 0.25 | 10.0 | L293: sig_cbl     : 10 | L362: sig_cbl  : [inv_gamma,0.1,.25] |
| rho_z | 0.6999999999999966 | 0.5 | 0.2 | 0.7 | L266: rho_z   : 0.7 | L338: rho_z   : [beta,0.5,0.20] |
| rho_g | 0.6624999999999974 | 0.5 | 0.2 | 0.8 | L268: rho_g   : 0.8 | L336: rho_g   : [beta,0.5,0.20] |
| mean_term_spread | 0.8302704497848086 | 0.5 | 0.1 | 0.1975 | L237: mean_term_spread : 0.1975 # 10y-2y Treasury spread: average: 1998Q1-2007Q4 | L372: mean_term_spread : [gamma,0.5,0.1] |
| zeta_p | 0.7148761534878352 | 0.5 | 0.1 | 0.7 | L254: zeta_p  : 0.7 | L324: zeta_p  : [beta,0.5,0.10] |
| trend | 0.3431987825014012 | 0.44 | 0.05 | 0.4123 | L238: trend : 0.4123 # represents the trend dY from 1998Q1 to 2007Q4 | L374: trend            : [normal,0.44,0.05] # Kulish et al. (2017) |
| LEV | 2.689294646273799 | 3.0 | 1.0 | 2.0 | L235: LEV : 2.00 # average leverage 1998Q1 - 2007Q4 | L368: LEV     : [normal,3.0,1.] |
| sig_p | 0.11439339107009606 | 0.1 | 0.25 | 0.3 | L289: sig_p   : 0.3 | L358: sig_p    : [inv_gamma,0.1,.25] |
| h | 0.5651844188393207 | 0.7 | 0.1 | 0.7 | L252: h       : 0.7 | L319: h       : [beta,0.7,0.1] |
| sig_w | 0.2225662028636945 | 0.1 | 0.25 | 1.0 | L290: sig_w   : 1.0 | L359: sig_w    : [inv_gamma,0.1,.25] |
| psi | 0.7236195445112705 | 0.5 | 0.15 | 0.8 | L257: psi     : 0.8 | L327: psi     : [beta,0.5,0.15] |
| lamb_cbl | 0.9796079999999997 | 3.0 | 3.0 | 2.0 | L230: lamb_cbl  : 2 | L370: lamb_cbl: [gamma,3.0,3.0] |
| rho_cbl | 0.8266483167745489 | 0.5 | 0.2 | 0.5 | L274: rho_cbl  : 0.5 | L344: rho_cbl : [beta, 0.5, 0.2] |

## Appendix K Data Summary

| variable | count | mean | std | min | max | nonzero count | first nonzero date |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CBL | 148 | 0.21635518121486488 | 1.0020299708543599 | 0.0 | 7.912128831 | 63 | 2002Q4 |
| CB_Loans | 148 | 2.3136634068993245 | 3.7149852188113495 | 0.0 | 9.882830551 | 51 | 2002Q4 |
| CB_Bonds_10Y | 148 | 2.3596871344054056 | 3.8982784305691633 | 0.0 | 11.85824478 | 45 | 2008Q4 |
| FFR | 148 | 0.9783389639527027 | 0.7617599719764905 | 0.018333333 | 2.8475 | 148 | 1983Q1 |
| GZSpread | 148 | 0.4939215652972973 | 0.2385999787566449 | 0.20185 | 1.928091667 | 148 | 1983Q1 |
| GDP | 148 | 0.4283036011486487 | 0.5918979106251353 | -2.412582667 | 1.973195678 | 148 | 1983Q1 |
| Inv | 148 | 0.43948767761486485 | 2.2814572915778695 | -9.57726424 | 7.282283526 | 148 | 1983Q1 |

## Interpretation

The live Appendix K pressure is not a source-root guard artifact. The strongest
`sig_cbl` direction is likelihood-dominated: increasing `sig_cbl` lowers the
prior slightly but improves the likelihood by about the full cloud gain. This
points to extended-sample data/observable pressure or unfinished mode
construction, not to a prior-only improvement. At the same time, the source
record is ambiguous enough to preserve a nonclaim: the YAML calibration block
sets `sig_cbl` to `10`, while the estimation prior line uses an inverse-gamma
entry centered at `0.1` with `.25` as its second parameter under the local
comment convention.

## Artifacts

- Top direction decomposition: `run/d359_top_direction_decomposition.tsv`
- Parameter source comparison: `run/d359_parameter_source_comparison.tsv`
- Appendix K data summary: `run/d359_appendix_k_data_summary.tsv`
- Route matrix: `run/d359_route_matrix.tsv`
- JSON result: `run/d359_appendix_k_cbl_persistence_decomposition_result.json`

## Nonclaims

No Appendix K posterior mode, covariance, sampler readiness, same-variant
posterior/output route, table/figure replication, final BGS truth, or paper
error is certified.
