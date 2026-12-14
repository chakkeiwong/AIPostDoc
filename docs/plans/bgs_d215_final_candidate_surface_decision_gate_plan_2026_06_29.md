# BGS D215 Final Candidate Surface Decision Gate Plan

## Objective

Decide whether the current limited-B16 bridge can be declared the selected
final BGS candidate for committee submission, or whether it must remain a
limited executable bridge while active-CBL/full-surface and robustness branches
remain nonfinal.

D215 works backward from the committee endpoint. Posterior or synthetic
validation cannot count as final-candidate evidence until the candidate surface
is declared. D215 therefore inspects the source-backed evidence for the
current limited B16 surface, the active-`lamb_cbl`/full-54 frontier, and the
D131 no-CBL robustness branch.

## Skeptical Plan Audit

Audit verdict: pass for a no-new-runtime candidate decision gate.

Risks checked:

- Wrong baseline: use the current D136/D139A/D211/D214 limited-B16 evidence,
  not older pre-bridge reports alone.
- Proxy metric drift: strong-tau diagnostics and selected-point clean Dynare
  replays support a limited bridge; they do not alone select the final BGS
  model.
- Hidden assumption: no-CBL robustness is source-backed and mechanically
  runnable, but D131 labels it robustness, not main Section 5 replacement.
- Stop condition: D215 writes the candidate-surface matrix and report/update
  artifacts only. It does not run MCMC, optimizers, counterfactuals, or edit
  source YAML/data/model files.
- Artifact mismatch: the output must make the committee decision readable,
  not merely list filenames.

## Evidence Contract

Question: Can any currently available surface be promoted to selected final BGS
candidate for committee submission?

Candidate surfaces considered:

- current limited-B16 bridge with D136 strong-tau-with-limits, D139A
  pydsge-Dynare same-surface bridge, and D213/D214 synthetic selected-point
  automation repair;
- ordinary active-`lamb_cbl`/full-54 restoration;
- D131 Appendix-J-style no-CBL robustness branch;
- joint `lamb_cbl`/`NU_CBL` reparameterization/model-change branch.

Primary criterion:

- A final candidate must have source-backed mathematical definition, matched
  pydsge/Dynare or accepted no-Dynare certificate, posterior/equivalent
  validation readiness, and compatibility with the committee claim class.

Veto diagnostics:

- source-blocked active-CBL branch promoted as final;
- robustness branch treated as main Section 5 target without PI decision and
  source argument;
- limited bridge promoted despite explicit D211/D214 final-candidate vetoes;
- posterior/synthetic/OBC blockers ignored.

Explanatory diagnostics:

- candidate-surface decision matrix;
- branch-specific next legitimate action;
- committee wording for the report.

Nonclaims:

- no final BGS truth;
- no committee-ready publication-grade replication report;
- no posterior validity;
- no full-54 restoration;
- no active-`lamb_cbl` repair;
- no QE/CBL headline replication;
- no source YAML/data/model edit.

## Required Artifacts

- `run/d215_final_candidate_surface_decision_gate.py`
- `run/d215_candidate_surface_decision_matrix.tsv`
- `run/d215_final_candidate_surface_decision_gate_result.json`
- `d215_phase_result.md`
- `d215_gap_ledger_update.md`
- `senior_pi_readout_d215.md`
- `node_cards/d215_node_001_final_candidate_surface_decision.md`
- master-program update
- committee report update if the result changes reader-facing final-candidate wording

## Stop Conditions

Stop after the no-new-runtime candidate-surface gate and report/master-plan
updates. If no surface can be promoted, name the smallest next evidence-bearing
frontier. Do not run posterior/MCMC or counterfactual runtime inside D215.
