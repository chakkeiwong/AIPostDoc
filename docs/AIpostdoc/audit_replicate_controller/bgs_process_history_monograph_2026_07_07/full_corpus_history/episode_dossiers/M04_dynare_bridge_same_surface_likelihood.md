# M04 Dynare Bridge And Same-Surface Likelihood Lane

Dossier status: `batch1_dossier`

Macro episode: `M04`

## Objective

Explain how Dynare became a comparison instrument for the BGS reconstruction,
and why same-surface agreement was useful but not a global proof.

## Starting Belief

The project needed an independent executable witness. Dynare was attractive
because it could represent DSGE structure, check selected points, and compare
against pydsge when both implementations were forced onto a declared surface.

## Key Artifacts Inspected

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d330_active_lambda_dynare_same_parameter_replay_2026_07_02/senior_pi_readout_d330.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01/senior_pi_readout_d280.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d334_same_surface_prefix_path_consistency_2026_07_02/senior_pi_readout_d334.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d253_shock_variance_likelihood_geometry_audit_2026_06_30/senior_pi_readout_d253.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d208_dynare_teardown_returncode_localizer_2026_06_29/senior_pi_readout_d208.md`

## What Happened

D208 reproduced a selected objective exactly in package-local variants, but
the Dynare call returned `-11` before the post-Dynare marker. That made the
objective extractable and numerically stable, while keeping the automation
pipeline partial.

D280 repaired a lower-level Dynare route enough that it exited cleanly and
matched the pydsge likelihood within the inherited tolerance. This was a
preflight result, not final scientific replication.

D334 later found close pydsge and lag-aware Dynare/OccBin agreement on the
last standard non-periodic prefix. All common variables passed the loose
`1e-2` gate, while the strict `1e-6` exactness gate stayed open. This turned a
possible large mismatch into a small strict residual.

D330 is the cautionary counterweight: patching the active-lambda Dynare
parameter surface did not produce finite usable branches under bounded
Dynare/OccBin runtime. D253 also showed why likelihood and variance geometry
could not be read too quickly: lower-sigma winners were likelihood-driven, but
not all directly matched lower raw realized shock variance. Posterior-equivalent
validation was still required.

## Result

The Dynare bridge supported the restricted reconstruction by providing
same-surface checks and selected-point likelihood agreement. It did not prove
global pydsge-Dynare equivalence, did not make every Dynare/OccBin branch
usable, and did not settle posterior geometry.

## Failure Or Success Mechanism

The success mechanism was narrow matching: compare the same candidate, same
data, same observables, and same parameter vector.

The failure mechanism was scope creep. A selected-point or prefix match can
become rhetorically too strong if it is described as a theorem about two whole
likelihood functions or solvers.

## Lesson Recorded

Cross-implementation agreement is strongest when it is local, named, and
auditable. The report must say exactly which surface and parameter point agree,
which gate passed, which strict gate remains open, and which comparisons were
not run.

## Later Obedience Or Violation

D447 obeyed this lesson by adding reader-facing language that the
pydsge-Dynare bridge is a fixed-parameter accounting diagnostic, not a
function-level proof. Earlier drafts risked sounding stronger than the evidence
allowed.

## Claims Not Made

- This dossier does not claim all Dynare branches run.
- It does not claim global likelihood equivalence.
- It does not claim exact OccBin/OBC validation.
- It does not claim Dynare independently proves final BGS truth.
