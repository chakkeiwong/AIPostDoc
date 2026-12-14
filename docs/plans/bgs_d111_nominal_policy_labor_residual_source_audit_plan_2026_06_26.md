# BGS D111 Nominal Policy Labor Residual Source Audit Plan

Date: 2026-06-26

## Phase Objective

D111 follows:

```text
D110_D107_CANDIDATE_STABLE_CURRENT_BEST_MECHANICS_SURFACE
```

The objective is to audit the new D110 top residual family:

```text
rho_r, rho_p, mean_l, rho, phi_pi, sig_l
```

against BGS paper text, author YAML/data, D75/D76 restricted bridge code, and
the closest SW/Pfeifer executable baseline before any runtime variant is
constructed.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D110 residual family point to a source/code/measurement-contract mismatch, or merely to a remaining posterior-geometry surface after the current best mechanics repairs? |
| baseline/comparator | D110 current-best package-local pydsge mechanics candidate; BGS paper/YAML/data; SW/Pfeifer executable SW2007 `.mod`; D75/D76 restricted bridge. |
| primary criterion | A source-backed node recommendation: measurement repair, nominal-policy source repair, labor/prior normalization repair, no-runtime-yet classification, or current-best consolidation. |
| veto diagnostics | missing D110 result; missing BGS source YAML/data; missing SW/Pfeifer code witness; treating smoke R-hat as posterior convergence; nominating a runtime edit without source/code rationale. |
| explanatory diagnostics | D110 top residual table, BGS/SW line anchors, BGS labor-data mean/scale, D110 parameter means/ranges, prior and measurement anchors. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source YAML/data/model edits, no final code/doc gate pass. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d111_nominal_policy_labor_residual_source_audit_2026_06_26/` |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| blind runtime branch | PASS: D111 is source/code/data audit only. |
| over-reading smoke R-hat | PASS: smoke R-hat is residual localization only, not convergence. |
| wrong baseline | PASS: D110 is the live current-best mechanics baseline, with D107/D105 retained as comparators. |
| stale SW source memory | PASS: D111 uses local SW/Pfeifer `.mod` witness and BGS source files. |
| measurement normalization ambiguity | PASS: D111 checks BGS `Lab` data mean/scale before suggesting a `mean_l` edit. |

Audit verdict:

```text
D111_PLAN_AUDITED_SOURCE_FIRST_NO_RUNTIME_EDIT
```

## Required Steps

1. Read D110 residual and watched-parameter outputs.
2. Read BGS paper/YAML/data anchors for nominal policy, markup processes, labor supply, and labor measurement.
3. Read SW/Pfeifer `.mod` anchors for Taylor rule, price/wage markup processes, labor observation, and `constelab`.
4. Compare BGS `Lab` data mean and scale against the BGS `mean_l` comment and SW `constelab` convention.
5. Classify each candidate node as source-backed runtime, source-backed no-runtime-yet, geometry-only, or consolidation-only.
6. Write close record, gap ledger, node card, and master-plan update.

## Close Conditions

```text
D111_MEAN_L_MEASUREMENT_CONTRACT_NODE_NOMINATED
D111_NOMINAL_POLICY_SOURCE_NODE_NOMINATED
D111_NO_SMALL_SOURCE_EDIT_CURRENT_BEST_CONSOLIDATION
D111_BLOCKED_MISSING_SOURCE_EVIDENCE
```

Any close condition is a phase close only, not overall BGS completion.
