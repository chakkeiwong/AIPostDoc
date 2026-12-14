# D440 Appendix I--L Post-D439 Output-Route Audit Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_VISIBLE_GATED_SUBPLAN`

## Phase Objective

After D439 upgraded Appendix J, audit whether any already captured public,
author-output, recovered-code, YAML, or package-local object can close an
Appendix I, J, K, or L same-object posterior/table/figure route. If not, patch
the report and close record so the committee-facing Appendix I--L status uses
D439 as the live evidence authority and clearly states the true remaining
blockers.

## Entry Conditions

- D435 is the active Appendix I--L execution contract.
- D437--D439 materially changed Appendix J after the older D435 close files.
- The committee report TeX already contains D438--D439 Appendix J prose.
- Appendix I remains governed by D434, Appendix K by D377, and Appendix L by
  D419 unless this audit finds a new same-object route.

## Required Artifacts

- This D440 plan with skeptical audit and evidence contract.
- A D440 output-route inventory covering Appendix I, J, K, and L.
- A D440 route certificate naming hidden-route search results and lane status.
- A patched D435/D439 readout or D440 senior-PI readout.
- Committee report patch if the audit changes reader-facing status or needs to
  remove stale wording.
- Rebuilt PDF and refreshed PDF text after any report edit.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Do the captured author/recovered output files, public code listing, YAML/model variants, or package-local outputs contain a same-object route for Appendix I--L after D439? |
| Baseline/comparator | Official RES appendix targets; D274/D292 route matrices; captured `bgs_final0_*` author outputs; public `bgs_rnk_exo.yaml` route; D434, D439, D377, and D419 lane evidence. |
| Primary criterion | Each lane receives a route status: same-object route found, partial diagnostic only, or true-blocked by missing posterior/output/model contracts. |
| Same-object gate | Model variant, sample window, posterior/draw object, parameter/observable/data mapping, and table/figure extraction route must all match the appendix object or be reproducibly generated from bounded source-backed code. |
| Veto diagnostics | Treating baseline `bgs_final0_*` as Appendix I/J/K/L output; treating D439 covariance-frontier nominee as Appendix J posterior replication; ignoring Appendix J endpoint ambiguity; treating Appendix L approximation as official borrower-household posterior output. |
| Explanatory diagnostics | File inventory, HDF/NPZ key inspection, script/YAML name search, official appendix target map, route matrix comparison, rendered text search. |
| Not concluded | No absence of private author artifacts, no final BGS truth claim, no paper-error accusation, no posterior convergence claim, no same-object appendix replication unless all gates pass. |
| Preserving artifact | D440 plan, inventory TSV, route certificate, updated readout, rebuilt PDF/text if changed. |

## Skeptical Plan Audit

Verdict:

```text
D440_PLAN_AUDIT_PASS_NARROW_OUTPUT_ROUTE_AUDIT
```

This plan is allowed because it attacks the current Appendix I--L bottleneck:
the missing same-object posterior/draw/output route. It does not use local
finite profiles as promotion criteria. It also prevents a stale close by
requiring the post-D439 evidence authority to be reflected in the close
records and report.

Risk controls:

- Wrong-baseline risk: the captured author `bgs_final0_*` files may be baseline
  objects, not Appendix I--L. Control: inspect keys, route scripts, and target
  naming before any use.
- Proxy-metric risk: D439 is a covariance-frontier diagnostic, not a posterior
  sampler. Control: same-object promotion still requires posterior/output
  route.
- Hidden-route risk: prior manifests may have missed a file. Control: inspect
  captured output paths, HDF/NPZ keys, public code listings, and route matrices.
- Early-stop risk: one lane may be clear. Control: inventory all four lanes
  before closing.

## Work Order

1. Inspect official Appendix I--L targets and existing route matrices.
2. Inspect captured author output files and script/YAML inventory for
   Appendix-I--L-specific names, keys, or routes.
3. If a source-backed same-object route is found, create a lane-specific node
   and run only bounded route diagnostics.
4. If no same-object route is found, write a D440 certificate and patch stale
   close/readout wording to the D439 status.
5. Rebuild the report PDF and refresh text if report text changes.

## Stop Conditions

Stop only when all four Appendix I--L lanes have D440 route status, or when a
senior-PI decision boundary is reached. Do not mark the overall BGS project
complete.
