# BGS D205 Committee Blocker And Code-Surface Report Integration Plan

## Objective

Integrate the current D203 synthetic-validation boundary and D204 code-surface
map into the human-readable BGS monograph, without claiming committee readiness.

## Skeptical Plan Audit

Audit verdict: pass for a report-integration step only.

This plan must not run new estimation, counterfactual, or synthetic-validation
experiments. The live question is whether the committee-facing report states
the current evidence accurately. The relevant artifacts are the master blocker
ledger, the D203 synthetic decision, the D204 code-surface map, and the
compiled monograph. A successful LaTeX build and text check can verify the
report delta. They cannot certify the BGS model.

Material risks checked:

- wrong baseline: use D203 and D204 as the current decisions, not older D196
  or D139A alone;
- proxy metric drift: do not treat same-object likelihood parity as
  publication-grade synthetic recovery;
- overclaim: the current code surface is limited B16 package-local code, not
  final BGS code;
- blocker count drift: keep the primary committee ledger at six blocker
  families; treat approximation standards as an OBC/counterfactual route, not
  a separate seventh primary blocker;
- artifact-only progress: require reader-facing monograph edits and a rebuilt
  PDF, not merely this plan.

## Evidence Contract

Question: Does the current monograph plainly state the six committee blockers,
including independent pydsge-and-Dynare synthetic or known-truth validation,
and does it give a human-readable map of the limited B16 code surface and its
nonclaims?

Baseline: the D176/D194 monograph before D205, plus the master program ledger
through D204.

Pass criterion:

- master program contains a D205 record;
- monograph Chapter 10 contains a current-code-surface paragraph naming the
  pydsge YAML, data, Dynare MOD, mode, and objective-accounting artifacts;
- final committee-readiness section lists the six blockers without introducing
  a confusing extra primary blocker;
- text states that the limited B16 package-local surface is real but not the
  final BGS model;
- PDF rebuild succeeds;
- extracted PDF text contains the D205 phrases.

Diagnostics that veto:

- LaTeX build failure;
- missing extracted-text phrases;
- report claims committee readiness, final BGS truth, publication-grade
  posterior recovery, exact structural OBC effects, or final code completion.

Explanatory diagnostics:

- page count;
- PDF size;
- overfull boxes.

Nonclaims:

- D205 does not solve active liquidity, full-54 restoration, posterior
  convergence, exact OBC validation, full-amplitude synthetic validation, or
  independent paper replication.

## Required Artifacts

- this plan;
- updated master program section;
- updated monograph TeX and rebuilt PDF;
- extracted PDF text;
- D205 phase result.
