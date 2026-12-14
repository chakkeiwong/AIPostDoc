# D430 Appendix I--L Same-Object Closure Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_GOAL_EXECUTION_PLAN`

## Phase Objective

Run the Appendix I--L continuation campaign after D429. The phase objective is
to upgrade the committee-submission report by closing, or rigorously
true-blocking, the same-object replication routes for Appendix I, Appendix J,
Appendix K, and Appendix L.

This is not a new broad governance pass. It is a source/code/evidence closure
pass for four named appendix lanes.

## Entry Conditions

- D429 closed only as
  `COMPLETE_BLOCKER_CERTIFIED_RESTRICTED_SUBMISSION_NOT_FINAL_BGS_REPLICATION`.
- D429 Phase 06 records Appendix I--L as route-blocked rather than replicated.
- D304 and D389 provide the current same-object route map.
- D351, D377, and D419 provide the strongest lane-specific evidence for
  Appendix J, Appendix K, and Appendix L.
- The current committee report source is
  `docs/AIpostdoc/thesis_snapshots/bgs_d176_committee_report_after_synthetic_and_obc_2026_06_29/bgs_human_derivation_monograph_d176.tex`.

## Required Artifacts

- D430 lane audit script.
- D430 same-object lane audit table.
- D430 lane classification certificate.
- Node cards or blocker cards for Appendix I, J, K, and L.
- Committee report patch if D430 changes the scientific status or readability
  of any Appendix I--L route.
- Rebuilt committee PDF if the report body changes.
- D430 phase result and senior-PI readout.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Can any Appendix I--L public/package-local route be upgraded from partial constructibility to same-object replication, or does it require a rigorous true-blocker certificate? |
| Baseline/comparator | D304 same-object constructibility matrix, D389 route consolidation, D351 Appendix J late-stage result, D377 Appendix K blocker certificate, D419 Appendix L contract-sensitivity result, and the official RES appendix text. |
| Primary pass criterion | Each lane is classified as `same_object_replicated`, `same_object_route_constructible_next`, `needs_bounded_diagnostic`, or `true_blocker_candidate`, with source/code evidence and a next action. |
| Promotion criterion | A lane may be promoted to same-object replicated only if model variant, sample window, posterior or sampler object, extraction route, and published output route are all present or reproducibly generated. |
| Veto diagnostics | Baseline sampler substituted for appendix-variant sampler; output script exists without same-variant posterior/draws; endpoint ambiguity hidden; Appendix L public-source contract omissions ignored; geometry blocker treated as ordinary runtime failure. |
| Explanatory diagnostics | Finite seeds, local mode-readiness, profile gains, source-root projection, public artifact freshness, file-presence searches, and source-text anchors. |
| Not concluded | No private author material absence, no paper-error accusation, no final BGS truth claim, no publication-grade posterior convergence unless the specific lane gates pass. |
| Preserving artifact | D430 lane audit table, lane cards, phase result, report diff, and rebuilt PDF if applicable. |

## Skeptical Plan Audit

The plan is allowed to run because it asks a bounded same-object question about
four named appendix lanes and starts from the strongest existing evidence. It
does not treat artifact counts, finite seeds, or route prose as replication. It
requires the exact missing same-object objects to be named before a blocker
claim can be used in the committee report.

Known risks and controls:

- Wrong baseline risk: D429 is a restricted-submission close, not final BGS
  replication. Control: D430 starts from D304/D389 and names each lane.
- Proxy metric risk: finite seeds and local profile gains are not posterior
  evidence. Control: promotion requires posterior/extraction/output route.
- Hidden endpoint risk: Appendix J has 2008Q2/2008Q3 ambiguity. Control:
  preserve both endpoints.
- Environment mismatch risk: pydsge/Dynare runtime can fail for environment
  reasons. Control: first run route/file audit before runtime.
- Blind runtime risk: repeating failed optimizer/sampler branches can produce
  noise. Control: no runtime until a source/code-backed diagnostic question is
  specified.
- Early-stop risk: finding one true blocker can look like completion. Control:
  stop only after all four lanes have a classification and the report gate is
  checked.

## Lane Endpoints

| Lane | Same-object endpoint | Immediate D430 question |
| --- | --- | --- |
| Appendix I | Tables I.2--I.3, Figure I.9, Figure I.10 for the endogenous-QE variant. | Does any same-variant posterior/draw/output route exist after D304/D389, or is the public/package-local route still posterior/output blocked? |
| Appendix J | Tables J.4--J.5 and Figures J.11--J.12 for the pre-crisis model, preserving 2008Q2/2008Q3 ambiguity. | Can D351 be upgraded to a covariance/mode-readiness preflight, or is it still pre-sampler because posterior/output artifacts are absent? |
| Appendix K | Tables K.6--K.7 and Figures K.13--K.15 for the 1983Q1--2019Q4 extended-sample benchmark. | Does D377 leave any source-backed reduced target untested, or is the route now a true geometry/nonidentification blocker? |
| Appendix L | Table L.8 and Figures L.16--L.17 for the borrower-household/private-loan model. | Do D391--D419 provide enough executable contract to claim same-object replication, or do the four public-source omissions remain true blockers? |

## Forbidden Claims And Actions

- Do not claim Appendix I--L same-object replication from baseline sampler
  objects.
- Do not claim private author artifacts do not exist.
- Do not accuse the published appendix of error without reproducing the printed
  source statement and the derivation conflict.
- Do not run unbounded posterior/MCMC.
- Do not edit source YAML/data/model files outside package-local D430 variants.
- Do not treat a phase result as overall BGS completion.

## Exact Handoff Conditions

D430 may hand off to final committee-report synthesis only after:

- Appendix I, J, K, and L each have a D430 classification row;
- every `true_blocker_candidate` row names the exact missing source/code object
  or mathematical/geometry blocker;
- every `same_object_route_constructible_next` row has a bounded next
  diagnostic and source rationale;
- the report body has been checked for stale Appendix I--L language.

## Stop Conditions

Stop only if:

- all four lanes are replicated or rigorously true-blocked and the report is
  updated or verified current;
- a required action crosses a senior-PI boundary such as private credentials,
  author contact, broad nonlocal source edits, or unbounded posterior/MCMC;
- the same true blocker recurs across the blocked-audit threshold and no safe
  independent work remains.

Do not stop merely because one lane is blocked, one lane produces a useful
certificate, one script succeeds, or one runtime diagnostic fails.

## First Execution

1. Run the D430 lane audit script against D304, D351, D377, D389, D419, the
   current corpus, and the current committee report source.
2. Inspect the lane audit table.
3. Create lane cards.
4. Decide whether any lane has a justified bounded diagnostic beyond file and
   route audit.
5. Patch the report only for real evidence or readability deltas.

