# P4 Subplan: HP Unseen-Paper Preflight

Status: `PASS_WITH_INDEPENDENT_REVIEW_PENDING`

## Objective

Build a fresh, source-grounded Hodrick-Prescott filter corpus and recipe that
can test the generic controller without becoming a pre-completed reviewed
package.

## Entry Conditions

- P3 command and resume contract pass;
- durable HP 1981 Discussion Paper 451 PDF is available locally;
- no HP Audit-Replicate plugin/package/result exists.

## Required Artifacts

- isolated HP pilot corpus with copied/hash-bound primary source;
- paper metadata, corpus manifest, technical reading note, equation/endpoint
  inventory, derivation, candidate registry, locally authored runtime code,
  targets/veto contract, and recipe;
- source-sufficiency and leakage audit;
- `results/P4_result.md`.

## Checks And Review

- inspect source pp. 3-8 and exact endpoint/smoothing definitions;
- baseline ladder: linear trend, dense KKT/banded HP solution, independent
  statsmodels comparator when available;
- analytical fixtures: constant, linear trend, symmetry, residual first-order
  condition, lambda limits, and independent implementation agreement;
- record lambda 1600 as paper-bound quarterly convention, not universal default;
- material mathematical/plan review before P5.

## Evidence Contract

Question: can the controller reconstruct the HP filtering operator and a
bounded synthetic/table result from the primary source? Passing requires source
anchors, analytical vetoes, and an executable recipe. It does not require or
claim complete replication of the paper's historical U.S. dataset/results.

## Forbidden Claims And Actions

- no target tuning after runtime;
- no use of a completed HP result package as input;
- no claim of 1980/1981/1997 version identity;
- no external data acquisition or publication.

## Handoff

P5 receives a reviewed recipe whose targets and vetoes are frozen before
execution. Repair source anchors or fixtures before running; stop if the source
cannot specify the operator and endpoints sufficiently.
