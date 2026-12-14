# D371 Phase Result: Appendix K Same-Start Scale/Geometry Classifier

Date: 2026-07-03 HKT

Verdict: `D371_APPENDIX_K_GEOMETRY_CLASSIFIER_ROUTE_READY`

D371 compared the D368 all-at-once sampler and D370 block sampler after both started from the same D361 Appendix K point. It is a routing diagnostic, not a posterior-convergence run.

## Route Decision

- Route: `ridge_nonidentification_candidate`
- Status: `source_model_identification_audit_next`
- Evidence: d368_pass=8/54; d370_pass=1/54; persistent=41; local_window=1; regression=7; improvement=1; d370_acceptance=[0.801,0.824]; d370_best_gain=0.0611655; root_flags=0; boundary_flags=0; broad_family=8
- Next action: Patch D372 source/model identification audit and report-level posterior-geometry blocker rather than blind longer chains.

## Family Summary

- `financial_cbl_boundary`: D368 pass `1/4`, D370 pass `0/4`, persistent separation `3`, local/window `0`, worst D370 `theta` = `3.2316020298121693`
- `measurement_or_steady_state`: D368 pass `0/6`, D370 pass `0/6`, persistent separation `5`, local/window `0`, worst D370 `tpr_beta` = `3.7958277185181486`
- `nominal_real_rigidity`: D368 pass `0/9`, D370 pass `0/9`, persistent separation `8`, local/window `0`, worst D370 `psi` = `4.176445682410289`
- `other`: D368 pass `0/3`, D370 pass `0/3`, persistent separation `3`, local/window `0`, worst D370 `mu_w` = `3.319064734518925`
- `persistence`: D368 pass `2/11`, D370 pass `1/11`, persistent separation `7`, local/window `0`, worst D370 `rho_gz` = `2.660221811528414`
- `policy_or_spread_rule`: D368 pass `0/4`, D370 pass `0/4`, persistent separation `3`, local/window `0`, worst D370 `phi_pi` = `2.000758730617703`
- `qe_root_pair`: D368 pass `0/4`, D370 pass `0/4`, persistent separation `4`, local/window `0`, worst D370 `rootb2` = `2.8537420067374497`
- `shock_scale`: D368 pass `5/13`, D370 pass `0/13`, persistent separation `8`, local/window `1`, worst D370 `sig_r` = `3.094200208875188`

## Worst D370 Parameters

- `psi` (nominal_real_rigidity): D368 R-hat `2.5649381635885837`, D370 R-hat `4.176445682410289`, hint `persistent_chain_separation`
- `i_p` (nominal_real_rigidity): D368 R-hat `2.250631114327522`, D370 R-hat `4.056208962873176`, hint `persistent_chain_separation`
- `tpr_beta` (measurement_or_steady_state): D368 R-hat `2.1525791928699456`, D370 R-hat `3.7958277185181486`, hint `persistent_chain_separation`
- `mean_l` (measurement_or_steady_state): D368 R-hat `3.02793227997958`, D370 R-hat `3.4034563509633977`, hint `persistent_chain_separation`
- `mu_w` (other): D368 R-hat `2.5994763693108958`, D370 R-hat `3.319064734518925`, hint `persistent_chain_separation`
- `theta` (financial_cbl_boundary): D368 R-hat `1.7735262209492564`, D370 R-hat `3.2316020298121693`, hint `persistent_chain_separation`
- `sig_r` (shock_scale): D368 R-hat `2.0799133948306308`, D370 R-hat `3.094200208875188`, hint `persistent_chain_separation`
- `zeta_p` (nominal_real_rigidity): D368 R-hat `2.063894977229611`, D370 R-hat `3.0624859516434504`, hint `persistent_chain_separation`
- `rootb2` (qe_root_pair): D368 R-hat `3.118560991232801`, D370 R-hat `2.8537420067374497`, hint `persistent_chain_separation`
- `pac` (financial_cbl_boundary): D368 R-hat `1.7031805662641597`, D370 R-hat `2.745273240596164`, hint `persistent_chain_separation`
- `rho_gz` (persistence): D368 R-hat `4.718949320371402`, D370 R-hat `2.660221811528414`, hint `persistent_chain_separation`
- `mu_p` (other): D368 R-hat `2.0376110899721382`, D370 R-hat `2.649077810507007`, hint `persistent_chain_separation`

## Nonclaims

D371 does not certify posterior convergence, Appendix K replication, Dynare agreement, final BGS truth, paper-error proof, or committee readiness. It only selects the next debugging branch.
