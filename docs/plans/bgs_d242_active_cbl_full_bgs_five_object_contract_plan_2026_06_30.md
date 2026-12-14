# BGS D242 Active-CBL Full-BGS Five-Object Contract Plan

Date: 2026-06-30

## Objective

Create a source-backed active-CBL/full-BGS contract package after D239-D241.
The package must make the active central-bank-liquidity blocker committee-readable
and executable-facing: before any future full-BGS runtime branch is allowed, it
must say what happens to all five CBL objects:

1. contemporaneous bank-incentive CBL effect;
2. lagged old-bank CBL cashflow;
3. CBL AR(1) state process;
4. CBL observable and measurement equation;
5. `NU_CBL` recursion plus `lamb_cbl` prior/support contract.

D242 must also preserve the sixth committee blocker added after D238: independent
pydsge/Dynare synthetic-data or known-truth validation remains open for any
surface promoted as committee-submission evidence.

## Entry Conditions

- D240 produced a compiled limited-B16 committee draft with six blockers open.
- D241 created a code evidence index for the D240 limited-B16 draft.
- D118 separated the restricted main posterior lane from the active-`lamb_cbl`
  model-design lane.
- D120 defined the five-object CBL repair map and blocked ordinary active
  `lamb_cbl` runtime without a contract.
- D131 found that ordinary active `lamb_cbl`, paper-zero by setting
  `lamb_cbl=0`, and zero-total bank-effect rows with the CBL state/observable
  still active are source-blocked; the no-CBL branch is a robustness target, not
  the main Section 5 BGS target.
- D239 certifies that final-BGS submission is unavailable until an
  active-CBL/full-BGS repair program resolves the source/model-design boundary.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: D242 starts from D118/D120/D131 source-code evidence, not a new blind optimizer branch. |
| proxy metric | PASS: row counts, file counts, and package creation cannot close active-CBL/full-BGS. |
| stale context | PASS: D242 uses D240/D241 as the current committee report/code index and D239 as the scope boundary. |
| hidden assumption | PASS: the package treats source YAML as a witness, not an editable truth source. |
| artifact mismatch | PASS: the artifact must be a human-readable contract plus machine-checkable ledger, not a governance-only memo. |
| missing stop condition | PASS: stop if any of the five CBL objects lacks a source/code anchor, if a hypothesis lacks a classification, or if the package implies final-BGS readiness. |

Audit verdict: proceed. The plan can improve the final-report path by turning
the active-CBL/full-BGS blocker into an explicit source-backed contract. It
cannot close the final-BGS blocker by itself.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What exactly must be true before active CBL/full-54 can become a legitimate final-BGS candidate, and which current hypotheses are source-blocked, robustness-only, deferred model changes, or future runtime candidates? |
| baseline | D118 active-`lamb_cbl` decision, D120 five-object map, D131 continuation audit, D239 scope certificate, D240 report, D241 code index. |
| primary criterion | Produce a human-readable five-object contract, a source/code ledger, a hypothesis-node table, and a validation result showing all five objects are anchored and every hypothesis is classified. |
| veto diagnostics | missing five-object anchor; missing hypothesis classification; claim that limited B16 is final BGS; claim that `lamb_cbl=0` zeros the implemented liquidity effect while `NU_CBL` remains active; claim that D242 closes synthetic/known-truth validation. |
| explanatory diagnostics | D131 `NU_CBL` algebra audit, D131 source-code anchors, source YAML line anchors, data-loader CBL construction lines, D240/D241 scope language. |
| nonclaims | no active-CBL repair, no final-BGS code, no source YAML/data/model edit, no posterior convergence, no exact OBC/effect-size validation, no publication-grade synthetic known-truth validation, no paper-error accusation. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d242_active_cbl_full_bgs_five_object_contract_2026_06_30/` |

## Planned Actions

1. Copy the relevant D118/D120/D131/D239-D241 conclusions into a concise
   source-backed D242 contract, avoiding internal shorthand in the main prose.
2. Write a source/code ledger with anchors for all five CBL objects.
3. Write a hypothesis-node table that classifies current options:
   ordinary active `lamb_cbl`, paper-zero lambda-only, total bank-effect zero,
   no-CBL robustness, boundary-aware prior, joint total-coefficient
   reparameterization, and limited-B16 restricted work surface.
4. Write a validator that checks required anchors, classifications, and
   forbidden overclaim phrases.
5. Update the master program with D242 and stage the plan/package.

## Closure Rule

D242 closes as one of:

- `D242_ACTIVE_CBL_FULL_BGS_CONTRACT_BUILT_FINAL_BGS_BLOCKED`;
- `D242_ACTIVE_CBL_CONTRACT_BLOCKED_MISSING_ANCHORS`;
- `D242_OVERCLAIM_VETO_FAILED`.
