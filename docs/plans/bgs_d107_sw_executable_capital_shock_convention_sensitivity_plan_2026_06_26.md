# BGS D107 SW Executable Capital-Shock Convention Sensitivity Plan

Date: 2026-06-26

## Phase Objective

D107 follows:

```text
D106_INVESTMENT_SHOCK_SCALE_DELTA_NOMINATED
```

The objective is to test, package-locally only, whether the closest executable
SW/Pfeifer capital-law convention for the investment-specific shock improves
the D105 residual posterior-mechanics surface.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does removing the paper-form leading `(1+betabar*gamma)` factor from the sticky/flexible capital-law `eps_i` coefficients improve the D105 dual-QE sorted-root residual surface? |
| baseline/comparator | D105 dual-QE sorted-root runtime result on unchanged D75-D model/data/priors. |
| primary criterion | bounded pydsge mechanics diagnostic: finite log probabilities, movement, and improvement in `sig_i` or investment-family smoke R-hat without worsening global max by more than `0.05`. |
| veto diagnostics | setup/projection failure, nonfinite starts, no movement, broad source/model edits, source-truth overclaim, or global residual worsening beyond tolerance. |
| explanatory diagnostics | `sig_i`, `phiss`, `psi`, `rho_u`, `rho_p`, `rho`, `phi_pi`, `rootk1/rootk2`, accepted moves, coordinate/root diagnostics. |
| not concluded | no posterior convergence, no posterior validity, no BGS paper typo, no final BGS truth, no final code/doc gate pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d107_sw_executable_capital_shock_convention_sensitivity_2026_06_26/` |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| dual-QE sorted-root wrapper | D105 verdict | Best current mechanics wrapper; improved `rootk2` without global worsening. | Could hide a different coordinate pathology. | compare watched root diagnostics to D105. | reviewed baseline |
| code-convention variant | SW/Pfeifer executable `.mod` header and capital law | Closest executable SW code uses omitted factor in capital law; residual blocker is investment-shock block. | Could improve numerics while moving away from BGS paper form. | label as sensitivity only; no source-truth claim. | hypothesis |
| 64 walkers x 128 steps | D103-D105 bounded diagnostics | Same smoke scale as previous runtime nodes for fair mechanics comparison. | Too short for posterior claims. | nonclaim boundary and finite/movement gates. | diagnostic only |
| D75-D data/priors/mode | D76/D105 baseline | Keeps all non-tested surfaces fixed. | Existing mode may not be optimal under variant. | mode projection/roundtrip and finite start diagnostics. | baseline |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| treating SW executable convention as BGS truth | PASS WITH CAUTION: D107 is explicitly a sensitivity test, not a correction. |
| broad edit disguised as small delta | PASS: only two package-local YAML terms may change. |
| proxy metric overclaim | PASS: short smoke R-hat is localization/mechanics evidence only. |
| stopping at D107 close | PASS: if a safe next node exists, patch D108 and continue; D107 close is not overall completion. |

Audit verdict:

```text
D107_PLAN_AUDITED_CODE_CONVENTION_SENSITIVITY_ONLY
```

## Close Conditions

```text
D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_IMPROVES_SURFACE
D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_NOT_SUPPORTED
D107_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
