# D218 Phase Result: Independent Synthetic Known-Truth Cross-Implementation Gate

Verdict: `D218_SYNTHETIC_KNOWN_TRUTH_BLOCKER_NARROWED_NOT_CLOSED`

D218 narrows but does not close the independent synthetic-data/known-truth committee blocker. The important positive change is that D213 now provides a clean Dynare selected-point replay: all twelve selected synthetic likelihood points return code 0, have Dynare info0=0, and keep the pydsge-Dynare likelihood residual below 1e-3. Together with D198/D210, this supports a limited-B16 accepted-amplitude code bridge. It still cannot certify committee validation because D215 says no final BGS candidate surface is selected, the evidence is selected-point rather than end-to-end final-surface regeneration, and posterior or accepted-equivalent known-truth validation remains absent.

Evidence matrix:

| row | status | evidence | next needed |
| --- | --- | --- | --- |
| selected final candidate surface | FAIL | D215 verdict=D215_NO_CURRENT_SURFACE_PROMOTABLE_TO_FINAL_BGS_CANDIDATE; selected_final_candidate_exists=False | select and defend final BGS candidate surface |
| accepted-amplitude DGP and scale-consistent truth | PASS | D198 samples=3; parity_pass=True; worst residual=0.000108557 | none for limited-B16 accepted-amplitude lane |
| pydsge deterministic recovery preflight | PASS | D210 deterministic_preflight_pass=True; D196 beats=0; D197 beats=0 | none for deterministic preflight |
| clean Dynare selected-point replay | PASS | D213 rows=12; all_rows_ok=True; worst pydsge-Dynare residual=0.00010993 | none for selected-point replay |
| independent end-to-end synthetic regeneration | PARTIAL | D198/D213 cover selected points and preserved synthetic samples; no single final-surface end-to-end regeneration-to-validation command is accepted. | single final-surface pipeline from DGP through pydsge and Dynare likelihood/recovery outputs |
| posterior or accepted-equivalent known-truth validation | FAIL | D210 posterior/equivalent row status=FAIL | execute bounded posterior/equivalent known-truth validation protocol or write accepted infeasibility certificate |

Committee blocker update:

| blocker | status after D218 | next needed |
| --- | --- | --- |
| independent synthetic-data or known-truth validation | open | select and defend final BGS candidate surface; single final-surface pipeline from DGP through pydsge and Dynare likelihood/recovery outputs; execute bounded posterior/equivalent known-truth validation protocol or write accepted infeasibility certificate |
| independent end-to-end regeneration pipeline | partial | build single final-surface command or documented pipeline after final candidate selection |
| publication-grade posterior evidence | open | posterior or accepted-equivalent validation after final surface decision |

Nonclaims: no final BGS truth, no committee-readiness claim, no publication-grade posterior claim, no source YAML/data/model edits, and no full-amplitude validation claim.
