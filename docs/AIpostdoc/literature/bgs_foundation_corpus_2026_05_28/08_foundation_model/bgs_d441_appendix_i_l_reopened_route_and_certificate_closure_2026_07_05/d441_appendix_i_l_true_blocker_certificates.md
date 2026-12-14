# D441 Appendix I--L Route And True-Blocker Certificates

Date: 2026-07-05 HKT

Verdict:

```text
D441_APPENDIX_I_L_NO_NEW_SAME_OBJECT_ROUTE_ALL_LANES_CERTIFIED_UNDER_CURRENT_EVIDENCE
```

D441 reopens Appendices I--L after D440. It does not find a new same-object
route witness. It therefore freezes each lane as either a partial-diagnostic
or true-blocker certificate under the current public/package-local evidence.
This does not prove private author artifacts do not exist and does not prove
that the published appendix results are false.

## Public-Route Freshness

- refreshed public code listing hash: `f251343489195f64455ca26b5ab5249985ae143f3f114949cf6b490ca90c0e20`;
- refreshed public output listing hash: `0f74c8b9c1f03a2b9d2da1ebe4f7c027ecb616202d539401c259562157c5a216`;
- public code file count: `9`;
- public output route status: `404`;
- appendix-named public-code hits: `0`.

The refreshed hashes match the D440 same-day hashes, so D441 does not change
the public-route evidence.

## Official PDF Target Integrity

The official RES appendix PDF supplied by the PI was re-extracted in D441.
It confirms the Appendix I--L object numbering used below: Tables I.2--I.3
and Figures I.9--I.10; Tables J.4--J.5 and Figures J.11--J.12; Tables
K.6--K.7 and Figures K.13--K.15; Table L.8 and Figures L.16--L.17.

## Appendix I

Certificate status: `true_blocked_under_current_public_package_evidence`.

Published appendix claim: Endogenous QE robustness: Tables I.2--I.3 report posterior estimates for the endogenous-QE model, Figure I.9 reports no-QE counterfactual simulations for that model, and Figure I.10 reports historical decomposition of endogenous asset purchases.

Same-object target: Endogenous-QE model with estimated phi_qeb and phi_qek, matching posterior/mode or draw object, same-variant parameter-table route, no-QE counterfactual route, and endogenous-asset-purchase decomposition route.

Official PDF terms present: `{'Table I.2': True, 'Table I.3': True, 'Figure I.9': True, 'Figure I.10': True}`.

Latest lane authority: D434 appendix_i_sigqek_source_surface_tension.

Package-local reconstruction: Finite endogenous-QE reconstruction with source-root projection, source table-anchor replay, and D433/D434 bounded QE-shock-scale profiles.

Exact blocker: No same-variant posterior/draw/output route is recovered, and the package-local likelihood profile for sig_qe_k keeps rising beyond the official Table I.3 95 percent endpoint: 0.162 gives lprob -633.3648, while 0.190 gives -623.4901.

What would overturn this certificate: A same-variant endogenous-QE posterior/output object or official extraction route explaining why the printed sig_qe_k interval should bind despite the package-local profile.

Inspected package-local witness families:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d389_appendix_i_l_same_object_route_consolidation_2026_07_03`: files=10, route_matrices=1, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d430_appendix_i_l_same_object_closure_2026_07_05`: files=12, route_matrices=0, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d432_appendix_i_source_table_anchor_closure_2026_07_05`: files=11, route_matrices=1, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d433_appendix_i_qe_anchor_directed_refinement_2026_07_05`: files=16, route_matrices=1, phase_results=1, local_outputs=2.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05`: files=13, route_matrices=1, phase_results=1, local_outputs=2.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d435_appendix_i_l_supervised_same_object_reconstruction_2026_07_05`: files=16, route_matrices=1, phase_results=2, local_outputs=0.

Nonclaims: no same-object replication, no publication-grade posterior
convergence, no paper-error accusation, no absence-of-private-artifacts
claim, and no whole-BGS completion claim.

## Appendix J

Certificate status: `partial_diagnostic_true_blocked_pending_posterior_output_and_endpoint_authority`.

Published appendix claim: Pre-crisis sample robustness: Figures J.11--J.12 report impulse responses from the pre-crisis model, and Tables J.4--J.5 report posterior estimates for the 1983:I--2008:II sample.

Same-object target: Pre-crisis no-balance-sheet-observable model, authoritative endpoint/sample contract, matching same-endpoint posterior/draw object, Tables J.4--J.5 route, and Figures J.11--J.12 IRF route.

Official PDF terms present: `{'Table J.4': True, 'Table J.5': True, 'Figure J.11': True, 'Figure J.12': True}`.

Latest lane authority: D439 appendix_j_interval_profile_partial.

Package-local reconstruction: Strict pre-crisis package-local endpoints for 1983Q1--2008Q2 and 1983Q1--2008Q3, official table-mode replay, and official-interval profile repair.

Exact blocker: No same-endpoint posterior/draw/table/figure route is recovered. The 1983Q1--2008Q3 prose endpoint is only a covariance-frontier nominee with proposal gain about 0.421; the 1983Q1--2008Q2 table-label endpoint remains locally partial with proposal gain about 1.192.

What would overturn this certificate: An official endpoint decision plus same-endpoint posterior/draw and extraction route for Tables J.4--J.5 and Figures J.11--J.12.

Inspected package-local witness families:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d430_appendix_i_l_same_object_closure_2026_07_05`: files=12, route_matrices=0, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d431_appendix_j_mode_readiness_closure_2026_07_05`: files=11, route_matrices=1, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d435_appendix_i_l_supervised_same_object_reconstruction_2026_07_05`: files=16, route_matrices=1, phase_results=2, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d436_appendix_j_rhog_source_boundary_2026_07_05`: files=14, route_matrices=1, phase_results=1, local_outputs=4.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d436_appendix_j_rhog_source_boundary_profile_2026_07_05`: files=13, route_matrices=1, phase_results=1, local_outputs=2.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d437_appendix_j_official_anchor_covariance_preflight_2026_07_05`: files=13, route_matrices=1, phase_results=1, local_outputs=2.

Nonclaims: no same-object replication, no publication-grade posterior
convergence, no paper-error accusation, no absence-of-private-artifacts
claim, and no whole-BGS completion claim.

## Appendix K

Certificate status: `true_blocked_geometry_nonidentification_under_current_evidence`.

Published appendix claim: Extended-sample robustness: Tables K.6--K.7 report posterior estimates for 1983:I--2019:IV, Figure K.13 reports extended-sample no-QE counterfactuals, and Figures K.14--K.15 report QE-shock IRFs.

Same-object target: Extended-sample 1983Q1--2019Q4 benchmark model, matching posterior or accepted ridge-aware posterior-functional object, and same-variant table/counterfactual/IRF extraction route.

Official PDF terms present: `{'Table K.6': True, 'Table K.7': True, 'Figure K.13': True, 'Figure K.14': True, 'Figure K.15': True}`.

Latest lane authority: D377 source-supported geometry blocker certificate.

Package-local reconstruction: Runnable extended-sample mechanics object with source-contract audit, full-54 mechanics, coordinate/support profiles, and ridge-aware posterior diagnostics.

Exact blocker: The source-contract audit found no missing YAML/observable/data/prior repair that would turn Appendix K into a clean posterior object. The best source-guarded transformed-coordinate gain is about 0.070 log posterior units, below the 0.5 promotion threshold, leaving ridge-like weak identification rather than a mode-centered table/figure replication.

What would overturn this certificate: A same-object extended-sample posterior/output object, or a reviewed ridge-aware posterior-functional protocol tied to the published Appendix K tables and figures.

Inspected package-local witness families:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d377_appendix_k_blocker_certificate_integration_2026_07_03`: files=5, route_matrices=0, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d430_appendix_i_l_same_object_closure_2026_07_05`: files=12, route_matrices=0, phase_results=1, local_outputs=0.

Nonclaims: no same-object replication, no publication-grade posterior
convergence, no paper-error accusation, no absence-of-private-artifacts
claim, and no whole-BGS completion claim.

## Appendix L

Certificate status: `true_blocked_public_contract_omission_under_current_evidence`.

Published appendix claim: Borrowing-household robustness: Appendix L.1 states the model, Table L.8 reports posterior estimates, and Figures L.16--L.17 repeat the no-QE counterfactual analysis for the borrowing- and lending-household model.

Same-object target: Borrowing-household/private-loan model with chi and private-loan premium, borrower-model posterior/draw object, Table L.8 route, and Figures L.16--L.17 no-QE counterfactual routes.

Official PDF terms present: `{'Table L.8': True, 'Figure L.16': True, 'Figure L.17': True}`.

Latest lane authority: D419 Appendix L public contract omission blocker.

Package-local reconstruction: Finite borrowing-household approximation with bounded private-loan scale and debt-stabilizer sensitivity tests.

Exact blocker: The public source leaves four contracts underclosed: private-loan stock or balance-sheet scale, patient/borrower aggregation for consumption and labor observables, borrower-debt stabilizer calibration, and BAA/private-loan measurement/covariance route. D419 still has no repair candidate; the best profile gain remains about 26.33, above the 9.48 repair threshold.

What would overturn this certificate: Author/source evidence pinning down the four contracts plus a finite posterior/output route for Table L.8 and Figures L.16--L.17.

Inspected package-local witness families:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04`: files=24, route_matrices=0, phase_results=1, local_outputs=0.
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d430_appendix_i_l_same_object_closure_2026_07_05`: files=12, route_matrices=0, phase_results=1, local_outputs=0.

Nonclaims: no same-object replication, no publication-grade posterior
convergence, no paper-error accusation, no absence-of-private-artifacts
claim, and no whole-BGS completion claim.
