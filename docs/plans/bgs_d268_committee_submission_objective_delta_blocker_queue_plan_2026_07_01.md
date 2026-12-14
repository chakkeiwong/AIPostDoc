# BGS D268 Committee-Submission Objective-Delta Blocker Queue Plan

Date: 2026-07-01

## Objective

Upgrade the D176 restricted BGS package toward a real committee-submission
candidate by closing or certifying the live committee blockers with objective
reader-facing or executable deltas.

This plan is not allowed to finish by merely summarizing existing artifacts.
Every completed lane must produce at least one of:

- new reader-facing TeX/PDF body content;
- new figure/table comparison evidence;
- new runnable code diagnostic;
- new derivation or source-code alignment evidence;
- a true-blocker certificate based on actual inspection.

The overall BGS project goal may be marked complete only if final report/code
gates pass. Otherwise D268 must close as a phase result and explicitly state
that the overall goal remains open.

## Live Blocker Queue

1. Formal rendered comparison of regenerated main-paper Figures 1--5 against
   the official RES main-paper PDF.
2. Tables 1--2 exact sampler-backed regeneration or durable no-sampler
   certificate, with the stored-draw comparison kept separate.
3. Appendix object triage beyond Appendix C: appendix tables, appendix figures,
   traceplots, robustness objects, and what each object would require.
4. Full-BGS active-liquidity/final-surface decision: paper-shadow restricted
   surface versus positive-liquidity or restored active-liquidity surfaces.
5. Matched pydsge--Dynare final-surface implementation and likelihood/mechanics
   evidence for the surface being claimed.
6. Exact OBC validation or accepted approximation/impossibility certificate for
   official counterfactual masks and effect sizes.
7. Committee-readable final report prose: no D-number-only claims, no
   artifact-count progress claims, clear derivation-to-code-to-result logic.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | Use the official RES main-paper and appendix PDFs supplied by the PI as the source baseline. Generated author-path figures are comparators, not truth. |
| proxy metric | Image similarity, figure existence, stored-draw rows, and short diagnostics are evidence only for their declared lane. They cannot certify full BGS truth, exact OBC validation, or publication-grade replication. |
| missing stop conditions | Stop only if final gates pass or all live lanes are resolved/certified/blocked by true senior-PI, source, permission, or runtime boundaries. Single-lane success does not close the goal. |
| unfair comparison | Rendered official figures and generated figures may differ in fonts, captions, margins, rasterization, and line thickness. Comparison must isolate plotted content where feasible and label qualitative or bounded status honestly. |
| hidden assumption | Any crop box, page assignment, generated-figure source, draw count, or sampler substitute must be recorded. |
| stale context | D267 says Figures 4--5 are bounded author-path diagnostics and Tables 1--2 exact route is blocked by a missing sampler. D268 must preserve that boundary. |
| meaningless artifact risk | A rebuilt PDF without body delta, a new plan, or a governance note alone does not count as progress. |

Audit verdict: proceed with lane 1 first because it can produce a concrete
published-figure comparison dossier and a reader-facing report patch. If lane 1
reveals that generated figures are not comparable, record that as a precise
blocker and continue to the next lane.

## Evidence Contract For Lane 1

Scientific/engineering question:

Can the regenerated main-paper Figures 1--5 be compared against the official
rendered RES main-paper figures in a way that improves the committee report
from "figures exist" to "the comparison status is explicit"?

Baseline/comparator:

- Official main paper:
  `docs/A Structural Investigation of Quantitative Easing RES Boehl(24).pdf`
- Generated Figures 1--3:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/generated_figures/`
- Generated Figures 4--5:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d267_main_paper_irf_and_sampler_closure_2026_07_01/generated_figures/`

Primary pass/fail criterion:

- For each main-paper figure, create a row that states official page, generated
  artifact path, comparison method, result status, and nonclaim boundary.
- If visual or numeric comparison is infeasible, record the concrete reason and
  what source or artifact would be needed.
- Patch the monograph so a committee reader sees the comparison status without
  reading the sidecar package.

Veto diagnostics:

- Claiming a match without inspecting the official rendered PDF.
- Treating bounded Figure 4--5 stored-draw diagnostics as exact sampler-backed
  reproduction.
- Treating image similarity as structural validation.
- Ignoring visible mismatch if the generated figure differs from the official
  plotted object.

Explanatory diagnostics:

- Rendered page crops;
- generated figure renders;
- image dimensions and similarity metrics after coarse normalization;
- visual-inspection notes.

Nonclaims even if lane 1 passes:

- no exact sampler-backed Tables 1--2;
- no full appendix replication;
- no exact OBC validation;
- no final full-BGS model;
- no publication-grade paper replication.

Artifact directory:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d268_committee_submission_objective_delta_blocker_queue_2026_07_01/`

## Initial Execution Steps

1. Render official main-paper pages and generated Figures 1--5 into a
   package-local comparison directory.
2. Locate official Figures 1--5 by page text and visual crop.
3. Produce comparison crops and a comparison-status table.
4. Patch Chapter 12 of the D176 monograph with the comparison status and
   explicit nonclaims.
5. Rebuild the PDF and refresh text extract.
6. Write a D268 phase result stating objective delta, open blockers, and next
   lane.

## Execution Status After Lanes 1--3

Lane 1 produced a rendered official-figure comparison dossier for main-paper
Figures 1--5 and patched the monograph with the comparison status. Figures
1--3 support object-level author-path replay. Figures 4--5 remain bounded
stored-draw diagnostics rather than exact sampler-backed reproduction.

Lane 2 corrected the Tables 1--2 blocker. The earlier no-sampler certificate
is only a local-corpus certificate. The author README lists a public
`bgs_final0_sampler.h5` URL, and a bounded HEAD probe found a reachable
445,401,808-byte file. Exact table regeneration is therefore pending
authorized large-file capture, hash inspection, and rerun; it is not blocked
by public unavailability.

Lane 3 triaged the official 60-page appendix beyond Appendix C. The appendix
blocker is now concrete: baseline posterior and convergence objects, benchmark
mechanism figures and shock-scaling formulas, and robustness/extension
objects each need specific regeneration or blocker rows.

## Evidence Contract For Lane 4

Scientific/engineering question:

Can the current evidence select a final full-BGS surface, or only declare a
restricted committee-report surface while leaving active liquidity/full-BGS
blocked?

Baseline/comparator:

- D242 active-CBL five-object contract;
- D246 paper-shadow-omission runtime preflight;
- D247 restricted-surface comparison and promotion gate;
- D255 accepted-equivalent synthetic standard;
- D258 restricted D246 two-replicate posterior diagnostic;
- D260 restricted D246 committee-scope pass.

Primary pass/fail criterion:

- Produce a sidecar decision record that states the current surface of record,
  the status of active-liquidity/full-BGS restoration, and the exact evidence
  needed to supersede the restricted surface.
- Patch the monograph so a committee reader can understand the surface decision
  without opening the D242--D260 sidecars.

Veto diagnostics:

- Calling restricted D246 the final BGS model.
- Treating a boundary or covariance problem as solved by sampler stabilization
  without a five-object CBL model decision.
- Treating D258 posterior diagnostics or D255 accepted-equivalent synthetic
  evidence as transferable to an unbuilt active-liquidity/full-BGS surface.

Nonclaims even if lane 4 passes:

- no final full-BGS model;
- no active-CBL repair;
- no posterior or OBC validation for an active-liquidity candidate;
- no proof that liquidity effects are zero;
- no accusation that the published paper is wrong.

## Evidence Contract For Lane 5

Scientific/engineering question:

What matched pydsge--Dynare implementation evidence exists for the surface
being claimed in the committee package?

Baseline/comparator:

- D246 restricted paper-shadow pydsge YAML and Dynare `.mod` artifacts;
- D139A limited-B16 predecessor bridge;
- any current code-evidence index or objective-accounting tables.

Primary pass/fail criterion:

- Create or refresh a concise implementation-evidence record that separates
  restricted D246 matched-code evidence from unavailable full-BGS matched-code
  evidence.
- Patch the report only if it contains stale or ambiguous implementation
  language.

Veto diagnostics:

- Describing package-local copies as upstream pydsge repairs.
- Claiming matched code for a full-BGS surface that has not been selected and
  built.

## Evidence Contract For Lane 6

Scientific/engineering question:

Does the current OBC evidence certify exact official-mask validation, certify
an accepted approximation, or only support an impossibility/nonacceptance
certificate for the present package?

Baseline/comparator:

- D261 official-mask timing-shift exact-OBC probe;
- D262 report integration;
- D263 OBC approximation nonacceptance certificate;
- current monograph OBC sections.

Primary pass/fail criterion:

- Produce a concise OBC decision record or certify that the existing record is
  already current.
- Patch the monograph only if exactness, approximation acceptance, or
  nonacceptance language is stale.

Veto diagnostics:

- Treating finite flagged paths as exact structural lower-bound validation.
- Treating stored-output replay as an accepted approximation-error standard.

## Evidence Contract For Lane 7

Scientific/engineering question:

Can the report be made more committee-readable without hiding the limits of
the evidence?

Primary pass/fail criterion:

- Replace residual artifact-count or D-number-only prose at the live decision
  points with reader-facing statements of model, code, evidence, and nonclaim.
- Rebuild the PDF and refresh extracted text.

Veto diagnostics:

- Removing necessary nonclaims.
- Adding prose without body delta or without building the PDF.
- Claiming final committee submission before final code and report gates pass.

## Closure Rule

D268 may close lane 1 if the report gains an explicit official-rendered-figure
comparison section or a true blocker certificate. D268 must not call the
overall project complete unless all final report/code gates pass.
