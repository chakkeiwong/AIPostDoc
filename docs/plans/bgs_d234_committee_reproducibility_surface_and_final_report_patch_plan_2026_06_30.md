# BGS D234 Committee Reproducibility Surface And Final Report Patch Plan

Date: 2026-06-30

## Objective

Turn the current code-surface evidence into a committee-readable
reproducibility surface: what a fresh student should rerun, which pydsge and
Dynare files define the limited-B16 bridge, what numerical equality has been
shown, and what remains blocked. Patch the human report with prose that does
not require decoding internal artifact names.

D234 must not claim that limited B16 is the final BGS model. It is a
reproducibility-and-report patch for the current surface of record.

## Evidence Contract

Question:

Can the current committee report state a clear, reproducible code surface for
the pydsge--Dynare bridge, while preserving the remaining committee blockers?

Baseline/comparator:

- D139A same-surface mapping table and objective-accounting table;
- D204 committee code-surface map;
- D213 clean Dynare selected-point harness evidence as described in the report;
- D232 synthetic-validation diagnosis;
- D233 no-existing-Dynare/OccBin comparator boundary.

Primary pass/fail criterion:

- Verify that the limited-B16 YAML copy, data copy, Dynare `.mod`, mode file,
  mapping table, and objective-accounting table exist.
- Extract the same-surface likelihood residual and state it in human terms.
- Write a reproduction checklist that distinguishes the pydsge--Dynare bridge
  from posterior validation, counterfactual structural validation, and final
  candidate selection.
- Patch the report with reader-facing instructions and nonclaims.

Veto diagnostics:

- Treating a stale environment/import failure as the current scientific
  verdict when later preserved evidence exists;
- treating package-local copied files as source edits;
- calling limited B16 final BGS code;
- calling selected-point likelihood parity posterior convergence;
- calling Dynare/OccBin diagnostics official-mask structural validation;
- source YAML/data/model edits.

Explanatory diagnostics:

- file existence and hashes for the reproducibility surface;
- objective-accounting numbers;
- stale-rerun warning if present;
- remaining blocker mapping.

Nonclaims:

- no final BGS truth;
- no committee-submission readiness;
- no final candidate selection;
- no exact structural OBC validation;
- no official QE/CBL structural effect-size validation;
- no publication-grade synthetic validation;
- no posterior convergence claim beyond the limited-B16 interpretation already
  stated with limits.

## Skeptical Plan Audit

Wrong-baseline risk: D234 must not use the stale D139A result JSON's pydsge
import error as the endpoint if objective-accounting and later report evidence
already preserve the actual bridge result. It should record that stale rerun
state as an environment warning only.

Proxy-metric risk: existence of files and close likelihood residuals are
reproducibility evidence, not scientific truth. D234 must keep final model,
posterior, OBC, and synthetic blockers separate.

Missing-stop-condition risk: D234 should stop after the reproducibility
surface and report patch. It must not launch new posterior, Dynare, or OBC
runs.

Artifact-answer risk: a file table alone will not help a committee reader.
The report patch must explain the reproduction ladder in ordinary language.

Audit verdict:

`PASS_FOR_REPRODUCIBILITY_SURFACE_AND_REPORT_PATCH`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d234_committee_reproducibility_surface_and_final_report_patch_2026_06_30/run/d234_committee_reproducibility_surface.py
```

## Closure Rule

Close as one of:

- `D234_REPRODUCIBILITY_SURFACE_RECORDED_REPORT_PATCH_READY`;
- `D234_REPRODUCIBILITY_SURFACE_MISSING_INPUTS`;
- `D234_RUNTIME_BLOCKED`.
