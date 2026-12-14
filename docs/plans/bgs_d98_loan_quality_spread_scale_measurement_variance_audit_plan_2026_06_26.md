# BGS D98 Loan-Quality Spread Scale And Measurement Variance Audit Plan

Date: 2026-06-26

## Phase Objective

D98 follows D97:

```text
D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_REPAIR_NODE_NOMINATED
```

D98 targets the strongest immediate repair node: the loan-quality/GZSpread ridge
involving `rho_lk`, `sig_lk`, `lamb_k`, `10*e_lk`, fixed `mean_spread`, and
the GZSpread measurement equation/variance.

D98 is deterministic and read-only unless a later explicitly justified package-
local variant is created.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the `rho_lk`/`sig_lk` posterior ridge plausibly caused by a scale or measurement-contract mismatch in the loan-quality/GZSpread channel? |
| baseline/comparator | D97-HYP-01 plus D94/D96 offender evidence. |
| primary pass criterion | Extract and compare source YAML, D90 Dynare bridge, D74/D90 measurement variance, D76 pydsge filter covariance, and D94 posterior ranges for `rho_lk`, `sig_lk`, `lamb_k`, `e_lk`, `GZSpread`, and `mean_spread`; nominate a repair or no-repair conclusion. |
| diagnostics that can veto | missing bridge/source artifacts, inability to locate GZSpread variance, unresolved `lamb_k` or `e_lk` scaling, or repair recommendation without source evidence. |
| not concluded | no posterior convergence, no source edit, no final BGS truth. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D98 targets D97-HYP-01, the strongest financial blocker pair. |
| proxy promoted | PASS: scale diagnostics nominate repair only. |
| blind runtime | PASS: deterministic audit first. |
| source overreach | PASS: no source edit in this phase. |

Audit verdict:

```text
D98_PLAN_AUDITED_LOAN_QUALITY_SPREAD_SCALE_ONLY
```

## Close Conditions

```text
D98_LOAN_QUALITY_SCALE_REPAIR_NODE_NOMINATED
D98_LOAN_QUALITY_SCALE_NO_REPAIR_FOUND_POSTERIOR_LIMITATION_RECORDED
D98_LOAN_QUALITY_SCALE_AUDIT_BLOCKED_WITH_EXACT_REASON
```
