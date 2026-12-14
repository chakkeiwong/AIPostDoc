# BGS D216 Committee Submission Six-Blocker Closure Push Plan

## Objective

Execute the next committee-submission push after D215. The endpoint is a
committee-readable BGS report and code evidence only if all six committee gates
pass. If they do not pass, D216 must produce an honest phase result, exact
remaining blockers, and a report patch that keeps the draft readable for a
senior committee reader.

The six hard blockers are:

1. final candidate model and matched pydsge/Dynare code surface;
2. publication-grade posterior evidence;
3. full-path exact OBC comparator or accepted approximation standard;
4. official QE/CBL structural effect-size validation;
5. independent end-to-end regeneration pipeline;
6. independent synthetic-data or known-truth validation for the selected final
   candidate in both pydsge and Dynare.

## Skeptical Plan Audit

Audit verdict: pass with restricted claim class.

The plan cannot honestly promise full committee submission merely by adding the
sixth blocker or recompiling the PDF. D215 found no promotable final BGS
surface. Therefore D216 must work backward from the final gates and may close a
gate only with evidence that answers that gate directly.

Risks checked:

- Wrong baseline: use D139A/D199-D215, not stale pre-clean-Dynare language.
- Proxy metric drift: selected-point likelihood parity and mechanical
  regeneration are evidence, but they do not certify posterior validity,
  final-candidate selection, OBC exactness, or structural effect sizes.
- Hidden assumption: limited B16 is the current best executable bridge, not the
  selected final BGS candidate unless a separate source-backed promotion gate
  passes.
- Environment mismatch: bounded reruns may be attempted, but if runtime
  tooling fails, the result must separate environment failure from scientific
  failure.
- Artifact mismatch: D216 must update the human report in plain prose. It must
  not substitute file ledgers, governance tables, or artifact counts for
  reader-facing explanation.
- Stop condition: stop only after D216 has either passed all six gates or
  written exact unresolved blockers and refreshed the report/PDF.

## Evidence Contract

Question: Can the current evidence be promoted to a committee-submission BGS
report with final code, or do the six blockers still veto submission?

Exact baseline/comparator:

- D139A same-surface pydsge-Dynare B16 bridge;
- D199-D202 counterfactual/OBC approximation boundary;
- D203-D214 synthetic and clean-Dynare selected-point evidence;
- D215 final-candidate surface decision.

Primary pass criterion:

- All six blocker rows must pass on the same selected final candidate surface.

Veto diagnostics:

- no selected final candidate surface;
- posterior evidence absent or only diagnostic;
- OBC flag evidence remains without exact comparator or accepted approximation
  standard;
- structural QE/CBL effect sizes rely on flagged approximation-only paths;
- independent regeneration is mechanical but not provenance-complete;
- synthetic/known-truth validation applies only to limited B16 selected points
  or lacks posterior/equivalent validation;
- report text hides any of these limits.

Explanatory diagnostics:

- bounded rerun status for current executable evidence;
- six-blocker closure matrix;
- report text checks for stale and plain-English phrases;
- exact next source-backed node for each blocker.

Nonclaims:

- no final BGS truth unless all six gates pass;
- no paper-error claim;
- no posterior convergence claim unless posterior diagnostics pass;
- no exact structural counterfactual claim unless OBC/effect-size gates pass;
- no source YAML/data/model edits.

## Required Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d216_committee_submission_six_blocker_closure_push_2026_06_29/run/d216_committee_submission_six_blocker_closure_push.py`
- `run/d216_committee_six_blocker_status.tsv`
- `run/d216_runtime_rerun_status.tsv`
- `run/d216_report_text_checks.tsv`
- `run/d216_committee_submission_six_blocker_closure_push_result.json`
- `d216_phase_result.md`
- `d216_gap_ledger_update.md`
- `senior_pi_readout_d216.md`
- committee-report TeX/PDF refresh
- master-program update

## Execution Rules

Allowed: package-local scripts, bounded reruns of existing pydsge/Dynare
diagnostics, report patching, PDF build, text extraction, Claude read-only
review if useful.

Forbidden: source YAML/data/model edits, branch deletion, unbounded
posterior/MCMC, external disclosure, final BGS truth claims unless the six
gates pass.

## Stop Conditions

At closure, D216 must output either:

A. final committee candidate, if all six gates pass; or
B. a phase close with exact remaining blockers and the next source-backed nodes.

Case B must not be called overall project completion.
