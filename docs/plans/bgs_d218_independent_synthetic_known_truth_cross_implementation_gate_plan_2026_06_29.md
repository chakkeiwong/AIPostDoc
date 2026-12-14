# BGS D218 Independent Synthetic Known-Truth Cross-Implementation Gate Plan

## Objective

Decide whether the independent synthetic-data or known-truth committee blocker
can be closed after D213's clean Dynare selected-point harness, or whether it
must remain open with exact missing rows.

D218 works backward from the committee-submission gate. The question is not
whether any synthetic diagnostics exist. The question is whether pydsge and
Dynare together provide a committee-defensible validation package for the
current candidate surface.

## Skeptical Plan Audit

Audit verdict: pass for an evidence-classification and bounded rerun gate.

Risks checked:

- Wrong baseline: use the current six-blocker ledger after D216 and the D213
  clean harness, not the older D208 dirty-teardown limitation alone.
- Proxy drift: selected-point pydsge-Dynare likelihood parity is code-bridge
  evidence, not posterior or publication-grade known-truth validation.
- Hidden assumption: the limited B16 bridge is not the selected final BGS
  candidate after D215.
- Environment mismatch: pydsge counterfactual/synthetic scripts that need
  `emcwrap` must use `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python`;
  D213/D139A Dynare harness reruns may use the default Python environment if
  their prior bounded scripts do.
- Artifact mismatch: D218 must produce a human-readable validation matrix and
  blocker update, not only rerun logs.
- Stop condition: if final candidate, posterior/equivalent validation, or
  independent end-to-end regeneration remains missing, do not call the
  synthetic blocker closed.

## Evidence Contract

Question: Do the current pydsge and Dynare synthetic/known-truth artifacts close
the independent synthetic-data or known-truth committee blocker?

Baseline/comparator:

- D198 scale-consistent synthetic truth repair;
- D209 accepted-amplitude known-truth protocol;
- D210 existing-evidence classification under D209;
- D213 clean Dynare selected-point harness;
- D215 final-candidate surface decision gate;
- D216 six-blocker ledger.

Primary pass criterion:

- The blocker can close only if a selected final candidate surface exists, the
  accepted-amplitude DGP and truth vector are explicit, pydsge evaluates the
  relevant synthetic points finitely, Dynare independently reproduces the
  relevant likelihood objects cleanly, and posterior or accepted-equivalent
  known-truth validation has passed under a declared protocol.

Veto diagnostics:

- no selected final candidate surface;
- only limited-B16 bridge validation exists;
- selected-point replay is treated as end-to-end independent pipeline closure;
- posterior or accepted-equivalent known-truth validation is absent;
- pydsge-Dynare residual exceeds declared tolerance;
- Dynare clean harness cannot be rerun or returns nonzero;
- shock-scale or measurement-covariance contract is inconsistent.

Explanatory diagnostics:

- current evidence matrix split by pydsge evidence, Dynare evidence, and
  cross-software evidence;
- blocker-update table;
- exact next source-backed/runtime nodes.

Nonclaims:

- no final BGS truth;
- no committee-readiness claim;
- no publication-grade posterior claim;
- no source YAML/data/model edits;
- no full-amplitude validation claim.

## Required Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_2026_06_29/run/d218_independent_synthetic_known_truth_cross_implementation_gate.py`
- `run/d218_synthetic_known_truth_evidence_matrix.tsv`
- `run/d218_committee_blocker_update.tsv`
- `run/d218_independent_synthetic_known_truth_cross_implementation_gate_result.json`
- `d218_phase_result.md`
- `d218_gap_ledger_update.md`
- `senior_pi_readout_d218.md`
- master-program update.

## Planned Bounded Commands

Rerun D213 clean selected-point harness:

```text
python3 docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_harness.py
```

Run D218 classifier:

```text
python3 docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_2026_06_29/run/d218_independent_synthetic_known_truth_cross_implementation_gate.py
```

If the classifier shows that pydsge-side D198 or D210 result artifacts are
missing or stale, rerun the relevant bounded script with the BGS pydsge
environment before interpreting the gate.

## Stop Conditions

Stop after the D218 gate writes its decision package and the master-program
update. Do not run posterior/MCMC, edit source model/data/YAML files, or make
final validation claims unless the evidence matrix passes every primary row.
