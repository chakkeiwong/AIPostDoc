# BGS D337 Committee OBC Boundary Integration Plan

Date: 2026-07-02

## Phase Objective

D337 integrates the corrected D333-D336 same-surface OBC boundary into the
committee-facing monograph. The goal is reader-facing scientific prose, not
another governance artifact: the final report must clearly say that prefix
alignment is accepted for limited numerical-code consistency, while the
full-path exact-OBC or accepted-approximation gate remains blocked.

## Entry Conditions

- D333: lag-aware standard Dynare/OccBin passes through h101 and first fails at
  h102; `periodic_solution=true` gives finite diagnostic h102/h185 paths.
- D334-D335: same-surface pydsge and Dynare agree on the last standard prefix
  h101 to report tolerance; strict exactness remains a nonclaim.
- D336: full h185 `periodic_solution=true` is not promoted because it differs
  materially from pydsge, selects a later binding spell, and the stronger
  pydsge exactness replay has flagged fallback events from period 109 onward.

## Evidence Contract

Question: Does the committee report state the corrected OBC boundary in plain
human-readable language, without overclaiming final BGS replication?

Baseline/comparator:

- current D176 committee monograph TeX;
- D336 phase result, gate classification, timeline, and comparison tables.

Primary pass criteria:

- add a reader-facing subsection or paragraph near the final OBC/verdict
  discussion that states:
  - the accepted same-surface h101 prefix result;
  - the standard Dynare failure at h102;
  - the diagnostic-only status of `periodic_solution=true`;
  - the h185 mismatch and stronger pydsge fallback evidence;
  - the committee verdict: exact-OBC or accepted-approximation remains blocked;
- update any final-status prose that could otherwise imply the OBC gate is
  less precise than it now is;
- compile the PDF or record a precise build blocker.

Veto diagnostics:

- report claims final BGS replication, exact full-path OBC validation, or
  publication-grade structural QE effects;
- main text uses raw artifact codes without explanation;
- D336 evidence is cited in prose without explaining the economic meaning;
- build fails without a recorded blocker.

Explanatory diagnostics:

- TeX line references for inserted prose;
- PDF build log or build blocker;
- phase result and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation;
- no acceptance of `periodic_solution=true` as final implementation;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no paper-error accusation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: integrates D336 corrected evidence, not the first buggy zero-exact timeline. |
| proxy promotion | PASS: report wording explicitly keeps full-path exact OBC blocked. |
| hidden assumption | PASS: no new scientific computation is implied; this is document integration. |
| stale context | PASS: includes D333-D336 current prefix/full-path split. |
| unfair comparison | PASS: h101, h102, and h185 are separated by purpose and horizon. |
| artifact irrelevance | PASS: the monograph is the artifact the committee reads. |
| missing stop condition | PASS: stop after TeX patch, build/check, and phase result. |

Audit verdict:

```text
D337_PLAN_AUDIT_PASS_COMMITTEE_OBC_BOUNDARY_INTEGRATION
```

## Command

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_human_derivation_monograph_d176.tex
```

Run from:

```text
docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/
```

## Stop Conditions

- Stop if D336 result artifacts are missing.
- Stop after report patch and PDF compile/check.
- Do not claim final project completion unless all final report and code gates
  pass; this phase only updates the OBC boundary evidence.
