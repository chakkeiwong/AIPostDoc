# BGS D97 Source-Model Measurement Contract Audit For Financial/QE Ridge Plan

Date: 2026-06-26

## Phase Objective

D97 follows D96:

```text
D96_EXACT_AUTHOR_TRANSFORM_ABSENT_BOUNDARY_REPAIR_NOMINATED
```

D96 found no live native author `bptrans` path and confirmed near-one
persistence/root geometry. D97 now inspects the source/model measurement
contract behind the financial/QE ridge: `GZSpread`, `CB_Bonds_10Y`, `CBL`,
`LEV`, `lamb_k`, `sig_lk`, `rho_lk`, `kap_tau`, `rootb1/rootb2`, and the QE
root equations.

D97 is deterministic and read-only. It does not run a sampler or edit source
model files.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the remaining financial/QE ridge caused by a reconstructible source/model measurement-contract issue, or does it remain a posterior-geometry limitation of the current restricted candidate? |
| baseline/comparator | D95/D96 offender and boundary audits. |
| primary pass criterion | D97 runner extracts source YAML and Dynare bridge anchors for financial/QE equations, observables, measurement variances, priors, roots, and calibration rows; compares them with D94 offender evidence and writes repair hypotheses. |
| diagnostics that can veto | missing source/YAML/Dynare bridge inputs, unresolved key equations, no mapping for required observables, or a repair recommendation without source anchors. |
| explanatory diagnostics | equation/observable/measurement variance anchors, root-to-AR coefficient mapping, D75-D fixed-row context, and financial block historical evidence. |
| not concluded | no posterior convergence, no model correctness, no source edit, no final BGS truth. |
| preserving artifacts | D97 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d97_source_model_measurement_contract_financial_qe_ridge_2026_06_26/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D97 follows D95/D96 evidence. |
| proxy promoted | PASS: source anchors nominate repair nodes only. |
| blind runtime | PASS: no sampler runtime. |
| source overreach | PASS: no YAML/model edits; only package-local audit. |

Audit verdict:

```text
D97_PLAN_AUDITED_FINANCIAL_QE_MEASUREMENT_CONTRACT_ONLY
```

## Close Conditions

```text
D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_REPAIR_NODE_NOMINATED
D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_NO_REPAIR_FOUND_POSTERIOR_LIMITATION_RECORDED
D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_AUDIT_BLOCKED_WITH_EXACT_REASON
```
