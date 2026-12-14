# BGS D202 Committee OBC Approximation Boundary Decision Plan

Date: 2026-06-29

## Objective

D202 turns the OBC evidence accumulated through D154, D157, D174, D199,
D200, and D201 into a committee-facing decision packet. The decision is whether
the current flagged official-mask counterfactual paths may be promoted as
structural QE/CBL effect-size evidence, or whether the committee report must
present them as author-code runtime/approximation evidence with a structural
nonvalidation boundary.

## Skeptical Plan Audit

Wrong-baseline risk: D202 must use the current evidence package, not the
author stored-output replay alone. Stored-output replay answers whether the
public path reproduces the table; it does not answer exact OBC validation.

Proxy-metric risk: finite simulations, headline table reproduction, and date
proximity are explanatory evidence. They are not promotion criteria for exact
structural effect sizes.

Hidden-assumption risk: a committee-ready approximation defense would need a
reviewed scientific standard explaining why flag-1 paths are harmless or why a
known approximation target is accepted. D202 must not silently invent that
standard.

Artifact-answer risk: a useful artifact must state the candidate promotion
rule, the evidence status, the veto diagnostics, the decision, and the exact
nonclaims. A list of artifact paths would not answer the committee question.

Audit verdict:

```text
D202_PLAN_AUDIT_PASS_FOR_APPROXIMATION_BOUNDARY_DECISION_ONLY
```

## Evidence Contract

Question: Given the current evidence, can the official-mask counterfactual
headline QE/CBL effect sizes be promoted as independently validated exact
structural OBC effects?

Baseline or comparator:

- D140 author-output replay: stored output reproduces headline numbers;
- D154 source-method audit: pydsge flag 1 means no exact OBC solution found,
  with approximation fallback;
- D157 exact OBC or approximation lane: no accepted BGS Dynare/OccBin
  comparator found, 16 official masked rows flagged at strongest tested
  horizon, and material forced-regime path differences;
- D174 full-path exactness ledger: official effect-size gate blocked, with
  145 official-mask zero-exact-candidate flag events;
- D199 independent quantity regeneration: finite fresh bounded quantities
  exist, but all official masked rows are flagged;
- D200-D201 headline-date localization: regenerated headline dates are
  concentrated on direct or one-quarter-near OBC failure dates.

Primary promotion criterion:

- promote structural effect-size validation only if exact OBC validation or a
  reviewed approximation standard passes.

Diagnostics that veto promotion:

- no accepted exact comparator;
- zero-exact-candidate official-mask events;
- material path changes under forced/stronger regime diagnostics;
- fresh headline quantities concentrated on OBC failure neighborhood.

Diagnostics that are explanatory only:

- author-output replay reproducing the table;
- finite pydsge arrays;
- D199 fresh quantity rows;
- D201 date localization.

Nonclaims:

- no final structural counterfactual replication;
- no committee readiness;
- no paper-error claim;
- no posterior claim;
- no source YAML/data/model edits.

## Work Order

1. Load current result JSON/TSV evidence from D157, D174, D199, D201, and the
   D154/D157 prose decision records.
2. Write a decision matrix and a committee-readable decision memo.
3. Ask Claude for a bounded read-only review of whether the decision overclaims
   or misses a plausible approximation defense.
4. If review passes or raises only fixable wording issues, patch the memo and
   update the master plan and monograph.
5. Rebuild the PDF and text extract.

## Close Criteria

Approximation boundary accepted as current report stance:

```text
D202_APPROXIMATION_ONLY_COUNTERFACTUAL_BOUNDARY_ACCEPTED_FOR_COMMITTEE_DRAFT
```

Approximation defense unexpectedly accepted:

```text
D202_APPROXIMATION_DEFENSE_ACCEPTED_WITH_EXACT_LIMITS
```

Blocked:

```text
D202_APPROXIMATION_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES
```
