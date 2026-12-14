# D209 Phase Result: Accepted-Amplitude Known-Truth Protocol

Verdict: `D209_PROTOCOL_READY_FOR_BOUNDED_RUNTIME_PREFLIGHT_NOT_VALIDATION_CLOSURE`

D209 defines a usable accepted-amplitude known-truth protocol for a later bounded runtime preflight on the limited B16 bridge. It upgrades the recovery-criterion row from vague to protocol-ready, but it does not close validation: the candidate surface is still nonfinal, Dynare clean automation is still partial after D208, and no posterior or accepted equivalent known-truth validation has been run.

Protocol completeness matrix:

| requirement | status | statement |
| --- | --- | --- |
| candidate scope | PARTIAL | Current executable scope is limited B16; final-candidate caveat is mandatory. |
| accepted amplitude and DGP | PASS | Use scale 0.15 accepted-amplitude DGP. |
| shock-to-parameter map | PASS | Explicitly require map such as e_i -> sig_i, e_r -> sig_r, e_z -> sig_z. |
| fixed measurement covariance | PASS | Use fixed measurement covariance in both pydsge and Dynare. |
| scale-consistent truth vector | PASS | Declare shock standard deviations at the same scale used in generated residuals. |
| sample ladder | PASS | Require at least three seeds and the 372/372/744 observation pattern for preflight. |
| target objects and tolerances | PASS | Primary targets are truth vector, grouped policy/shock/mean parameters, and likelihood objects; selected likelihood residual tolerance is 1e-3. |
| cross-software requirement | PARTIAL | pydsge-Dynare selected likelihood parity is required; D208 dirty teardown must be reported. |
| posterior or equivalent validation rule | PARTIAL | A separate runtime plan must choose posterior diagnostics or an accepted deterministic equivalent. |
| nonclaim boundary | PASS | Protocol readiness is not validation closure or committee readiness. |

Nonclaims: no posterior validity, no final BGS truth, no committee readiness, no publication-grade synthetic recovery.

Protocol memo: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d209_accepted_amplitude_known_truth_protocol_2026_06_29/accepted_amplitude_known_truth_protocol.md`.
Matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d209_accepted_amplitude_known_truth_protocol_2026_06_29/run/d209_protocol_completeness_matrix.tsv`.
Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d209_accepted_amplitude_known_truth_protocol_2026_06_29/run/d209_accepted_amplitude_known_truth_protocol_result.json`.
