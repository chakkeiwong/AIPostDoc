# BGS D214 Committee Six-Blocker Gate After D213 Plan

## Objective

Repair the committee-submission blocker ledger after D213 and choose the next
evidence-bearing frontier. D213 changed one important fact: the Dynare
selected-point synthetic route is no longer a one-row repair and no longer a
dirty full-estimation teardown blocker for the D198 limited-B16 selected-point
matrix. It is a clean lower-level selected-point harness for all twelve rows.

D214 must not turn that improvement into a final-BGS claim. It must update the
six committee blocker families, distinguish solved selected-point automation
from still-open end-to-end regeneration and posterior validation, and write the
committee-facing report in human-readable language.

## Skeptical Plan Audit

Audit verdict: pass after narrowing the target.

Risks checked:

- Wrong baseline: use D205/D211 as the live six-blocker gate and D212/D213 as
  the new automation evidence, not the obsolete D208 teardown row alone.
- Proxy metric drift: a clean selected-point objective harness is not posterior
  validation, not final-candidate selection, and not counterfactual
  regeneration.
- Missing stop condition: D214 stops after blocker reclassification, report
  repair, PDF build, and a next-frontier decision. It does not start MCMC,
  posterior, optimizer branching, source model edits, or counterfactual runtime.
- Hidden assumption: the limited-B16 bridge can be the current best executable
  bridge without being the selected final BGS candidate.
- Artifact mismatch: the result must preserve a machine-readable blocker
  matrix, phase result, senior-PI readout, master-plan update, and rendered PDF
  text checks.

## Evidence Contract

Question: After D213, which committee blockers remain, which rows have been
narrowed, and what is the next evidence-bearing frontier toward a committee
submission report?

Baseline:

- D205 six blocker families;
- D211 final-candidate promotion gate;
- D212 clean one-row lower-level Dynare objective extraction;
- D213 clean all-twelve-row selected-point harness.

Primary criterion:

- The D214 matrix must classify every committee blocker as `open`,
  `narrowed`, `partial`, or `closed_for_limited_scope_only`, with exact
  evidence and next needed action.
- The report must no longer say the clean Dynare route is only one selected
  point or that dirty selected-point teardown is the live automation blocker.
- The report must still say D213 does not close final-candidate, posterior,
  synthetic validation, OBC/effect-size, independent regeneration, or committee
  readiness gates.

Veto diagnostics:

- six-blocker list missing the independent synthetic-data/known-truth blocker;
- D213 evidence omitted or misstated;
- selected-point automation overclaimed as posterior/counterfactual automation;
- limited-B16 bridge promoted to final BGS candidate;
- PDF fails to build;
- rendered text still contains the stale one-row/dirty-teardown claim.

Explanatory diagnostics:

- blocker-level status matrix;
- stale-phrase text checks;
- PDF page count and build output.

Nonclaims:

- no final BGS truth;
- no committee-ready publication-grade replication report;
- no publication-grade posterior validity;
- no final-candidate selection;
- no exact structural OBC effect-size validation;
- no independent end-to-end counterfactual regeneration closure;
- no publication-grade synthetic recovery.

## Required Artifacts

- `run/d214_committee_six_blocker_gate_after_d213.py`
- `run/d214_committee_six_blocker_matrix.tsv`
- `run/d214_report_text_checks.tsv`
- `run/d214_committee_six_blocker_gate_after_d213_result.json`
- `d214_phase_result.md`
- `d214_gap_ledger_update.md`
- `senior_pi_readout_d214.md`
- `node_cards/d214_node_001_six_blocker_gate_after_d213.md`
- patched master program
- rebuilt committee report PDF and extracted text

## Stop Conditions

Stop after the gate, report repair, PDF build, and next-frontier decision.
If the rendered text still contains stale blocker language, repair the same
report before closing. Do not run posterior/MCMC or new counterfactual runtime
inside D214.
