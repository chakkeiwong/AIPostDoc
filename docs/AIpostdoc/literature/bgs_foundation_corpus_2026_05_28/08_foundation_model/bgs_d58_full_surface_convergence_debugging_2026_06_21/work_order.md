# D58 Supervised Full-Surface Convergence Debugging Work Order

Date: 2026-06-21

Work order ID:

```text
D58_FULL_SURFACE_CONVERGENCE_DEBUGGING
```

## Objective

Continue after D56H/D57 without premature closure. Starting from the D56H
48-parameter finite/PD Dynare surface, investigate the exact gap to the
54-parameter pydsge benchmark and expand any reasonable node toward final
package-local matched code plus reader-facing report.

## Hard Continuation Rule

```text
Do not stop after an intermediate pass or blocker if a reasonable successor
node exists inside this evidence contract.
```

## Allowed Work

- Package-local `.mod`, `.mat`, `.csv`, and script variants.
- Bounded parser, Dynare mode/covariance, tiny mechanics, and matching
  diagnostics.
- Closest-known-answer records, node cards, ledgers, Claude read-only review if
  useful, close report, and senior-PI readout.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion or demotion.
- No external disclosure unless a bounded review prompt is separately safe.
- No unbounded posterior/MCMC.
- No shock extraction or counterfactuals.
- No final BGS truth or matched posterior claim until full gates pass.

## First Frontier

Build exact 54-vs-48 reconciliation, rank the six restricted quantities, then
run staged unfreeze diagnostics from the D56H W48 base.
