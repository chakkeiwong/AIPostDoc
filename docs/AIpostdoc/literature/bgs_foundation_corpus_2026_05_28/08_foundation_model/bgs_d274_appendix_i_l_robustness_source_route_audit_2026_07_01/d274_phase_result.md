# D274 Phase Result: Appendix I--L Robustness Source-Route Audit

Date: 2026-07-01

## Verdict

`PASS_D274_I_L_SOURCE_ROUTE_AUDIT_WITH_SAME_OBJECT_BLOCKERS`

D274 resolves the previously vague robustness/model-extension appendix gap
into a precise same-object route blocker. Appendix I--L cannot be honestly
replicated from the captured baseline sampler and baseline scripts because
the appendix objects require different model variants, sample windows,
observables, or household structure.

## What Closed

- The live public author `qe_bgs/code` listing was captured. It contains the
  baseline YAML and baseline scripts only.
- The public author `qe_bgs/output` contents route returned a 404 response;
  the readme lists external baseline output files but no I--L output package.
- The official appendix I--L objects were mapped to required artifact classes.
- Local activated-QE and no-CBL work was classified correctly as mechanics or
  source-backed robustness design evidence, not published I--L replication.
- A route matrix now states each I--L object's required model/sample change,
  available evidence, status, nonclaim, and next action.

## Main Artifacts

- `appendix_i_l_route_matrix.tsv`
- `d274_source_route_certificate.md`
- `d274_run_manifest.md`
- `public_source_snapshots/github_qe_bgs_code_listing_2026_07_01.json`
- `public_source_snapshots/github_qe_bgs_output_listing_2026_07_01.json`

## Scientific Interpretation

D274 strengthens the report by preventing a false substitution. The baseline
sampler can support the baseline table, trace, and bounded baseline mechanism
objects. It cannot support Appendix I endogenous-QE posterior results,
Appendix J pre-crisis posterior results, Appendix K extended-sample results,
or Appendix L borrowing-household extension results without constructing or
obtaining the relevant same-object model variants and posterior outputs.

## Remaining Final-Scientific Blockers

1. Exact OBC validation or accepted approximation standard for official policy
   masks remains open.
2. Final full-BGS candidate-surface choice remains open.
3. Matched pydsge/Dynare implementation for the selected final surface remains
   open.
4. Appendix I--L same-object replication is now precisely blocked pending
   model/sample-variant artifacts.
5. Exact full-draw or coordinate-level identity remains open for bounded
   figure diagnostics if the final target requires printed-figure identity.

## Nonclaims

D274 does not claim the published Appendix I--L results are wrong. It does not
claim no private author materials exist. It does not close final BGS
replication. It closes only the route-classification ambiguity for the
available public/captured artifacts.
