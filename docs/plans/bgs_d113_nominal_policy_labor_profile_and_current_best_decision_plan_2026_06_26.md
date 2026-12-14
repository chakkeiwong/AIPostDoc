# BGS D113 Nominal-Policy/Labor Profile And Current-Best Decision Plan

Date: 2026-06-26

## Phase Objective

D113 follows:

```text
D112_MEAN_L_ACTIVE_VALUE_SOURCE_REQUIRED_NO_FREEZE
```

The objective is to continue after the premature D112 phase stop by working
backward from the final code/doc gates. Since a blind `mean_l=0` labor
measurement freeze is rejected, D113 asks whether the remaining top D110
residual dimensions (`rho_r`, `rho_p`, `rho`, `phi_pi`, `sig_l`) contain a
small source/code-backed scalar repair node. If not, D113 must nominate a
current-best restricted candidate report rather than pretending the model is
final.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do the remaining nominal-policy, price-markup, and labor-preference residuals have a source/code-backed scalar repair candidate after D112 rejected `mean_l=0`? |
| baseline/comparator | D110 current-best package-local pydsge mechanics candidate with D107 capital-shock convention, D105 dual-QE sorted-root handling, and D76 projected mode. |
| primary criterion | Deterministic pydsge log-kernel profiles for `rho_r`, `rho_p`, `rho`, `phi_pi`, and `sig_l`, compared against mode value and source/prior anchors. |
| veto diagnostics | setup failure, missing D112 result, nonfinite baseline, source/model/data edits, or treating a one-dimensional profile as posterior/convergence evidence. |
| explanatory diagnostics | D110 smoke residual ranks, BGS YAML/source anchors, SW/Pfeifer `.mod` anchors, prior/source anchor values, profile deltas, and current-best code artifact paths. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source YAML/data/model edit, no shock/counterfactual readiness, no final code/doc gate pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d113_nominal_policy_labor_profile_and_current_best_decision_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D113 inherits D110/D112 local inputs and checks D112 verdict before running. |
| proxy promotion | PASS: profile deltas can nominate or reject a scalar repair only; smoke R-hat is diagnostic only. |
| stale `mean_l` branch | PASS: D112 rejected `mean_l=0`; D113 does not freeze it. |
| blind runtime branching | PASS: no sampler runtime is authorized in D113. |
| source ambiguity treated as model truth | PASS: BGS/SW/Pfeifer anchors are recorded as evidence, not final truth. |
| controller premature stop | PASS: close record must name the next frontier and must not call phase close overall completion. |

Audit verdict:

```text
D113_PLAN_AUDITED_DETERMINISTIC_PROFILE_ONLY
```

## Allowed

- package-local copies and scripts;
- deterministic pydsge setup/log-kernel/profile diagnostics;
- source/code inspection;
- current-best code/report path consolidation;
- explicit blocker table.

## Forbidden

- source YAML/data/model edits;
- unbounded posterior/MCMC;
- final BGS truth claims;
- shock extraction or counterfactuals;
- treating the D113 phase result as overall project completion.

## Close Conditions

```text
D113_SCALAR_REPAIR_NODE_NOMINATED
D113_NO_SINGLE_SCALAR_REPAIR_CURRENT_BEST_REPORT_GATE
D113_BLOCKED_SETUP_OR_NONFINITE_BASELINE
```

Any close condition is a phase close only.
