# DYN-DEEP-07 Packet: Parafunc Materializer Acceptance Table

Date: 2026-05-19
Operation id: `OP-051`
Primary node: `DYN-DEEP-01`
Selected node: `TOOL-PARAFUNC-MATERIALIZER-ACCEPTANCE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation converts the YAML `parafunc` dependency graph into an acceptance table for a future
materializer. It does not create a `.mod` file. It defines the minimum machine-readable evidence
needed before a source-calibrated diagnostic branch can be generated honestly.

## Source Witnesses

- YAML `parafunc` block:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:160-218`.
- YAML parameters:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:220-295`.
- Full mismatch ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md`.
- Steady-vector promotion gate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_06_steady_vector_promotion_gate_packet.md`.

## Acceptance Table

| Layer | Objects | Required materializer evidence | Current status |
| --- | --- | --- | --- |
| direct parameters | calibrated and estimated parameters | source value, prior/calibration source, branch assignment | source values exist; branch mismatch ledger exists |
| growth/monetary | `gamma`, `beta`, `betabar`, `R`, `RB`, `RK` | topological order and numeric value trace | formulas known; no emitted trace artifact |
| real steady objects | `W`, `k_1`, `K_Y`, `C_Y`, `I_Y`, `kappa`, `kappa_w` | dependency chain and side-condition flags | formulas known; no branch-safe emitter |
| banking steady objects | `N_Y`, `D_Y`, `N_N`, `omega`, `OM`, `LAMB_K`, `MU`, `NU_CBL` | formula, dependencies, source-calibrated value, hypothesis-world tag | formulas known; mismatch ledger shows branch placeholders |
| OBC/QE objects | `x_bar`, `rho_qe_*` | bound convention and OBC regime claim limit | formulas known; runtime semantics blocked |
| derived levels | `Y`, `C`, `N`, `B`, `K`, `BB`, `KB`, `BH`, `KH` | level/deviation convention and steady-level role | formulas known; steady-vector link absent |

## Promotion Rule

A materializer output is acceptable only if every emitted object has:

```text
name,
source_formula_or_literal,
ordered_dependencies,
source_value,
candidate_branch_value,
relative_error_or_exact_match,
hypothesis_world,
badge_implication,
claim_limit.
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| parafunc materializer can be a black-box substitution script | `rejected` |
| minimum materializer evidence table | `specified` |
| source-calibrated `.mod` can be generated now | `still_blocked` |
| next safe `.mod` artifact | `materializer_trace_or_no_mod_certificate` |

## Tool-Design Requirement

Owner MCP: `DynareMCP`.

Acceptance test: on the BGS YAML, emit the table above and fail if any object used by a branch lacks
ordered dependencies or a source-value trace.

