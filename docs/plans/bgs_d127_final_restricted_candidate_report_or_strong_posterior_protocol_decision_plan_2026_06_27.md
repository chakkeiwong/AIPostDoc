# BGS D127 Final Restricted-Candidate Report Or Strong-Posterior Protocol Decision Plan

Date: 2026-06-27

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

D127 decides whether the BGS endpoint can now be a final honest restricted
candidate report using D125's reportable two-replicate posterior evidence, or
whether a separate strong/convergence posterior protocol is required before any
final empirical claims.

This phase works backward from the final document/code gates. It must not
silently convert a reportable restricted posterior into full BGS truth.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is D125's reportable restricted posterior evidence sufficient for the final senior-PI-readable BGS report, given the desired claim class? |
| baseline | D126 current-status report: runnable restricted/matched code, D125 reportable restricted posterior, active-CBL/full-54/shock blockers preserved. |
| comparators | A final honest restricted-candidate report now versus a separate strong/convergence posterior protocol before final empirical claims. |
| primary criterion | A decision table mapping each possible final-report claim to the evidence it currently has and the gate it still needs. |
| promotion/pass | If the final report only claims "restricted candidate with reportable posterior diagnostics and explicit blockers," D125/D126 evidence is sufficient to draft that report. If the report requires posterior moments, economic interpretation, shocks, counterfactuals, QE/CBL headlines, or unique truth, D127 must block and write a bounded next protocol. |
| veto | treating D125 tau-reportable as posterior convergence, treating restricted fixed-low `lamb_cbl` as active-CBL evidence, using artifact count as final-document quality, or launching new long MCMC without a new evidence contract. |
| not concluded | No active `lamb_cbl` repair, no full-54 model, no shock/counterfactual readiness, no unique final BGS truth. |
| artifact | D127 package with claim-gate decision table, final restricted report draft or strong-protocol plan, and close record. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong endpoint | Explicitly separate an honest restricted resolved-or-blocked report from a full empirical replication report. |
| proxy metric promoted | D125 reportable tau does not imply strong convergence or support posterior-moment/economic claims by itself. |
| missing stop condition | Stop after decision/report/protocol artifact; do not launch new MCMC in D127 unless the artifact selects a bounded strong protocol and a separate plan exists. |
| stale baseline | Use D126 as baseline and preserve D118/D120 active-CBL blockers. |
| hidden model change | D127 is a decision/report/protocol phase; no source YAML/data/model edits. |
| artifact-only progress | D127 must produce a claim-gate decision table, not just another file list. |

Audit verdict:

```text
D127_PLAN_AUDITED_CLAIM_CLASS_DECISION_BEFORE_ANY_MORE_POSTERIOR_RUNTIME
```

## Required Work

1. Create the D127 package directory.
2. Build a final-claim gate table:
   - runnable restricted code;
   - restricted posterior reportability;
   - posterior strong/convergence;
   - active `lamb_cbl`;
   - full-54 surface;
   - shock/counterfactuals;
   - QE/CBL headline replication;
   - senior-PI-readable final report.
3. Decide whether D125/D126 justify drafting the final honest restricted report
   now.
4. If yes, draft the final restricted candidate report with code paths,
   posterior evidence, blockers, and nonclaims.
5. If no, write the bounded strong posterior/convergence protocol as the next
   frontier, without launching it inside D127.
6. Patch the master program with the D127 result and next frontier.

## Close Conditions

```text
D127_FINAL_RESTRICTED_REPORT_AUTHORIZED_AND_DRAFTED_WITH_NONCLAIMS
D127_STRONG_POSTERIOR_PROTOCOL_REQUIRED_BEFORE_FINAL_REPORT
D127_DECISION_BLOCKED_BY_MISSING_FINAL_CLAIM_STANDARD
```

D127 does not authorize source YAML/data/model edits, shock/counterfactual
runtime, or unbounded MCMC.
