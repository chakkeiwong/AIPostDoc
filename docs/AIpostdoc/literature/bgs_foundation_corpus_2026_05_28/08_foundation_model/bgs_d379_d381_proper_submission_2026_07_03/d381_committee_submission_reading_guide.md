# D381 Committee Submission Reading Guide

Date: 2026-07-03 HKT

Read the report as a restricted active-lambda forensic reconstruction, not as
a final full-BGS replication. The positive claim is that the selected
restricted surface is documented, has bounded pydsge--Dynare support on
declared objects, and is packaged with exact nonclaims.

Suggested reading order:

1. Start with the introduction and final verdict. These explain the target:
   reconstruction, code comparison, and claim-boundary setting.
2. Read the foundation chapters only as much as needed to understand the model
   spine: Smets--Wouters, Gertler--Karadi, OccBin/efficient OBC, and the BGS
   deltas.
3. Read the BGS delta and ambiguity chapters for the mathematical reasons the
   paper cannot be treated as a self-executing model file.
4. Read the code and replication chapters for the active-lambda surface, the
   pydsge--Dynare bridge, and the published-object replay.
5. Read the final verdict and the D379--D381 hardening addendum before drawing
   any conclusion about what has or has not been replicated.

The central evidence artifacts are:

- Lane matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/run/d379_d381_lane_matrix.tsv`
- OBC certificate: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/d379_obc_effect_size_no_go_or_pass_certificate.md`
- Posterior/synthetic hardening table: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/run/d380_posterior_synthetic_hardening.tsv`
- Artifact manifest: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/run/d381_submission_artifact_manifest.tsv`
- Git-tracking review: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/run/d381_git_tracking_review.tsv`
- No-overclaim audit: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/d381_final_no_overclaim_audit.md`

The committee should not infer:

- final full-BGS model recovery;
- publication-grade posterior convergence;
- exact structural OBC validation of the official policy masks;
- independently regenerated structural QE/CBL effect sizes;
- clean known-DGP recovery from the synthetic checks;
- a claim that the published paper is wrong.
