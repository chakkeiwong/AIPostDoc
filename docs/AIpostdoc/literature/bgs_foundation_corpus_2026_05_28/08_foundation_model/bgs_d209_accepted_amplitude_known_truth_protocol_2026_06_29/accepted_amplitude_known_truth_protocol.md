# Accepted-Amplitude Known-Truth Validation Protocol

Decision: `protocol_ready_for_bounded_runtime_preflight_not_validation_closure`

Purpose: define how a later accepted-amplitude synthetic validation run
would be judged. This protocol does not itself validate the BGS model.

Candidate scope:

- The current executable surface is the limited B16 package-local bridge.
- The protocol can be executed on that surface as a bridge validation.
- It cannot certify the final BGS model until the final candidate surface is selected.

Data-generating process:

- Generate synthetic observations from the selected candidate equations and observation map.
- Use accepted shock amplitude `0.15` unless a later amplitude-feasibility ladder accepts a higher scale.
- Draw structural shocks with standard deviation `0.15` times the corresponding source shock standard deviation.
- Use the explicit shock-to-parameter map, for example `e_i -> sig_i`, `e_r -> sig_r`, and `e_z -> sig_z`.
- Add measurement-error draws from the same fixed measurement covariance used by both likelihood evaluators.

Truth vector:

- The truth vector must be scale-consistent: shock standard deviations in the declared truth equal the shock scale used to generate residuals.
- Non-shock structural parameters use the selected candidate's declared parameter vector.

Sample ladder:

- Minimum diagnostic ladder: three seeds at the accepted amplitude and at least the existing 372/372/744 observation pattern.
- Promotion ladder: add more seeds and at least one longer sample before any publication-grade claim.
- Full-amplitude claims are forbidden unless a later simulator route accepts a full-amplitude ladder.

Target objects:

- Required primary targets are the scale-consistent truth vector and economically grouped objects: policy response, active shock standard deviations, inflation/trend means, and selected state-space likelihood values.
- Optional secondary targets are posterior intervals and economic impulse/counterfactual summaries, only after the mechanics and recovery rows pass.

Pass/fail standard for a bounded runtime preflight:

- pydsge must evaluate the scale-consistent truth and all declared comparison points finitely.
- Dynare must reproduce selected likelihood objects within `1e-3` log-likelihood units, or a dirty-teardown limitation must be explicitly isolated as in D208.
- A deterministic recovery preflight passes only if declared local/profile comparison points do not beat the scale-consistent truth on all tested seeds.
- A posterior/equivalent validation pass requires a separate plan with posterior or accepted-equivalent diagnostics; this protocol alone cannot supply that pass.

Veto diagnostics:

- wrong or implicit shock-to-parameter map;
- full-sigma truth used for low-amplitude generated shocks;
- measurement covariance rebuilt from synthetic data rather than fixed across implementations;
- pydsge-Dynare likelihood residual above tolerance without explanation;
- Dynare dirty teardown treated as clean automation;
- posterior or recovery claim made without declared tolerances and seeds;
- final-candidate claim made while the candidate remains limited B16.

Artifact contract:

- local input files, synthetic data files, generated mode/truth vectors, pydsge logs, Dynare logs, comparison TSV, result JSON, and report-ready interpretation must all be preserved.
- The report must state exactly which candidate surface was tested and which claims remain nonclaims.

Completeness matrix:

| requirement | status | execution implication |
| --- | --- | --- |
| candidate scope | PARTIAL | Can guide limited-bridge validation, not final BGS validation. |
| accepted amplitude and DGP | PASS | Runtime preflight should use scale 0.15 unless a higher scale is later accepted. |
| shock-to-parameter map | PASS | Prevents recurrence of the D191-D192 generator bug. |
| fixed measurement covariance | PASS | Prevents recurrence of the D171 covariance-object mismatch. |
| scale-consistent truth vector | PASS | Prevents recurrence of the D198 full-sigma truth mismatch. |
| sample ladder | PASS | Makes finite-sample claims reproducible and comparable. |
| target objects and tolerances | PASS | Turns recovery from vague language into testable rows. |
| cross-software requirement | PARTIAL | Dynare supports selected likelihood checks but cannot yet close clean automation. |
| posterior or equivalent validation rule | PARTIAL | D209 can define the need but cannot execute it. |
| nonclaim boundary | PASS | Avoids overclaiming. |

Nonclaims:

- no posterior/MCMC validity;
- no final BGS truth;
- no committee submission readiness;
- no publication-grade synthetic recovery;
- no full-amplitude B16 DGP certification.
