# Audit-Replicate HP Preflight Review Bundle

Date: 2026-07-16  
Target class: `material_mathematical_and_scientific_preflight`

## Review Question

Does the HP pilot justify a fresh `partial_replication` controller execution,
or is there a material correctness, feasibility, source-grounding, leakage, or
claim-boundary defect that must be repaired first?

## Bounded Review Surface

- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/foundation/technical_reading.md`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/foundation/equation_inventory.md`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/foundation/endpoint_derivation.md`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/candidates/source_hp.md`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/candidates/linear_trend.md`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/code/hp_filter_reconstruction.py`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/code/test_hp_filter_reconstruction.py`
- `docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilots/hodrick_prescott_1981/audit_recipe.json`
- `docs/plans/audit_replicate_final_product_program_2026_07_16/results/P4_result.md`

The primary PDF may be inspected only at the exact page anchors named in the
reading note if needed. No other paper package or completed result is an input.

## Facts To Verify

1. Eliminating source variables `g[-1]` and `g[0]` makes the first two source
   curvature penalties zero and yields the standard observed-period
   `(T-2) x T` second-difference operator.
2. The CG-primary/pivoted-comparator repair changes only numerical solver roles
   and does not weaken a threshold or alter the mathematical target.
3. The tests and recipe vetoes would catch a sign, endpoint, invariance,
   symmetry, first-order, or candidate-ranking error material to this pilot.
4. The linear trend is a source-named limiting comparator rather than a
   strawman.
5. `partial_replication` and the listed nonclaims match the evidence.
6. The isolated pilot does not import a completed Hansen or HP result package.

## Required Verdict

Return one of:

- `AGREE`: no material defect remains for P5;
- `AGREE_WITH_NONBLOCKING_NOTES`: execution may proceed, with explicit notes;
- `REVISE`: list concrete material repairs required before execution;
- `BLOCK`: identify a true blocker that focused repair cannot resolve.

Treat code execution success as insufficient by itself. Distinguish material
findings from optional improvements and do not authorize broader claims or
actions.
