# BGS D304 Appendix I--L Same-Object Constructibility Plan

Date: 2026-07-02

## Objective

Resolve the Appendix I--L same-object blocker as far as local evidence permits.
D304 asks whether each published Appendix I, J, K, and L object has a legitimate
package-local construction route, or whether it remains blocked by missing
model, sample, posterior, extraction, or output artifacts.

Endpoint:

```text
D304_APPENDIX_I_L_SAME_OBJECT_ROUTE_CONSTRUCTIBLE
D304_APPENDIX_I_L_PARTIAL_CONSTRUCTIBILITY_WITH_POSTERIOR_BLOCKERS
D304_APPENDIX_I_L_SAME_OBJECT_ROUTE_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | For Appendix I--L, can we construct same-object variants from the official appendix text and captured author/public code, or only identify exact missing artifacts? |
| baseline/comparator | Official published appendix text, captured `bgs_rnk_exo.yaml`, captured `BGS_est_data.csv`, captured public author scripts, D274 route matrix, D292 public-route freshness result. |
| primary criterion | Each appendix object must have a row stating source anchor, model/sample/output change, available local construction inputs, missing same-object artifacts, and whether a bounded next route is legitimate. |
| veto diagnostics | Baseline sampler treated as I--L posterior; model variant claimed without source equation support; sample-window claim without data coverage; posterior/figure replication claimed without same-variant posterior or accepted approximation route; paper-error claim from missing public route alone. |
| explanatory diagnostics | YAML parameter/equation presence, data date coverage, captured script inventory, official appendix equation/table/figure anchors, and required posterior/output object classes. |
| not concluded | D304 does not prove Appendix I--L results true or false, does not prove private author materials absent, does not run publication-grade posterior estimation, and does not close OBC or structural QE effect-size gates. |
| artifact | D304 package with constructibility matrix, source-to-code delta matrix, feasibility certificate, phase result, and D293 gate update recommendation. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Official appendix text is the source authority for I--L object definitions | D266 official extraction from published appendix PDF | User identified the published PDF as the official source; D266 text is already captured | Extraction may omit visual/table details or OCR symbols | Use exact line anchors and do not overquote or infer beyond local text | reviewed source witness |
| Captured public code is a route witness, not an oracle | D274 and D292 public-route captures | Author/public code can reveal available model/script/output objects | Absence of public files overclaimed as impossibility | Separate "public route missing" from "private route impossible" | reviewed boundary |
| Same-object replication requires same model/sample/posterior/output class | D293 final gate and replication discipline | Figures/tables depend on posterior draws, model variant, and data window | Baseline outputs falsely substituted for appendix outputs | Matrix must mark object class and missing artifacts | reviewed default |
| D304 is feasibility/source construction only | D293 scope and current time frontier | Avoid unbounded sampler/debug branch before route existence is clear | Feasibility artifact mistaken for final replication | Gate update must preserve nonclaims | reviewed default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from official appendix I--L text plus captured `bgs_rnk_exo.yaml`, not from old candidate trees. |
| proxy promotion | PASS: model constructibility, data coverage, and public-route absence are not promoted to posterior replication. |
| unfair comparison | PASS: baseline sampler and main-text figures are explicitly forbidden as same-object I--L evidence. |
| hidden assumption | PASS: "constructible" is separated into model-only, setup/data-window, posterior, extraction, and figure/table tiers. |
| stale context | PASS: D292 fresh public-route result is included. |
| artifact irrelevance | PASS: required artifacts answer the D293 Appendix I--L gate directly. |
| stop condition | PASS: stop only after all I--L objects have exact constructible/blocked rows and a D293 gate recommendation. |

Audit verdict:

```text
D304_PLAN_AUDIT_PASS_APPENDIX_I_L_CONSTRUCTIBILITY
```

## Work Order

1. Inventory Appendix I--L objects from the official appendix text and D274.
2. Inspect captured YAML/data/scripts for direct model/sample/output support.
3. Build a same-object constructibility matrix with tiers:
   `source_spec`, `model_variant`, `data_window`, `posterior_route`,
   `extraction_route`, `published_output_route`.
4. Build a source-to-code delta matrix explaining concrete package-local edits
   that would be required for each variant.
5. Write the D304 certificate and phase result.
6. Patch D293 gate matrix and the monograph only if D304 changes the committee
   claim boundary or next action.
7. Rebuild the PDF if the monograph is patched.

## Allowed

- Package-local matrices, scripts, certificates, and report patches.
- Bounded source/code inspection of captured BGS corpus artifacts.
- Bounded parse/data coverage checks.
- Package-local variant design notes.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion or destructive repository operations.
- Unbounded posterior/MCMC/optimizer work.
- Treating a model-only variant as table/figure replication.
- Final BGS truth claims or paper-error claims.
- Claiming private author materials do not exist from public-route absence.
