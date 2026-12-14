# BGS D237 Committee Submission Blocker Integration And Report Readability Plan

Date: 2026-06-30

## Objective

Make the committee-submission blocker ledger explicit and human-readable in the
master program and the current BGS monograph, with the independent synthetic
data / known-truth requirement stated as a hard blocker beside the five prior
blockers. Then rebuild the PDF and record whether the result is a committee
submission candidate or a blocked draft.

## Entry Conditions

- D232 records the independent synthetic-data / known-truth blocker as open.
- D233 records that no existing Dynare/OccBin official-mask timing-aware
  comparator closes the OBC/effect-size blockers.
- D234 records the limited-B16 reproducibility surface and the pydsge/Dynare
  likelihood residual of about 0.0535 log units for the preserved bridge.
- D235 records limited B16 as the surface of record, not final BGS code.
- D236 records the regeneration/effect-size claim ladder and keeps structural
  QE/CBL effect-size validation open.

## Skeptical Plan Audit

- Wrong baseline risk: treating limited B16 as final BGS code would mislead
  the committee. Mitigation: every blocker statement must distinguish surface
  of record from final model.
- Proxy metric risk: finite chains, selected-point likelihood parity, fresh
  table generation, or PDF page count must not be treated as validation.
  Mitigation: closure criteria are written per blocker.
- Missing stop condition risk: a long run can drift into artifact production.
  Mitigation: D237 stops after report integration, PDF build, text check, and
  blocker-status result.
- Environment risk: stale pydsge rerun warning in D234 must not be converted
  into a scientific failure. Mitigation: state it as reproducibility harness
  work, not model evidence.
- Artifact-answer risk: a plan/result packet alone does not answer the senior
  PI question. Mitigation: patch the monograph body and rebuild the PDF.

Audit verdict: proceed, because the work is reader-facing integration of
already-recorded D232-D236 evidence and does not require new scientific runtime.

## Evidence Contract

- Question: does the current report now state, in committee-readable form, what
  blocks committee submission and why the independent pydsge/Dynare synthetic
  validation issue remains open?
- Baseline: the D236-built 226-page monograph.
- Pass criterion: the TeX/PDF contains a plain six-blocker committee checklist,
  includes independent synthetic/known-truth validation as a hard blocker,
  states closure evidence for each blocker, and avoids final-BGS or
  paper-error claims.
- Veto diagnostics: LaTeX build failure; missing extracted-text hits for the
  six-blocker section; any language claiming final BGS truth, committee
  readiness, exact OBC validation, structural QE/CBL validation, or
  known-truth validation without the declared gates.
- Explanatory diagnostics: page count, PDF metadata, extracted-text line hits,
  git staged/untracked status.
- Nonclaims: D237 does not close any scientific blocker, does not produce final
  BGS code, does not run new posterior/MCMC work, and does not accuse the
  published paper of being wrong.
- Artifact: D237 plan, D237 phase result, patched master plan, patched TeX,
  compiled PDF, and refreshed extracted text.

## Allowed Work

- Patch the master program.
- Patch the current monograph body.
- Compile the PDF and refresh extracted text.
- Stage the resulting evidence if appropriate.

## Forbidden Work

- Source YAML/data/model edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Final BGS truth claims or paper-error claims.
- Treating a readable blocker report as scientific closure.

## Closure Rule

At close, write either:

- `D237_REPORT_READABILITY_PATCH_BUILT_BLOCKERS_OPEN`, if the PDF builds and
  the report now states the blockers plainly; or
- a blocker result with the exact failed check.
