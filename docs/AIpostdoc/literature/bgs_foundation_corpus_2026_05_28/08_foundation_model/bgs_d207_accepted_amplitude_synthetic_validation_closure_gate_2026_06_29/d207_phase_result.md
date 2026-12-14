# D207 Phase Result: Accepted-Amplitude Synthetic Validation Closure Gate

Verdict: `D207_SYNTHETIC_VALIDATION_CLOSURE_GATE_FAIL_BLOCKER_OPEN`

D207 keeps the independent synthetic-data/known-truth committee blocker open. The accepted-amplitude lane is real and useful: scale 0.15 is the highest accepted finite/no-flag synthetic amplitude under the tested simulator route, the scale-consistent truth dominates the previous recovery points, and selected pydsge-Dynare likelihood replays agree tightly. But the current code surface is still limited/nonfinal, the Dynare path is selected-point replay with teardown warnings, and no posterior or accepted equivalent known-truth validation has been run for a selected final candidate.

Closure matrix:

| condition | status | evidence | missing or next |
| --- | --- | --- | --- |
| selected final candidate declared | FAIL | D204 decision says limited B16 code surface is real but not final BGS model | select or certify the final candidate surface before closing synthetic validation |
| package-local pydsge candidate surface exists | PASS | D204 maps the copied pydsge YAML/data surface | none if the limited-surface claim is retained |
| package-local Dynare candidate surface exists | PARTIAL | D204 maps Dynare replay mod; D198 objective extraction returns codes ['-11'] after printing values | remove or explain Dynare teardown return code before publication-grade automation claims |
| accepted-amplitude DGP and shock scale declared | PASS | highest accepted scale=0.15; scale 0.15 accepted 3/3; scale >=0.2 rejected 15 | none for accepted-amplitude lane; full-amplitude validation remains unavailable |
| measurement covariance contract declared | PASS | D203/D206 require same fixed measurement covariance across pydsge and Dynare | carry the fixed-R contract into any final validation run |
| scale-consistent truth vector declared and favored over prior recovery points | PASS | min scale-consistent truth gain=8.98546888664 per obs; mean=9.06328834202; D196 beats=0; D197 beats=0 | carry the scale-consistent truth vector into the final validation protocol |
| pydsge-Dynare same-object selected-point replay | PASS | 12 selected replays; worst likelihood residual=0.000108556691885 | retain selected-point replay as code-bridge evidence; do not promote it to posterior validation |
| declared recovery criterion | PARTIAL | D206 lists the need for a recovery criterion, but no committee-accepted posterior/equivalent threshold is executed | declare tolerance, targets, sample ladder, seeds, and diagnostic vetoes for the selected final candidate |
| posterior or accepted equivalent known-truth validation | FAIL | D206 explicitly records no publication-grade synthetic recovery and no posterior/MCMC validity | run bounded publication-grade recovery/posterior protocol or write an accepted infeasibility certificate |
| committee-report nonclaims are explicit | PASS | D203/D206 forbid validation-closure language and D206 records nonclaims | retain these nonclaims in the monograph until closure rows pass |

Nonclaims:
- no publication-grade synthetic recovery
- no posterior/MCMC validity
- no final BGS truth
- no committee submission readiness
- no full-amplitude B16 DGP certification

Machine-readable matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d207_accepted_amplitude_synthetic_validation_closure_gate_2026_06_29/run/d207_synthetic_validation_closure_matrix.tsv`.
Machine-readable result: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d207_accepted_amplitude_synthetic_validation_closure_gate_2026_06_29/run/d207_accepted_amplitude_synthetic_validation_closure_gate_result.json`.
