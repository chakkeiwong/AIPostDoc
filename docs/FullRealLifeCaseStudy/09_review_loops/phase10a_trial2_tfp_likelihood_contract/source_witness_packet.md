# Phase 10a Trial-2 TFP/Likelihood Readiness Contract Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Iteration: Phase 10a Trial-2 substantive iteration 8 of 10

## Purpose

This packet records the evidence for a state-space, likelihood, and TFP readiness contract. The
purpose is to turn "likelihood/TFP blocked" into explicit gates and assumption nodes, not to claim
that a production filter or TensorFlow Probability implementation exists.

## Witness Table

| ID | Path | Content | Use |
| --- | --- | --- | --- |
| `W-P7` | `docs/plans/dynaremcp_bgs_real_test_phase_7_state_space_likelihood_readiness_2026-05-14.md` | Phase 7 readiness governance | gate definitions |
| `W-P8` | `docs/plans/dynaremcp_bgs_real_test_phase_8_tfp_porting_plan_2026-05-14.md` | Phase 8 TFP porting governance | contract-only behavior |
| `W-TFP-DOSSIER` | `docs/FullRealLifeCaseStudy/03_research_dossiers/tfp_likelihood_readiness/chapter_dossier.tex` | earlier blocked TFP/readiness dossier | unmet requirements |
| `W-TFP-HYP` | `docs/FullRealLifeCaseStudy/03_research_dossiers/tfp_likelihood_readiness/hypothesis_tree.md` | candidate worlds and blocked state | hypothesis evidence |
| `W-TFP-DERIV` | `docs/FullRealLifeCaseStudy/03_research_dossiers/tfp_likelihood_readiness/derivation_report.md` | derivation targets and blocked proof obligations | proof debt |
| `W-TFP-ADMIT` | `docs/FullRealLifeCaseStudy/03_research_dossiers/tfp_likelihood_readiness/admission_decision.md` | veto of TFP readiness claim | promotion limit |
| `W-DATA` | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/chapter_package_candidate.md` | accepted final-data/static-script/partial-measurement subclaims | data input boundary |
| `W-DYN` | `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/chapter_package_candidate.md` | diagnostic `.mod` portfolio | model-branch boundary |

## Current Evidence State

Admitted:

- final CSV witness facts;
- static script semantics;
- partial YAML/final-CSV measurement map;
- branch-conditioned model atlas;
- diagnostic Dynare candidate portfolio.

Not admitted:

- closed reconstructed model;
- solved state transition system;
- ordered state vector;
- observation matrix or measurement function;
- measurement covariance or zero-error policy;
- missingness and row-drop policy for production data;
- reference filter or likelihood target;
- posterior/HMC parity;
- TFP scaffold readiness.

## Promotion Limits

This packet supports a contract/readiness chapter. It does not support:

- running or claiming a production likelihood/filter;
- generating production TFP code;
- posterior/HMC tuning;
- treating final CSV or diagnostic `.mod` files as enough for estimation.

