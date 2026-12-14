# D372 Phase Result: Appendix K Source/Model Identification Replay

Date: 2026-07-03 HKT

Verdict: `D372_APPENDIX_K_REPLAY_PROFILE_ROUTE_READY`

D372 replayed representative D368/D370 states and profiled selected D371 blocker parameters around the D361 Appendix K candidate. It is a bounded diagnostic, not a posterior run.

## Route Decision

- Route: `ridge_supported_source_model_audit_next`
- Status: `ridge_supported_report_and_source_audit_next`
- Evidence: finite_states=24/24; best_state_gain=-6.33755; median_state_gain=-16.6382; near_comparable_states=0; profile_flat=13; profile_better=0; profile_sharp=5; families_with_comparable_states=0
- Next action: Patch D373 source/model identification report insert and, if needed, a focused source-anchor repair node.

## Best Replayed States

- `D370` seed `37001` `high_lprob`: gain `-6.337549095000099`, likelihood gain `-4.074471305363886`, largest family move `shock_scale`
- `D370` seed `37004` `high_lprob`: gain `-7.120724406005138`, likelihood gain `-5.406124602151976`, largest family move `shock_scale`
- `D370` seed `37003` `high_lprob`: gain `-8.01413866729979`, likelihood gain `-8.49136376721549`, largest family move `financial_cbl_boundary`
- `D368` seed `36804` `high_lprob`: gain `-8.83143031991267`, likelihood gain `-0.33268571104281364`, largest family move `financial_cbl_boundary`
- `D368` seed `36801` `high_lprob`: gain `-9.983253730415072`, likelihood gain `-6.83048544363146`, largest family move `nominal_real_rigidity`
- `D368` seed `36802` `high_lprob`: gain `-10.034003343781933`, likelihood gain `-9.7401957609884`, largest family move `nominal_real_rigidity`
- `D370` seed `37002` `high_lprob`: gain `-10.493846027773543`, likelihood gain `-9.272352456707267`, largest family move `financial_cbl_boundary`
- `D368` seed `36803` `high_lprob`: gain `-13.981889752137477`, likelihood gain `-6.374569244231111`, largest family move `financial_cbl_boundary`

## Profile Summary

- `tpr_beta`: class `locally_flat_or_comparable`, max gain `-0.00012607091275640414`, comparable points `6`
- `mean_l`: class `locally_flat_or_comparable`, max gain `-0.00030982996065631596`, comparable points `6`
- `i_p`: class `locally_flat_or_comparable`, max gain `-0.01230884173855884`, comparable points `6`
- `rootb2`: class `nonfinite_profile`, max gain `nan`, comparable points `0`
- `rootk2`: class `nonfinite_profile`, max gain `nan`, comparable points `0`
- `rootb1`: class `nonfinite_profile`, max gain `nan`, comparable points `0`
- `LEV`: class `locally_flat_or_comparable`, max gain `-0.036949429569858694`, comparable points `5`
- `rootk1`: class `nonfinite_profile`, max gain `nan`, comparable points `0`
- `sig_l`: class `locally_flat_or_comparable`, max gain `0.09413288199721137`, comparable points `6`
- `lamb_cbl`: class `locally_flat_or_comparable`, max gain `0.029007941467057208`, comparable points `6`
- `rho_gz`: class `locally_flat_or_comparable`, max gain `-0.013249160926875447`, comparable points `6`
- `mean_Pi`: class `locally_flat_or_comparable`, max gain `-0.050961950777946186`, comparable points `4`

## Nonclaims

D372 does not certify posterior convergence, Appendix K replication, Dynare agreement, final BGS truth, paper-error proof, or committee readiness. Replayed states are diagnostic states, not posterior samples.
