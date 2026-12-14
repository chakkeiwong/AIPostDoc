# DYN-DEEP-20 Packet: OBC Parameter Presence Badge

Date: 2026-05-19
Operation id: `OP-122`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-OBC-PARAMETER-PRESENCE-BADGE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation turns the OBC/QE source trace into a parameter-presence badge. The question is not
whether the branch parses or has matching equation count. The question is whether the candidate
contains the objects needed to represent the source OBC/QE mechanism as a diagnostic hypothesis
world.

## Presence Audit

| Required object | Source role | Iter07-b status | Badge consequence |
| --- | --- | --- | --- |
| `x_bar` | lower-bound threshold from YAML parafunc | absent from parameter declaration and assignments | `fail_bound_object` |
| `phi_qeb` | bond-QE feedback coefficient source | absent | `blocked_nonzero_bond_feedback_world` |
| `phi_qek` | capital-QE feedback coefficient source | absent | `blocked_nonzero_capital_feedback_world` |
| `r-rn` gap object | downstream QE feedback driver in nonzero worlds | removed by branch placeholder `r = rn` | `baseline_only_placeholder` |
| inequality/regime metadata | lower-bound regime typing | absent | `fail_runtime_semantics` |
| downstream gap users | `eps_qe_b_GDP`, `eps_qe_k_GDP` in source equations | branch equations omit direct gap feedback terms | `blocked_nonzero_world_trace` |

## Evidence

- Iter07-b parameter declaration ends without `x_bar`, `phi_qeb`, or `phi_qek`:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:20-25`.
- Iter07-b QE laws are pure AR(2) exogenous laws:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:250-254`.
- Iter07-b OBC row is explicitly a placeholder:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:256-268`.
- YAML source keeps feedback expressions and lower-bound object:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-145`,
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:205`.

## Badge Decision

| Badge | Verdict | Reason |
| --- | --- | --- |
| parse/count/timing | `not_reaudited_here` | prior branch diagnostics already cover these diagnostic badges |
| OBC source-object presence | `fail` | `x_bar`, feedback coefficients, and regime metadata are missing |
| baseline zero-phi simplification | `pass_with_limit` | source calibration sets `phi_qeb=phi_qek=0`, muting direct feedback under baseline only |
| nonzero-QE feedback world | `blocked` | branch cannot represent nonzero direct gap feedback |
| OBC runtime promotion | `fail_or_blocked` | no inequalities, runtime trace, or typed regime inspection |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| OBC placeholder is enough for a diagnostic lower-bound candidate | `rejected` |
| baseline zero-phi AR(2) QE branch is an allowed limited diagnostic world | `admitted_with_limit` |
| parameter-presence badge is required before OBC runtime badge | `admitted` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
obc_parameter_presence_badge_materialized_iter07b_fails_runtime_source_objects
```

The `.mod` portfolio now has a concrete OBC badge reason for why iter07-b remains diagnostic only.
