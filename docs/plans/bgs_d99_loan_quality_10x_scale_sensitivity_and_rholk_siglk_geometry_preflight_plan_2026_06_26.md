# BGS D99 Loan-Quality 10x Scale Sensitivity And Rho-LK/Sig-LK Geometry Preflight Plan

Date: 2026-06-26

## Phase Objective

D99 follows:

```text
D98_LOAN_QUALITY_SCALE_REPAIR_NODE_NOMINATED
```

The objective is to test, in package-local copies only, whether the source
`lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` scale contract is a plausible driver of
the `rho_lk`/`sig_lk` geometry seen in D94.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Does a narrow package-local scale sensitivity for the loan-quality process materially change finite log-probability geometry and short transformed-DIME smoke behavior around `rho_lk`/`sig_lk`? |
| baseline/comparator | D94/D98 source-preserved D75-D restricted pydsge surface with `10*e_lk`. |
| primary criterion | Compare source `10*e_lk` against a package-local `1*e_lk` process variant and, if feasible, a rescaled `sig_lk` diagnostic by deterministic setup/logprob grids plus bounded transformed-DIME smoke diagnostics. |
| veto diagnostics | pydsge setup fails, projected mode is nonfinite for all variants, local YAML edit changes anything outside the declared scale row, or runtime artifacts cannot be tied to D98 evidence. |
| explanatory diagnostics | R-hat smoke changes, accepted moves, log-probability grid shape, effective scale ratios, and watched-parameter ranges. |
| not concluded | no source truth claim, no final BGS model, no posterior convergence, no posterior validity, no pydsge-Dynare equivalence, no shock/counterfactual readiness. |
| artifact | D99 package with variant YAML copies, deterministic grid TSV, bounded smoke diagnostics, result JSON, phase close record, and next-node ledger. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D99 compares directly to the D94/D98 source-preserved D75-D surface. |
| proxy promoted | PASS: short DIME and deterministic grids can nominate or reject scale repair only; they cannot certify posterior validity. |
| source overreach | PASS: `1*e_lk` is a package-local sensitivity, not a paper correction. |
| hidden broad edit | PASS: D99 must diff or record the exact YAML row change. |
| blind runtime | PASS: deterministic setup/logprob grids run before any bounded DIME smoke. |
| terminal bookkeeping bug | PASS: D99 closure is phase closure only unless final code/doc gates pass, which this plan does not target. |

Audit verdict:

```text
D99_PLAN_AUDITED_SCALE_SENSITIVITY_ONLY
```

## Allowed

- Package-local YAML/data/mode copies.
- Package-local scale variants changing only the declared loan-quality shock
  scale row or explicitly labeled diagnostic `sig_lk` value/projection.
- Bounded pydsge setup/logprob grids.
- Bounded transformed-DIME smoke diagnostics if preflight gates pass.
- Result JSON, node cards, close record, and master-plan update.

## Forbidden

- Source YAML/data/model edits.
- Final BGS truth claims.
- Posterior convergence or validity claims from short diagnostics.
- Shock extraction or counterfactuals.
- Treating D99 phase closure as overall project completion.

## Close Conditions

```text
D99_LOAN_QUALITY_SCALE_SENSITIVITY_REPAIR_SUPPORTED_FOR_FOLLOWUP
D99_LOAN_QUALITY_SCALE_SENSITIVITY_NOT_SUPPORTED_MOVE_TO_QE_ROOT_NODE
D99_LOAN_QUALITY_SCALE_SENSITIVITY_BLOCKED_WITH_EXACT_REASON
```
