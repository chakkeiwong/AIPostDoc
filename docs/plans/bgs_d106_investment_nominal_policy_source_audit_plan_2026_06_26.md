# BGS D106 Investment/Nominal-Policy Source Audit And Runtime Delta Plan

Date: 2026-06-26

## Phase Objective

D106 follows:

```text
D105_DUAL_QE_SORTED_ROOT_IMPROVES_SURFACE
```

The objective is to inspect the residual investment/nominal-policy blocker
family after D105, especially `sig_i`, `phiss`, `psi`, `rho_u`, `rho_p`, `rho`,
and `phi_pi`, and decide whether a small source-backed runtime delta exists.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the remaining investment/nominal-policy residual block caused by a source/code/known-answer delta we can legitimately test, or is it a residual posterior-geometry blocker to report? |
| baseline/comparator | D105 dual-QE sorted-root runtime result; D94 longer transformed-DIME baseline; source YAML/Dynare bridge; closest available SW/GK/BGS foundation notes or code anchors in the local corpus. |
| primary criterion | source-grounded blocker table plus a next-node decision: a small runtime delta with source/code rationale, or an honest no-repair residual blocker. |
| veto diagnostics | missing source anchors, treating short-chain R-hat as posterior truth, proposing a broad prior/model edit without known-answer delta, or ignoring the run-size mismatch between D94 and D105. |
| explanatory diagnostics | D94-D105 movement, mode/prior/calibration position, equation/observable anchors, closest-known-answer analogue, and whether the issue is investment shock scale, policy/nominal coupling, or sampler geometry. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source/model edit. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d106_investment_nominal_policy_source_audit_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| over-reading `sig_i` from a shorter D105 run | PASS WITH CAUTION: D106 records D94/D105 run-size mismatch and treats R-hat as localization only. |
| broad prior/model redesign | PASS: forbidden unless a closest-known-answer source/code delta nominates it. |
| ignoring known baseline sources | PASS: D106 must search local foundation/source/code anchors before runtime suggestions. |
| stopping at a table | PASS: D106 must nominate D107 or close as an exact residual blocker. |

Audit verdict:

```text
D106_PLAN_AUDITED_INVESTMENT_NOMINAL_SOURCE_DELTA_ONLY
```

## Close Conditions

```text
D106_INVESTMENT_SHOCK_SCALE_DELTA_NOMINATED
D106_NOMINAL_POLICY_COUPLING_DELTA_NOMINATED
D106_NO_SMALL_SOURCE_BACKED_DELTA_REPORT_RESIDUAL_BLOCKER
D106_SOURCE_AUDIT_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
