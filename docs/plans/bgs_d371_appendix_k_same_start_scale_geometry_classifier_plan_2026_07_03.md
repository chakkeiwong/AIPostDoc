# BGS D371 Plan: Appendix K Same-Start Scale/Geometry Classifier

Date: 2026-07-03 HKT

## Objective

Classify the D368/D370 Appendix K full-54 posterior-mechanics failure before
spending more runtime. D371 asks whether the failed full-54 coherence is more
consistent with sampler scale/window artifact, common-start chain separation,
root/coordinate accounting, or broad posterior ridge/non-identification.

D371 is a diagnostic classifier over existing D368/D370 outputs plus local
source/model metadata. It is not a new posterior run and cannot certify
Appendix K replication.

## Starting Evidence

- D368 all-at-once full-54 chains were finite, moving, source-safe, and had
  R-hat proxy pass `8/54`.
- D370 block sampler chains were finite, moving, source-safe, but had R-hat
  proxy pass `1/54`.
- D370 acceptance was high (`0.801-0.824`), and best posterior gain over the
  D361 start was tiny (`0.061`), suggesting conservative movement or ridge
  drift rather than discovery of a clearly better mode.
- All D368/D370 chains started from the same D361 point, so cross-chain
  separation after common starts is evidence of either unstable random-walk
  scale/window behavior or weakly identified/ridged geometry.

## Evidence Contract

Question: What is the next legitimate Appendix K debugging action after the
D370 no-breakthrough result?

Primary classifier outputs:

- a per-parameter D368-vs-D370 comparison of R-hat proxy, within/between
  variance, quantile widths, and chain-median separation;
- a family-level summary using the D369 failure-family table;
- a root-pair gap and boundary-support check for `rootb*`, `rootk*`, `pac`,
  `lamb_cbl`, `sig_cbl`, `rho_z`, `sig_c`, and related watched dimensions;
- a route recommendation:
  - `scale_window_artifact_candidate`: D370 worsens R-hat while ranges stay
    tiny and acceptance is high, nominating a tuned longer transformed/block
    sampler.
  - `ridge_nonidentification_candidate`: D368 and D370 both show broad
    chain-median separation across source-relevant families without guard/root
    collapse, nominating a report-level posterior-geometry blocker and a
    source/model identification audit.
  - `root_coordinate_accounting_candidate`: incoherence is concentrated in
    root-pair raw coordinates while gap/stationarity variables look coherent,
    nominating a root transform diagnostic.
  - `boundary_support_candidate`: incoherence is dominated by parameters at
    support boundaries, nominating source/prior boundary repair.

Promotion/pass criterion:

- D371 passes if it produces a concrete, evidence-backed D372 branch and exact
  nonclaims. It does not need to solve posterior convergence.

Veto diagnostics:

- Missing D368/D370 draw archives or mismatched parameter ordering.
- Treating an explanatory classifier as posterior convergence.
- Treating common-start chain movement as proof of a true posterior ridge
  without source/code/likelihood evidence.
- Ignoring the D370 negative result and blindly running longer chains.

## Default And Assumption Audit

D368 and D370 draw archives:

- Provenance: bounded Appendix K posterior-mechanics diagnostics.
- Justification: they are the latest full-54 actual-data sampler evidence.
- Failure mode: short runs can exaggerate R-hat and median separation.
- Early diagnostic: route distinguishes scale/window artifact from
  ridge/non-identification candidate.
- Promotion status: diagnostic evidence only.

D369 family table:

- Provenance: D368 family classifier.
- Justification: maps failures to source/model families for branch selection.
- Failure mode: family labels are coarse and may hide cross-family
  correlations.
- Early diagnostic: report per-parameter and family summaries together.
- Promotion status: explanatory classifier.

R-hat proxy threshold `1.35`:

- Provenance: D368/D370 diagnostics.
- Justification: keeps comparability with existing artifacts.
- Failure mode: proxy threshold is not publication-grade convergence.
- Early diagnostic: D371 uses it for routing only, not certification.
- Promotion status: diagnostic threshold.

## Skeptical Plan Audit

The plan avoids the main previous failure mode: launching another chain because
the last chain did not converge. D370 already tested a source-safe block
sampler and worsened coherence. A classifier over existing draw geometry is the
smallest artifact that can decide whether more runtime is justified or whether
the committee report should state a posterior-geometry/non-identification
blocker.

Wrong-baseline risk is controlled by comparing against both D368 and D370, not
against a desired final posterior result. Proxy-metric risk is controlled by
using R-hat and median spreads only as route evidence. Missing stop conditions
are explicit: D371 stops after a D372 route recommendation and nonclaim
boundary.

Audit verdict: pass. Execute D371 classifier before any new sampler runtime.

## Planned Steps

1. Load D368 and D370 draw archives, R-hat tables, chain summaries, and D369
   family classifications.
2. Validate parameter ordering and shape consistency.
3. Compute per-parameter chain medians, within-chain standard deviations,
   pooled standard deviations, median-spread ratios, posterior-width ratios,
   D370-vs-D368 R-hat deltas, and family summaries.
4. Compute root-gap and watched-boundary support checks.
5. Classify route and write D371 phase result, senior-PI readout, node card,
   and artifact manifest.
6. If D371 nominates a runtime branch, patch D372 before executing it.

## Stop Conditions

- Stop as setup blocked if required artifacts are missing or inconsistent.
- Stop after classifier route and D372 recommendation.
- Do not claim posterior convergence, Appendix K replication, paper error, or
  committee readiness from D371.

