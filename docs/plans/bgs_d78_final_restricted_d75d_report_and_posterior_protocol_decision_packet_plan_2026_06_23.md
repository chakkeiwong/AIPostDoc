# BGS D78 Final Restricted D75-D Report And Posterior Protocol Decision Packet Plan

Date: 2026-06-23

Parent phase: D77 leading D75-D candidate consolidation and posterior preflight.

## Objective

Produce a senior-PI-readable restricted-candidate endpoint after D75-D, D76,
and D77 made the D74 report stale. The endpoint is a report package and
decision packet, not a new optimizer branch, not posterior convergence, and not
shock/counterfactual replication.

D78 should answer:

```text
What is the current best restricted BGS candidate?
What evidence supports it?
What remains blocked?
What decision is needed before the next expensive or claim-bearing step?
```

## Entry Conditions

| condition | status |
| --- | --- |
| D75-D finite/PD Dynare mode/covariance exists | satisfied |
| D75-D MH40 mechanics pass exists | satisfied |
| D76 restricted pydsge 45-row mapping passes | satisfied |
| D76 matched-H Dynare no-MCMC objective bridge exists | satisfied |
| D77 MH200 mechanics/readiness pass exists | satisfied |
| unbounded posterior/MCMC authorized | not authorized |
| shock extraction/counterfactual work authorized | not authorized |
| final unique BGS truth claim supported | not supported |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can D75-D be reported as the current leading restricted matched BGS candidate, with exact evidence, artifact paths, and nonclaims, while preserving a clear decision boundary for posterior or further repair work? |
| exact baseline/comparator | D74 two-family endpoint; D63/D74 active `phi_y`/`LEV`; D64/D74 active `pac`/`theta`; D75-D/D76/D77 four-active restricted candidate |
| primary criterion | A report package identifies D75-D as the leading restricted matched candidate only if it cites finite/PD Dynare evidence, pydsge 45-row mapping, matched-H objective accounting, and bounded MH200 mechanics, and distinguishes controls/predecessors from current candidate |
| diagnostics that can veto | Any missing core D75/D76/D77 source artifact; any report language claiming active `lamb_cbl`, full 54-row BGS truth, posterior convergence, shock/counterfactual readiness, or QE headline replication; any missing artifact path for current best code; any stale D74-only conclusion |
| explanatory diagnostics | D75 key mode values, D76 objective residuals, D77 MH200 finite counts, row-restriction list, decision alternatives |
| what will not be concluded | No active `lamb_cbl` repair, no full 54-row solution, no posterior validity or convergence, no shock/counterfactual replication, no unique final BGS truth, no QE/CBL headline claim |
| preserving artifact | D78 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d78_final_restricted_d75d_report_and_posterior_protocol_decision_packet_2026_06_23/` plus this plan |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D75-D is current leading candidate | D75 finite/PD + D76 mapping/objective + D77 MH200 readiness | It activates `phi_y`, `LEV`, `pac`, and `theta` jointly, while D63/D64 are subset controls | Could be misread as unique BGS truth | report says "restricted matched candidate" everywhere and retains blockers | reviewed hypothesis |
| D74 is stale but still useful comparator | D74 was prior final matched finite-family report | D75-D supersedes D74 for candidate lead, but D63/D64 remain controls | Could erase useful predecessor evidence | include D63/D64 comparison table and predecessor role | reviewed baseline |
| PDF as senior-PI front door | user preference for final readable docs | D78 is a report phase; a PDF is easier to inspect than artifact ledgers | PDF could hide evidence provenance | keep markdown, paths, and result ledgers beside PDF | reviewed deliverable |
| No new runtime diagnostics | D78 scope | Existing D75-D/D76/D77 evidence answers this report question | Could miss a stale artifact if files disappeared | run local existence and content checks before close | reviewed boundary |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D78 starts from D75-D after D76/D77 and keeps D63/D64/D74 as controls/predecessors |
| proxy metric promoted to proof | PASS_WITH_LIMIT: MH40/MH200 are labeled mechanics/readiness only, never convergence |
| missing stop conditions | PASS: stop after report/PDF/local checks, or block on missing core artifacts or overclaim risk |
| unfair comparison | PASS: candidate table compares D63/D74, D64/D74, and D75-D/D76/D77 by evidence class |
| hidden assumptions | PASS_WITH_RISK: "leading" is restricted to the current endpoint and does not imply full 54-row truth |
| stale context | PASS: D78 explicitly supersedes D74 report with D75-D/D76/D77 evidence |
| artifacts would not answer question | PASS: report, decision packet, gap ledger, phase result, and PDF answer the decision question |

Verdict:

```text
PASS_TO_EXECUTE_D78_RESTRICTED_D75D_REPORT_AND_DECISION_PACKET
```

## Execution Steps

| step | action | pass/block evidence |
| --- | --- | --- |
| D78-A | create package README and source-artifact checklist | package exists; core D75-D/D76/D77 artifacts referenced |
| D78-B | write final restricted D75-D report and decision packet | senior-PI-readable markdown report |
| D78-C | write gap ledger, phase result, and senior PI readout | close artifacts |
| D78-D | compile a reader-facing PDF from the report | PDF exists or exact build blocker recorded |
| D78-E | run local checks for artifact existence and forbidden-claim terms | check record |
| D78-F | patch master program D78 row to completed and add next-frontier row | master program updated without overall-completion claim |

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Final BGS truth, QE headline, posterior convergence, posterior validity, or
  unique full 54-row claims.

## Closure Rule

D78 may close as a restricted-candidate report if the report and PDF exist and
the local checks confirm current best artifact paths, evidence, remaining
blockers, and decision alternatives. D78 must not call the overall BGS project
complete. If a next step is chosen later, it should be a separate phase:
posterior protocol, source-backed active-`lamb_cbl`/full-54 repair, or
restricted report acceptance.
