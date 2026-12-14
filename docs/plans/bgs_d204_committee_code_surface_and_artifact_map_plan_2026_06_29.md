# BGS D204 Committee Code-Surface And Artifact Map Plan

Date: 2026-06-29

## Objective

D204 creates a committee-readable map of the current BGS code surface:
package-local pydsge YAML/data/mode artifacts, package-local Dynare replay
artifacts, the same-surface bridge evidence, and the remaining non-final
boundaries. The purpose is to prevent the report from sounding like "we have
code somewhere" without saying exactly what the code is and what it certifies.

## Skeptical Plan Audit

Wrong-baseline risk: D204 must not use old restricted endpoints as the current
B16 code surface when newer D134/D135/D139A/D156 evidence exists.

Proxy-metric risk: artifact existence is not final model validation. The map
must tie every artifact to the exact claim it supports and the claims it does
not support.

Hidden-assumption risk: D139A passes a raw same-surface likelihood bridge, not
the transformed posterior target or final posterior inference.

Artifact-answer risk: a useful D204 artifact must list the actual pydsge YAML,
data, mode, Dynare `.mod`, mode MAT, mapping table, objective table, and
current report artifacts, plus the nonclaims. A prose-only status note would
not be enough for a committee reader.

Audit verdict:

```text
D204_PLAN_AUDIT_PASS_FOR_CODE_SURFACE_MAP_ONLY
```

## Evidence Contract

Question: What exact code and evidence artifacts currently support the BGS
pydsge/Dynare implementation, and what remains blocked before final
committee-submission code status?

Baseline or comparator:

- D134 refreshed B16 report and package validation;
- D135 final code/doc gate audit with limited B16 endpoint;
- D139A pydsge-Dynare same-surface bridge;
- D156 current code and evidence map;
- D202/D203 boundary decisions for counterfactual and synthetic blockers.

Primary output:

- committee-readable artifact map plus decision memo.

Pass/fail boundary:

- pass if the map identifies current package-local pydsge and Dynare code
  artifacts, states the D139A same-surface bridge result, and keeps all final
  model/posterior/counterfactual/synthetic nonclaims active.

Nonclaims:

- no final BGS model;
- no full-54/full-section truth;
- no posterior convergence;
- no exact structural counterfactual validation;
- no publication-grade synthetic validation;
- no source YAML/data/model edits.

## Work Order

1. Load D135, D139A, D156, D202, and D203 evidence.
2. Verify referenced code/report artifacts exist.
3. Write a committee code-surface map and matrix.
4. Patch the master plan and monograph with the code-surface boundary.
5. Rebuild the PDF and extract text.

## Close Criteria

Map accepted:

```text
D204_LIMITED_B16_CODE_SURFACE_MAPPED_FOR_COMMITTEE_WITH_NONFINAL_BOUNDARIES
```

Blocked:

```text
D204_CODE_SURFACE_MAP_BLOCKED_WITH_EXACT_NEXT_NODES
```
