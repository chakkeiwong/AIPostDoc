# BGS D392 Appendix L Author-Code/Data Contract Search Plan

Date: 2026-07-03 HKT

## Phase Objective

D392 follows D391 by looking for the four missing Appendix L contracts in the
author-code/data/source record before any executable Appendix L seed is drafted.
It is still a no-runtime phase.  The goal is to decide whether D392 can close
the exact Appendix L seed blockers, or whether the next legitimate step is a
clearly labeled approximation-node design.

The four target contracts are:

1. private-loan stock or balance-sheet share, such as `BBP_Y`;
2. aggregate patient/borrower consumption and labor split;
3. Appendix L Moody's BAA/private-loan measurement equation;
4. numerical `Theta`/`Gamma` borrower-debt stabilizer choices.

Endpoint:

```text
D392_APPENDIX_L_EXACT_SEED_CONTRACTS_FOUND
D392_APPENDIX_L_APPROXIMATION_NODE_REQUIRED_AFTER_SOURCE_SEARCH
D392_APPENDIX_L_SEARCH_BLOCKED_BY_ACCESS_OR_AMBIGUITY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do local captured files or bounded public official-source probes reveal the missing Appendix L contracts needed for exact package-local seed authoring? |
| baseline/comparator | D391 contracts, local BGS README, local `bgs_rnk_exo.yaml`, local `BGS_est_data.csv`, captured projectlib scripts, official public projectlib paths when reachable. |
| primary criterion | A missing contract is closed only by a source/code/data row that names the object, location, and implementation role.  Absence in searched public/local surfaces only authorizes a blocker or approximation-node design, not an absence claim about private materials. |
| veto diagnostics | Treating no search hit as proof of no private code; treating `BAASpread` data-column existence as a full measurement equation; treating benchmark `GZSpread` wiring as Appendix L wiring without source evidence; inventing `BBP_Y`, aggregate splits, or `Theta`/`Gamma` choices. |
| explanatory diagnostics | Official/local source access rows, file inventory, keyword hit matrix, data-column contract, candidate-contract closure table, and D393 recommendation. |
| not concluded | No Appendix L posterior, Table L replication, Figure L.21 replication, exact author implementation recovery, paper-error claim, or final BGS completion. |
| artifact | D392 package under the durable BGS foundation corpus with search/access rows, contract table, phase result, node card, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use local captured author package first | Existing corpus manifest and D391 | It is already hashed and project-local | Snapshot may be stale or incomplete | Compare local README/file list and official public probes | baseline |
| Use bounded official public probes | Scholarly web/search default and D391 next frontier | Appendix L exactness depends on available author code/data | Network/GitHub access may fail or public repo may omit large/private outputs | Record URL, status, role, and nonclaim boundary | reviewed default |
| Treat `BAASpread` as data-present but model-wiring-open | D391 correction and local CSV header | Prevents false data-absence blocker while preserving measurement-equation discipline | Could overclaim if raw column transformation differs | Data-column row plus YAML observable check | reviewed default |
| No runtime/model authoring in D392 | D391 gate | Prevents jumping from partial contracts to pseudo-model execution | Could delay approximation branch | D392 result must nominate D393 approximation design if exact contracts remain absent | reviewed safety default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D391 exact blocker table and author/local code, not from old candidate branches. |
| proxy promotion | PASS: keyword hits and data columns are explanatory only unless they close a named contract. |
| missing stop condition | PASS: close with exact contracts found, approximation-node required, or access/ambiguity blocker. |
| hidden assumptions | PASS: every closure row must name provenance and nonclaim boundary. |
| stale context | PASS: D392 explicitly rechecks local data and bounded public official surfaces. |
| artifact irrelevance | PASS: every artifact maps to one of the four D391 blockers. |

Audit verdict:

```text
D392_PLAN_AUDIT_PASS_AUTHOR_CODE_DATA_CONTRACT_SEARCH
```

## Work Order

1. Inspect local source/code/data files for Appendix L markers and `BAASpread`
   usage.
2. Run bounded official public-source probes for the projectlib tree and small
   raw files when reachable; record access status.
3. Build keyword and contract-closure tables for the four D391 blockers.
4. Decide whether an exact Appendix L seed is authorized or whether D393 should
   design approximation hypothesis nodes.
5. Patch the master program and, if materially needed, the committee report.

## Allowed

- Package-local scripts/tables.
- Bounded public official-source probes.
- Local source/code/data inspection.
- Master-program/report patches if status changes materially.

## Forbidden

- Source YAML/data/model edits.
- pydsge/Dynare runtime, MCMC, posterior sampling, or counterfactuals.
- Broad repository clone unless explicitly needed and approved separately.
- Final Appendix L replication, paper-error, exact author-code recovery, or
  final BGS truth claims.
