# D441 Appendix I--L Reopened Route And Certificate Closure Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_VISIBLE_GATED_SUBPLAN`

## Phase Objective

Reopen Appendix I--L after D440 only for the authorized purpose: either find a
new concrete same-object route witness for Appendices I, J, K, or L, or upgrade
each lane to a committee-readable true-blocker certificate that states exactly
what was claimed in the published appendix, what same-object object would be
needed, what source/code evidence was inspected, what package-local
reconstruction exists, why the lane is not same-object replicated, and what
future evidence would overturn the certificate.

This is an Appendix I--L phase. It cannot certify the whole BGS project.

## Entry Conditions

- D440 closed the prior public-output-route audit with
  `APPENDIX_I_L_SAME_OBJECT_OUTPUT_ROUTE_NOT_FOUND_AFTER_D439`.
- D434 is the live Appendix I authority:
  `appendix_i_sigqek_source_surface_tension`.
- D439 is the live Appendix J authority:
  `appendix_j_interval_profile_partial`, with the 1983Q1--2008Q3 prose
  endpoint nominated only as a covariance-frontier candidate.
- D377 is the live Appendix K authority:
  `Appendix K runnable, but same-object posterior replication blocked by
  source-supported geometry`.
- D419 is the live Appendix L authority:
  `D419_APPENDIX_L_PUBLIC_CONTRACT_OMISSION_BLOCKER`.
- The active committee report already contains a readable D440 Appendix I--L
  route map, but D441 must check whether any new same-object route witness or
  route-changing package-local evidence exists before freezing certificates.

## Required Artifacts

- This D441 plan with skeptical audit, default audit, and evidence contract.
- A route-witness inventory covering official PDFs, captured public code/YAML,
  captured author outputs, package-local Appendix I--L artifacts, and current
  report language.
- Four lane certificates, one each for Appendix I, J, K, and L.
- A D441 route-and-certificate matrix with lane status:
  `same_object_replicated`, `partial_diagnostic`, `true_blocked`, or
  `senior_pi_decision_required`.
- Committee-report patch if D441 changes scientific status or improves the
  reader-facing true-blocker explanation.
- Rebuilt PDF and refreshed text extract after any report edit.
- D441 phase result and senior-PI readout.
- Review record: Claude review gate if allowed; otherwise record the disclosure
  block and use a local Codex fallback review.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | For Appendices I--L, do available public/package-local sources now justify same-object replication, or should each lane be closed as a rigorous true-blocker/partial-diagnostic certificate? |
| Baseline/comparator | Published RES main paper and appendix PDFs; D434, D439, D377, D419, and D440; captured public `qe_bgs` code/YAML; captured `bgs_final0_*` outputs; package-local Appendix I--L diagnostic artifacts. |
| Primary criterion | A lane closes only if it is either same-object replicated under the declared gate or has a committee-readable certificate whose missing object/contract is exact and source-backed. |
| Same-object gate | The lane must have matching model variant, sample window, data/observable map, posterior/draw or accepted posterior-functional object, parameter table route, figure/counterfactual route, and extraction code or reproducible source-backed route. |
| Certificate gate | The certificate must restate the published appendix claim, identify the same-object target, name inspected evidence, summarize package-local reconstruction, state the exact blocker, state nonclaims, and state the future evidence that would overturn the blocker. |
| Veto diagnostics | Treating `bgs_final0_*` baseline outputs as Appendix I--L outputs; treating local finite seeds/clouds as posterior replication; treating D439 covariance-frontier nominee as Appendix J posterior replication; treating Appendix L approximation as Table L.8/Figures L.16--L.17 replication; claiming absence of private author files. |
| Explanatory diagnostics | File/key/name search, route matrix comparison, official PDF appendix target extraction, current report text scan, source-code/YAML inspection, lane-authority readback. |
| Not concluded | No whole-BGS completion, no final BGS truth, no paper-error accusation, no publication-grade posterior convergence, no absence of private author artifacts, and no Appendix I--L same-object replication unless the same-object gate passes. |
| Preserving artifact | D441 plan, route inventory, lane certificates, route matrix, report patch/PDF/text if changed, phase result, senior-PI readout, review record. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Use D434/D439/D377/D419 as lane authorities | Prior accepted phase results and live report | They are the latest route-changing lane results before D441 | A newer artifact after D440 could supersede one lane | Search D430--D440 and package-local artifact names before certificate freeze | Reviewed baseline |
| Treat D440 public route refresh as current public evidence | D440 public GitHub snapshot on 2026-07-05 | It is the latest captured public route inspection | Public source could change after D440 | D441 rechecks captured snapshots and records that no new retrieval is attempted unless a new URL/source appears | Reviewed baseline |
| Treat package-local diagnostics as reconstruction evidence, not replication | D430/D440 distinction | Prevents proxy promotion | Could understate a lane if a diagnostic includes a full route | Inventory names/keys and route matrices for posterior/table/figure route evidence | Reviewed default |
| Use true-blocker certificate as lane close | User direction and scientific reporting standard | A rigorous no-go is scientifically useful when same-object route is unavailable | Could become conservative no-claim if not explicit enough | Certificate must state exact target, blocker, nonclaims, and overturning evidence | Hypothesis promoted only if certificate gate passes |
| Do bounded diagnostics only if source/code rationale exists | User authorization and project policy | Prevents blind optimizer branching | Could miss a useful route if search is too narrow | Route-witness inventory precedes any runtime | Reviewed default |

## Skeptical Plan Audit

Verdict:

```text
D441_PLAN_AUDIT_PASS_WITH_ROUTE_WITNESS_FIRST_AND_CERTIFICATE_GATE
```

The plan answers the current question rather than drifting into governance:
the output is either a same-object route witness or a lane-specific
true-blocker certificate. It avoids the wrong baseline by starting from the
published Appendix I--L objects and the latest lane authorities. It avoids proxy
promotion by requiring the same-object gate before any replication claim. It
has a real stop condition: all four lanes must be replicated or certified; one
lane success or failure is not enough. It does not require broad MCMC or source
edits, and it keeps private/nonpublic author artifacts outside the claim.

Known residual risks:

- If the public route changed after D440 and no new retrieval is run, D441
  remains a captured-evidence certificate, not a live-web certificate.
- If private author outputs exist, D441 cannot see them and must not imply
  otherwise.
- A certificate can be too terse for committee use; local review must read it
  as a human scientific argument, not just as a route matrix.

## Work Order

1. Build a D441 route-witness inventory from:
   - D440 output-route artifacts;
   - D434/D439/D377/D419 lane authority files;
   - package-local Appendix I--L directories and route matrices from D430--D440;
   - captured public code/YAML and `bgs_final0_*` outputs;
   - current report text.
2. For each lane I, J, K, L, classify whether there is a concrete new
   source/code-backed same-object route witness.
3. If a route witness exists, create a lane node card and run only bounded
   diagnostics needed to test the witness.
4. If no route witness exists, write a lane certificate that passes the
   certificate gate.
5. Patch the committee report only if:
   - a lane status changes;
   - the existing prose fails to state the exact true-blocker target;
   - the report lacks the overturning-evidence condition;
   - or the prose could be misread as same-object replication.
6. Run local checks:
   - route matrix contains all four lanes;
   - certificates contain required fields;
   - report builds if patched;
   - refreshed text contains the D441 status if patched.
7. Review:
   - attempt Claude review through the approved gate if policy allows a compact
     bundle;
   - if Claude is blocked for external disclosure, record that and run a local
     Codex fallback review against the same bundle.
8. Write D441 phase result and senior-PI readout.

## Stop Conditions

Stop only when:

- all four Appendix I--L lanes are either same-object replicated or have
  committee-readable true-blocker/partial-diagnostic certificates; or
- a senior-PI decision is genuinely required; or
- the authorized time budget frontier is reached, in which case write the
  exact lane blockers and next justified source/code nodes.

Do not stop because one diagnostic passed, one route failed, one lane closed,
or because a result file exists. Do not mark the overall BGS project complete.
