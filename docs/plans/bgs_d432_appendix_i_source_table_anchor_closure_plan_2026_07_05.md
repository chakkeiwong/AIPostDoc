# D432 Appendix I Source-Table Anchor Closure Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_APPENDIX_I_LANE_CONTINUATION`

## Phase Objective

Close or sharpen the Appendix I lane after D430 and D431. Appendix I has a
source-backed endogenous-QE pydsge seed and source-root projected candidates,
but the same-variant posterior/output route is absent.

The D432 question is narrow:

```text
Do the D353 Appendix I source-root candidates remain finite and locally
diagnosable when moved toward the official Appendix I table means/modes for
the endogenous-QE and CBL/QE-sensitive parameters, or does the public/package
local model surface reject those source-table anchors before any posterior or
output route can be defended?
```

## Entry Conditions

- D430 classifies Appendix I as
  `same_object_route_constructible_next_posterior_output_blocked`.
- D305 constructs a package-local Appendix I endogenous-QE seed by adding
  `phi_qeb` and `phi_qek` priors to the captured public YAML.
- D353 produces finite source-root projected Appendix I candidates but leaves
  `sig_cbl`, persistence, CBL/QE, and nearby source-sensitive dimensions
  active.
- The official Appendix I tables report posterior means and modes for the
  parameters needed in this source-anchor check.

## Required Artifacts

- D432 bounded source-table anchor script.
- D432 variant evaluation table.
- D432 local cloud/curvature table for accepted variants.
- D432 route matrix.
- D432 Appendix I node card.
- D432 phase result and senior-PI readout.
- Committee-report patch and PDF rebuild only if the scientific status or
  reader-facing explanation changes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the Appendix I package-local surface tolerate official Appendix I table anchors for the source-sensitive endogenous-QE/CBL parameters? |
| Baseline/comparator | D353 best source-root candidate `published_named_roots_sigl_0.1`; official Appendix I Tables I.2--I.3 posterior mean and mode anchors. |
| Primary criterion | Candidate base lprior, llike, and lprob replay finite; source-table anchored variants remain finite; at least one finite variant has bounded local diagnostics not dominated by the same `sig_cbl`/QE-source issue. |
| Veto diagnostics | Parameter-name mismatch; nonfinite base; official table anchor outside prior bounds; source-root constraint violation; replay residual not finite; using baseline instead of Appendix I YAML/data; treating a finite table-anchor replay as posterior replication. |
| Explanatory diagnostics | Lprob changes relative to D353, finite local cloud rate, worst improving directions, table-anchor family, affected parameters, and whether published mean/mode values increase or reduce source-sensitive pressure. |
| Not concluded | No Appendix I posterior mode, covariance, MCMC, Tables I.2--I.3 replication, Figures I.9--I.10 replication, paper-error claim, final BGS truth claim, or committee-submission completion. |
| Preserving artifact | D432 TSV/JSON result plus node card and phase result. |

## Skeptical Plan Audit

This plan is allowed because it tests a source-table anchored Appendix I
question that D353 left open. It does not run a blind sampler and does not
promote a proxy diagnostic to a posterior claim. The official table values are
used as anchors for a finite-surface and local-diagnostic check, not as proof
that the local implementation is correct or that the published posterior has
been replicated.

Key risks:

- Proxy risk: finite table-anchor replay is not a posterior draw, mode, or
  table replication. Control: classify only route readiness or blocker status.
- Wrong-object risk: Appendix I must use the D305 endogenous-QE YAML/data and
  D353 candidate lineage. Control: script loads D309's Appendix I seed.
- Source-table parsing risk: extracted table text may be OCR imperfect.
  Control: hard-code only manually inspected table values needed for the
  diagnostic and record them in the output.
- Early-stop risk: evaluate both posterior-mean and posterior-mode variants,
  plus targeted partial variants, before closing.

Audit verdict:

```text
D432_PLAN_AUDIT_PASS_SOURCE_TABLE_ANCHOR_CLOSURE
```

## Work Order

1. Load the D353 Appendix I `published_named_roots_sigl_0.1` candidate.
2. Replay the candidate under the D309 Appendix I pydsge setup.
3. Build package-local source-table variants:
   - D353 source-root baseline;
   - official Appendix I posterior-mean anchor for selected source-sensitive
     parameters;
   - official Appendix I posterior-mode anchor for selected source-sensitive
     parameters;
   - targeted `sig_cbl` mean and mode variants with D353 roots;
   - targeted endogenous-QE coefficient/root mean and mode variants.
4. Check prior bounds and finite lprior/llike/lprob for each variant.
5. Run bounded one-dimensional local diagnostics only for finite variants.
6. Classify Appendix I as covariance-frontier nominated, still posterior/output
   blocked, source-table surface rejected, or runtime blocked with exact error.
7. Patch the committee report and rebuild the PDF if D432 changes the
   Appendix I explanation.

## Allowed

- Package-local scripts, outputs, manifests, and candidate records.
- Bounded pydsge likelihood/prior/objective evaluations.
- Bounded deterministic one-dimensional local diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior, MCMC, covariance, counterfactual, or
  Appendix-output replication commands.
- Appendix I same-object replication claims unless a same-variant posterior and
  output route is actually produced, which this phase does not attempt.

## Exact Handoff Conditions

D432 closes when Appendix I receives one of:

- `appendix_i_source_table_anchor_covariance_frontier_nominated`;
- `appendix_i_source_table_anchor_partial_posterior_output_blocked`;
- `appendix_i_source_table_anchor_surface_rejected`;
- `appendix_i_source_table_anchor_runtime_blocked`.

## Stop Conditions

Stop only after all planned source-table variants are evaluated or a shared
setup blocker prevents all Appendix I replay. If one variant fails and another
can run, continue to the remaining variants.
