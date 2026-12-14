# DYN-DEEP-19 Packet: QE Policy Source Trace Slice

Date: 2026-05-19
Operation id: `OP-121`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-QE-POLICY-SOURCE-TRACE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation manually materializes the source trace for the QE feedback coefficients and the lower
bound object. It does not run pydsge, Dynare, or the diagnostic `.mod`. It asks a narrower question:
which source objects must exist before an OBC/QE branch can claim that it represents the BGS policy
mechanism rather than a zero-feedback exogenous-QE diagnostic world?

## Source Witnesses

- YAML QE feedback equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-141`.
- YAML constraint placeholder:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:143-144`.
- YAML lower-bound parameter:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:205`.
- YAML feedback calibration:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:262-263`.
- Iter07-b QE equations and OBC placeholder:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:250-268`.
- Iter07-b parameter list and assignments:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:20-25`,
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:313-316`.

## Trace Slice

| Object | YAML source value or expression | Iter07-b object | Status | Badge implication |
| --- | --- | --- | --- | --- |
| `phi_qeb` | `0.` | absent | `source_present_branch_absent` | nonzero bond-QE feedback worlds cannot be represented |
| `phi_qek` | `0.` | absent | `source_present_branch_absent` | nonzero capital-QE feedback worlds cannot be represented |
| bond feedback coefficient | `phi_qeb/(1-phi_qeb)*(1-rho_qe_b1-rho_qe_b2)/(1-rho)` | omitted from branch equation | `baseline_zero_only` | direct gap feedback muted only under baseline `phi_qeb=0` |
| capital feedback coefficient | `phi_qek/(1-phi_qek)*(1-rho_qe_k1-rho_qe_k2)/(1-rho)` | omitted from branch equation | `baseline_zero_only` | direct gap feedback muted only under baseline `phi_qek=0` |
| `rho_qe_b1` | `rootb1 + rootb2 = 1.50` | `1.5` | `matches_source_formula_under_defaults` | AR(2) persistence slice locally source-consistent |
| `rho_qe_b2` | `-rootb1*rootb2 = -0.5225` | `-0.5` | `diff_rounding_or_placeholder` | branch AR(2) coefficient is not exact source trace |
| `rho_qe_k1` | `rootk1 + rootk2 = 1.50` | `1.5` | `matches_source_formula_under_defaults` | AR(2) persistence slice locally source-consistent |
| `rho_qe_k2` | `-rootk1*rootk2 = -0.5225` | `-0.5` | `diff_rounding_or_placeholder` | branch AR(2) coefficient is not exact source trace |
| `x_bar` | `-(PI/(beta*gamma^(-sig_c))-1)*100 + elb_level = -1.3729014728` | absent | `missing_bound_object` | lower-bound badge blocked |
| OBC constraint | YAML constraint `r = rn`; `x_bar` defines lower-bound object | branch `r = rn` placeholder | `placeholder_only` | no runtime lower-bound semantics tested |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| iter07-b represents nonzero QE feedback worlds | `rejected_current_evidence` |
| iter07-b exogenous QE equations are consistent with the baseline zero-phi direct feedback simplification | `admitted_with_baseline_limit` |
| iter07-b OBC placeholder tests lower-bound runtime semantics | `rejected_current_evidence` |
| exact source-calibrated QE branch | `blocked_by_missing_phi_and_xbar_objects` |

## `.mod` Badge Delta

| Badge | Status after this operation |
| --- | --- |
| QE feedback source trace | `partial_manual_slice_baseline_zero_only` |
| OBC bound object | `fail_missing_x_bar` |
| OBC runtime | `blocked_placeholder_only` |
| nonzero-QE policy world | `not_represented_by_iter07b` |
| implementation-ready `.mod` | `rejected_current_evidence` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
qe_policy_source_trace_slice_materialized_baseline_zero_only_nonzero_worlds_blocked
```

The chapter can now distinguish an exogenous-QE diagnostic branch from an admitted OBC/QE policy
branch.
