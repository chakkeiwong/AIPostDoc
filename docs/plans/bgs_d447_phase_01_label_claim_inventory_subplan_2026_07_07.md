# BGS D447 Phase 01 Subplan: Label And High-Stakes Claim Inventory

Date: 2026-07-07

Status: `DRAFT_UNDER_REVIEW`

## Phase Objective

Create an auditable inventory of report labels and high-stakes scientific
claims so later MathDevMCP audits target the parts that could affect committee
judgment.

## Entry Conditions Inherited From Previous Phase

- Phase 00 readiness passed or has a recorded bounded fallback.
- D446 report TeX is the baseline.
- MathDevMCP search is usable on `docs/AIpostdoc/finalBGS/`.

## Required Artifacts

- `docs/AIpostdoc/finalBGS/d447_label_and_claim_inventory.tsv`
- `docs/plans/bgs_d447_phase_01_label_claim_inventory_result_2026_07_07.md`
- Updated `docs/plans/bgs_d447_visible_execution_ledger_2026_07_07.md`

## Required Checks, Tests, Reviews

- Count all labels in D446 TeX.
- Search for high-stakes terms: `active-lambda`, `OBC`, `Appendix I`, `Appendix J`,
  `Appendix K`, `Appendix L`, `pydsge`, `Dynare`, `posterior`, `ridge`,
  `replication`, `same-object`, `nonclaim`.
- Use MathDevMCP `search_latex` and selected `latex_label_lookup` probes.
- Check the inventory has target categories and reason-for-audit fields.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which labels and claims must be audited to reduce final-report scientific risk? |
| Baseline/comparator | D446 TeX labels and current final-report claim language. |
| Primary criterion | Inventory includes all final-verdict/high-stakes sections and a prioritized audit target list. |
| Veto diagnostics | Inventory contains only row counts; misses Appendix I-L, OBC, pydsge-Dynare, posterior/ridge, or final verdict; cannot map targets to TeX locations. |
| Explanatory diagnostics | Total labels, category counts, search hit counts. |
| Not concluded | No derivation is accepted, no claim is supported, no TeX repair is complete. |

## Forbidden Claims And Actions

- Do not treat inventory as document progress.
- Do not audit every label mechanically if it prevents targeting high-stakes
  claims.
- Do not edit the final report in this phase except if an inventory-generation
  typo in a sidecar must be fixed.

## Exact Next-Phase Handoff Conditions

Advance to Phase 2 only if:

- inventory file exists;
- at least one target is selected for each high-stakes category;
- result explains why the selected labels and claims cover the scientific risk.

## Stop Conditions

- D446 TeX cannot be parsed enough to build a label inventory.
- Search results contradict the assumed report structure.
- No reliable high-stakes target set can be selected.
