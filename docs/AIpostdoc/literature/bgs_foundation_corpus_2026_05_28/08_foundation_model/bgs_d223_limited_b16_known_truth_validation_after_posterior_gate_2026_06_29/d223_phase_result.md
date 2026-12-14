# D223 Phase Result: Limited-B16 Known-Truth Validation After Posterior Gate

Verdict: `D223_SYNTHETIC_KNOWN_TRUTH_NARROWED_TARGET_CLASS_TRANSFER_REJECTED`

D223 keeps the independent synthetic-data/known-truth blocker open while narrowing it. The limited-B16 deterministic known-truth preflight and clean selected-point pydsge-Dynare replay pass, and D221/D222 now accept empirical limited-B16 posterior interpretation. But those are different target classes: empirical posterior interpretation cannot be transferred into generated-data known-truth posterior recovery without a generated-data posterior/equivalent validation object.

Closure matrix:

| condition | status | evidence | next needed |
| --- | --- | --- | --- |
| limited-B16 surface of record | PASS | surface=limited B16 bridge | none |
| accepted-amplitude DGP and scale-consistent truth | PASS | D198 parity=True; D196 beats=0; D197 beats=0 | none |
| clean pydsge-Dynare selected-point replay | PASS | D213 rows=12; worst residual=0.00010992994339176221 | none |
| empirical limited-B16 posterior interpretation | PASS | D221 interpretation=True; D222 append-only=True | none |
| target-class transfer from empirical posterior to synthetic known truth | FAIL | D222 accepts append-only equivalence for empirical limited-B16 posterior interpretation only; it does not run posterior/equivalent validation on generated data. | run or certify a generated-data posterior/equivalent validation target |
| single end-to-end validation pipeline | PARTIAL | D198/D213 preserve samples and selected-point replays, but no single accepted command goes from DGP to pydsge/Dynare recovery/posterior validation outputs. | build single package-local limited-B16 accepted-amplitude validation pipeline |
| known-truth posterior or accepted-equivalent validation | FAIL | No generated-data posterior/equivalent validation has been run after D221/D222. | bounded generated-data posterior/equivalent validation or accepted infeasibility certificate |
| final BGS candidate scope | FAIL | Limited B16 is still surface of record, not selected final BGS model. | final candidate decision or explicit limited-surface-only report boundary |

Committee blocker update:

| blocker | status after D223 | next needed |
| --- | --- | --- |
| independent synthetic-data or known-truth validation | narrowed, still open | generated-data posterior/equivalent validation or accepted infeasibility certificate; single end-to-end pipeline |
| publication-grade posterior evidence | closed only for limited-B16 empirical interpretation | final-candidate scope decision remains |
| final candidate model and matched code surface | open | final surface decision or limited-surface-only report boundary |

Nonclaims: no final BGS truth, no full-amplitude validation, no synthetic posterior recovery claim, no committee-readiness claim.