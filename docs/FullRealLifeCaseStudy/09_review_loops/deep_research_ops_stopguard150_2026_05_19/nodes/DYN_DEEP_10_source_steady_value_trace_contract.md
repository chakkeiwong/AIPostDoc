# DYN-DEEP-10 Packet: Source Steady-Value Trace Contract

Date: 2026-05-19
Operation id: `OP-067`
Primary node: `DYN-DEEP-01`
Selected node: `CH-DYN-STEADY-VECTOR-VALUE-TRACE-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation materializes a contract for the next honest steady-vector artifact. It does not
claim an admitted steady vector. It assigns branch variables and gate-critical parameters to value
trace classes: source-calibrated level, zero-deviation convention, regime-dependent zero, or blocked
because the source formula/normalization is missing.

## Source Witnesses

- Steady-vector promotion gate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_06_steady_vector_promotion_gate_packet.md`.
- Variable role classification:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/DYN_DEEP_08_steady_vector_variable_role_classification.md`.
- YAML `parafunc` and branch parameter comparison:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md`.
- Branch `.mod` `initval` block:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod:353-390`.

## Value Trace Classes

| Class | Examples | Current status | Promotion implication |
| --- | --- | --- | --- |
| source-calibrated parameter/level | `gamma`, `R`, `RB`, `RK`, `QB`, `K_Y`, `C_Y`, `KH`, `BH`, `LAMB_K`, `MU`, `OM` | formulas and source values exist in ledgers, but no emitted branch assignment trace | required before source-calibrated residual badge |
| zero-deviation convention | `c`, `y`, `i`, `Pi`, `w`, `mc`, `k`, `l`, `q`, `rk`, `rb`, `rd` | plausible under log-deviation branch convention | must be tied to source formula and equation normalization |
| helper zero-deviation convention | `dy`, `dc`, `di`, `dw`, `excess_return_k`, `excess_return_b`, `lev` | depends on helper definitions and balanced-growth convention | cannot be assumed if helper equations are missing |
| flexible-side zero convention | `yf`, `cf`, `i_f`, `kf`, `wf`, `rrf`, `qf`, `rkf` | requires flexible equilibrium normalization | blocks full steady-vector acceptance if not declared separately |
| regime-dependent zero | `r`, `rn`, `cbl`, `eps_qe_b_GDP`, `eps_qe_k_GDP` | depends on OBC/QE regime and baseline `phi_qe` world | blocks OBC runtime and constrained steady badge |
| shock/process zero | `eps_p`, `eps_w`, `eps_i`, `eps_r`, `z`, `g`, `u`, `lamb_k` | zero mean is plausible for stationary shocks but must cite process equations | diagnostic only until shock means and observables are declared |

## Contract Schema

Each emitted row must include:

```text
symbol,
role_class,
source_formula_or_equation,
source_value_or_zero_convention,
branch_value,
match_status,
regime_or_normalization_assumption,
badge_implication,
claim_limit
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| existing zero `initval` block is an admitted steady vector | `rejected` |
| source steady-value trace contract | `specified` |
| source-calibrated steady vector | `blocked_pending_emitted_trace` |
| deterministic/determinacy tests can be run before trace | `rejected_for_this_governance` |

## Chapter Readiness Delta

Dynare readiness improves to:

```text
steady_value_trace_contract_specified_source_vector_still_absent
```

The diagnostic `.mod` portfolio now has a concrete next artifact: an emitted trace, not another
placeholder branch or a residual smoke rerun.
