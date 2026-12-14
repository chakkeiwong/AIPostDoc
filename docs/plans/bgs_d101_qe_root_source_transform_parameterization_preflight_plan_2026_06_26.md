# BGS D101 QE Root Source-Transform Parameterization Preflight Plan

Date: 2026-06-26

## Phase Objective

D101 follows:

```text
D100_QE_BOND_ROOT_MEASUREMENT_REPAIR_NODE_NOMINATED
```

The objective is to test the closest source-backed debugging move for the QE
bond-root blocker before any sampler-length rung: keep the D75-D restricted
pydsge surface fixed, but sample the `rootb1/rootb2` block through coordinates
closer to the source model:

```text
rho_qe_b1 = rootb1 + rootb2
rho_qe_b2 = -rootb1*rootb2
```

and, as a backup diagnostic, through sorted-root coordinates.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does source-transform or sorted-root coordinate handling materially improve the QE root geometry relative to the current root-label baseline? |
| baseline/comparator | D99 source-preserved `10*e_lk` 64-walker/128-step mode-centered Jacobian transformed-DIME smoke: max R-hat `1.7782`, `rootb1/rootb2` inherited as primitive labels. |
| primary criterion | Package-local D101 variants must load the same D75-D restricted pydsge surface, preserve source YAML/data/model inputs, use finite starts, produce finite HDF backends, and improve root-block/overall smoke diagnostics relative to D99 enough to nominate or reject the parameterization as the next posterior protocol move. |
| veto diagnostics | invalid source-to-root transform, nonfinite target at starts, missing D99/D100 evidence, nonfinite HDF log probabilities, no movement, or a recommendation not tied to source/D100 evidence. |
| explanatory diagnostics | derived `rho_qe_b1/rho_qe_b2`, sorted roots, unit-root gap, acceptance/movement, root boundary fractions, and watched financial/root R-hats. |
| not concluded | no posterior convergence, no posterior validity, no final BGS truth, no source YAML/data/model edit, no shock extraction, no counterfactual, no final code/doc gate pass. |
| preserving artifact | D101 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d101_qe_root_source_transform_parameterization_preflight_2026_06_26/`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| same D75-D restricted pydsge surface | D90-D99 accepted restricted surface | isolates coordinate handling from model/content edits | observed improvement could be surface-specific | source hash and prior-name audit | baseline |
| 64 walkers / 128 steps | D99 bounded comparator | gives same order mechanics evidence as D99 without overclaiming posterior convergence | too short for posterior claims | finite HDF/movement/R-hat smoke only | diagnostic |
| AR-coefficient coordinates | source YAML parafunc and D100 evidence | D90 source-transform R-hats are much better than primitive root-label R-hats | nonlinear Jacobian or invalid root domain mishandled | deterministic transform roundtrip and finite-start preflight | hypothesis |
| sorted-root coordinates | D90 sorted-root diagnostic | separates label ordering from source coefficient geometry | may not help if unit-root ridge dominates | finite-start and derived-root diagnostics | backup hypothesis |
| Jacobian-adjusted targets | change of variables discipline | coordinate sampler must preserve intended target density | wrong Jacobian can create false improvement | transform algebra row and finite target comparison | reviewed default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| confusing coordinate mechanics with posterior validity | PASS: D101 can only nominate/reject a next protocol move. |
| blind sampler branching | PASS: D100 source-transform evidence is the entry condition. |
| changing model rather than parameterization | PASS: no source/YAML/data/model edit; package-local sampler-coordinate wrapper only. |
| invalid stationarity/root domain | PASS: deterministic AR-to-root and sorted-root preflight vetoes invalid starts. |
| treating a local phase close as overall completion | PASS: close record must state phase close only and final gates remain blocked. |

Audit verdict:

```text
D101_PLAN_AUDITED_SOURCE_TRANSFORM_PARAMETERIZATION_ONLY
```

## Required Artifacts

```text
run/d101_qe_root_source_transform_parameterization_preflight.py
run/d101_source_artifact_audit.tsv
run/d101_transform_algebra_audit.tsv
run/d101_start_preflight.tsv
run/d101_variant_summary.tsv
run/d101_watched_parameter_summary.tsv
run/d101_derived_root_geometry.tsv
run/d101_smoke_rhat.tsv
run/d101_qe_root_source_transform_parameterization_preflight_result.json
d101_phase_close_record.md
d101_gap_ledger.md
node_cards/d101_node_001_qe_root_source_transform_parameterization.md
```

## Close Conditions

```text
D101_SOURCE_TRANSFORM_PARAMETERIZATION_NOMINATED_FOR_LONGER_PROTOCOL
D101_SORTED_ROOT_BACKUP_NOMINATED_FOR_LONGER_PROTOCOL
D101_QE_ROOT_PARAMETERIZATION_NOT_SUPPORTED_MOVE_TO_CBL_LEV_NODE
D101_QE_ROOT_PARAMETERIZATION_PREFLIGHT_BLOCKED_WITH_EXACT_REASON
```

Any close condition is a phase close only, not overall BGS completion.
