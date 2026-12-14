# BGS D161 Binding-Inequality Comparator Preflight Plan

Date: 2026-06-29

## Objective

Preflight the D160 `binding_inequality_comparator_node` by tying the dominant
OBC failure family to source code, author mask timing, and event-level
inequality margins.

The goal is not to validate the counterfactual. The goal is to determine what a
real comparator must compare.

## Evidence Contract

Question:

When D157/D160 say the official cumulative masks fail the binding condition at
the candidate spell, what exactly is failing in source terms?

Baseline:

- pydsge `engine.py` accepts a candidate `(l,k)` only if family-4 binding
  margin is nonnegative, alongside entry/relaxation/exit margins.
- If no candidate is accepted, pydsge returns flag 1 and uses an approximation
  fallback.
- The author counterfactual script applies masks sequentially:
  `e_r` from 2007Q4, then `e_cbl`, then `e_qe_b`, then `e_qe_k`.
- D160 found 145 official-mask flag events, 74 dominated by binding-condition
  failures, zero exact candidates in flagged events, and material path deltas.

Primary criterion:

Produce a package-local report that states:

- source-code witness for the binding inequality and fallback path;
- author-code witness for policy-mask timing;
- flagged event distribution by mask/date/shock context for binding-dominant
  failures;
- whether the next comparator should test notional-rate/lower-bound timing,
  mask-window semantics, or both.

Veto diagnostics:

- Do not treat this preflight as exact-OBC validation.
- Do not claim the paper is wrong.
- Do not edit source YAML/data/model/package files.
- Do not run posterior/MCMC.
- Do not say a larger horizon is justified unless the event evidence supports
  it.

Nonclaims:

- no final committee-ready report;
- no exact structural OBC validation;
- no independent Dynare/OccBin counterfactual comparator yet;
- no final BGS truth.

## Skeptical Plan Audit

Wrong-baseline risk:

Starting by writing Dynare comparator code could compare the wrong object if
the failed inequality and mask timing are not first named. D161 stays at the
preflight layer.

Proxy-metric risk:

Counting binding failures is not validation. The output must preserve the D157
path-delta nonclaim.

Artifact-answer mismatch risk:

A generic note that "binding failed" is too vague. The report must name the
source-code condition and author mask lines.

Audit verdict:

```text
D161_PLAN_AUDIT_PASS_FOR_BINDING_INEQUALITY_COMPARATOR_PREFLIGHT
```

## Work Order

1. Create a D161 package directory.
2. Read pydsge engine source, author counterfactual source, D157 events, and
   D160 classifier outputs.
3. Build binding-dominant event summaries by mask/date/draw/shock context.
4. Write a comparator preflight result and next-node recommendation.
5. Stage D161 evidence.

## Close Criteria

```text
D161_BINDING_INEQUALITY_COMPARATOR_PREFLIGHT_COMPLETE
```
