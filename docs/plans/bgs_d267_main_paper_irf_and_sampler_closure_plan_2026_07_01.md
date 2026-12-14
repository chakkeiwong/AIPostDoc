# BGS D267 Main-Paper IRF And Sampler Closure Plan

Date: 2026-07-01

## Objective

Close the next committee-visible published-results gaps after D266:

- attempt package-local author-path regeneration of main-paper Figure 4 and
  Figure 5 from the captured author `irfs1.py` and `irfs2.py` semantics;
- preserve generated graph artifacts or precise runtime blockers;
- write a precise no-sampler certificate for exact Tables 1--2 regeneration if
  `bgs_final0_sampler.h5` remains absent from the captured public author
  package;
- update the D176 monograph only after evidence exists.

## Skeptical Plan Audit

- Wrong baseline risk: use the official RES main paper objects and captured
  author scripts, not local restricted-candidate IRFs.
- Proxy metric risk: author-path IRF regeneration is not independent Dynare
  validation, exact OBC validation, or proof that the printed appendix is
  complete.
- Hidden dependency risk: `irfs1.py` and `irfs2.py` depend on the historical
  pydsge/grgrlib stack, posterior/prior draw access through
  `bgs_final0_meta.npz`, and possibly runtime features not exercised by the
  D266 counterfactual path.
- Runtime risk: full draw counts are 2,000 prior plus 2,000 posterior IRFs for
  Figure 4 and 1,000 posterior IRFs for Figure 5. The script should record a
  partial/probe blocker if the full path is too slow or fails, rather than
  calling the figure replicated.
- File-integrity risk: do not write into the captured author output directory.
  All generated artifacts must be package-local to D267.
- Table risk: stored-draw comparison is not exact `mcmc_summary()` table
  regeneration. The missing official sampler must be certified separately.

Audit result: proceed with a package-local D267 runtime script and explicit
nonclaim boundaries.

## Evidence Contract

Question: Can the current captured author package regenerate main-paper
Figure 4 and Figure 5, and can exact Tables 1--2 regeneration proceed?

Baseline:

- D266 regenerated Figures 1--3 and compared Tables 1--2 using stored draws.
- D266 did not run Figure 4, Figure 5, or exact sampler-backed table
  regeneration.

Primary pass criteria:

- Figure 4 pass: package-local PDF/PNG exists for the author-path private
  security purchase IRF, with a manifest and status row.
- Figure 5 pass: package-local PDF/PNG exists for the author-path
  `sigma_c`/portfolio-adjustment comparison IRF, with a manifest and status
  row.
- Table sampler pass: either `bgs_final0_sampler.h5` is found in the captured
  author package and exact `mcmc_summary()` can be attempted under a separate
  contract, or a no-sampler certificate records its absence and the distinction
  from stored-draw comparison.

Veto diagnostics:

- any Figure 4 or Figure 5 claim without a generated graph or precise blocker;
- any exact table-regeneration claim without `bgs_final0_sampler.h5`;
- any structural validation claim from author-path graph regeneration alone;
- any output written into the captured author output directory.

Explanatory diagnostics:

- runtime status JSON;
- figure status TSV;
- artifact manifest;
- no-sampler certificate;
- generated PDFs/PNGs when available.

Nonclaims:

- no independent Dynare replication of the published IRFs;
- no full paper replication;
- no appendix-wide replication;
- no exact OBC validation;
- no final BGS truth claim.

## Planned Artifacts

Directory:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d267_main_paper_irf_and_sampler_closure_2026_07_01/`

Expected files:

- `run/d267_main_paper_irf_and_sampler_closure.py`
- `run/d267_main_paper_irf_and_sampler_result.json`
- `run/d267_main_paper_figure45_status.tsv`
- `run/d267_artifact_manifest.tsv`
- `no_sampler_certificate.md`
- `generated_figures/figure4_author_path_irfs_prior_qek.pdf`
- `generated_figures/figure4_author_path_irfs_prior_qek.png`
- `generated_figures/figure5_author_path_sigma_c_irf.pdf`
- `generated_figures/figure5_author_path_sigma_c_irf.png`

## Execution Steps

1. Create the D267 package directory and package-local runtime script.
2. Run a small import/model-load probe if needed.
3. Run Figure 4 and Figure 5 author-path regeneration with the captured public
   author objects.
4. If runtime fails, record exact error and blocker; do not overclaim.
5. Write no-sampler certificate for exact Tables 1--2 if the official sampler
   remains absent.
6. Patch D176 monograph with generated figures/status or precise blockers and
   rebuild PDF.

## Execution Close Record

Date: 2026-07-01

Skeptical post-run audit:

- The exact author sampler file `bgs_final0_sampler.h5` is absent from the
  captured public package and has no exact-name hit under the active corpus.
  Therefore exact `mcmc_summary()` regeneration of Tables 1--2 and Appendix N
  traceplots remains blocked.
- A full intended 2,000/2,000/1,000 draw Figure 4--5 run began to spend time
  in repeated pydsge worker-pool setup and did not provide proportionate new
  evidence for the committee draft. It was stopped after package-local status
  artifacts existed.
- A bounded medium run completed cleanly in about 35 seconds:
  Figure 4 used 20 prior and 20 stored public posterior draws; Figure 5 used
  10 stored public posterior draws.
- The posterior source for these figures is `bgs_final0_res.npz`, not the
  missing sampler-backed `get_par('posterior')` route.

Artifacts produced:

- `run/d267_main_paper_irf_and_sampler_result.json`
- `run/d267_main_paper_figure45_status.tsv`
- `run/d267_artifact_manifest.tsv`
- `no_sampler_certificate.md`
- `generated_figures/figure4_author_path_irfs_prior_qek.pdf`
- `generated_figures/figure4_author_path_irfs_prior_qek.png`
- `generated_figures/figure5_author_path_sigma_c_irf.pdf`
- `generated_figures/figure5_author_path_sigma_c_irf.png`

Verdict:

`D267_COMPLETED_WITH_BOUNDED_AUTHOR_PATH_FIGURE45_ARTIFACTS_AND_NO_SAMPLER_CERTIFICATE`

Allowed claim:

The captured public author package can execute bounded Figure 4 and Figure 5
style impulse-response graph paths using stored public posterior draws, and the
exact sampler-backed table path is blocked by a missing sampler artifact.

Forbidden claim:

This is not exact sampler-backed Figure 4--5 reproduction, not formal visual
matching to the rendered RES figures, not independent Dynare IRF validation,
not Appendix N traceplot regeneration, and not a final BGS replication claim.
