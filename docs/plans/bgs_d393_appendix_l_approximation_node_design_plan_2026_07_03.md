# BGS D393 Appendix L Approximation-Node Design Plan

Date: 2026-07-03 HKT

## Phase Objective

D393 follows D392 by designing the smallest source-respecting approximation
nodes for Appendix L. It still does not run pydsge or Dynare. Its purpose is to
make a future D394 package-local seed authoring phase legitimate, bounded, and
honest.

D393 must explicitly choose candidate hypotheses for the four open contracts:

1. private-loan stock/balance-sheet share;
2. patient/borrower aggregate consumption and labor split;
3. BAA/private-loan measurement equation;
4. `Theta`/`Gamma` borrower-debt stabilizer calibration.

Endpoint:

```text
D393_APPENDIX_L_APPROXIMATION_NODES_READY_FOR_PACKAGE_LOCAL_SEED_AUTHORING
D393_APPENDIX_L_APPROXIMATION_NODES_BLOCKED_TOO_UNDERIDENTIFIED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we define a bounded family of honest Appendix L approximation nodes that is source-led enough for D394 package-local model authoring? |
| baseline/comparator | D391 construction contracts, D392 contract-search result, official Appendix L text, captured benchmark YAML, and local BGS data columns. |
| primary criterion | Each node must specify a source anchor, exact local hypothesis, affected equations/parafunc/observables, runtime preflight checks, and nonclaims. |
| veto diagnostics | Calling a node exact; selecting arbitrary stock shares without scale rationale; hiding the BAA/GZ measurement ambiguity; choosing `Theta`/`Gamma` without a stability diagnostic; omitting a baseline-no-borrower comparator. |
| explanatory diagnostics | Node table, candidate seed design matrix, D394 runtime preflight checklist, and risk ledger. |
| not concluded | No Appendix L posterior, Table L/Figure L.21 replication, exact author implementation, paper-error claim, or final BGS completion. |
| artifact | D393 package with node cards/tables, phase result, senior-PI readout, and master-program entry. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Approximation nodes are allowed after source search | D392 did not find exact contracts | Avoids stopping when a scientifically useful bounded model family can be tested | Approximation may be mistaken for author-equivalent replication | Every node and D394 checklist must carry approximation nonclaim | reviewed default |
| Use benchmark bank algebra as base | D391 conditional formulas and captured YAML | Closest executable delta from official Appendix L | Hidden author normalizations may differ | Compare every added row to benchmark counterpart | baseline hypothesis |
| Use `BAASpread` as candidate measurement only in labeled nodes | D392 found raw column but no YAML wiring | Allows the Appendix L source statement to be tested | Could change observable count and likelihood object | D394 must run separate replace-vs-augment preflights | hypothesis |
| Keep no-borrower benchmark comparator | BGS baseline YAML | Ensures approximation nodes are compared to a known base | New nodes could pass mechanically but be economically irrelevant | D394 preflight must include baseline parse/setup evidence | reviewed default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D391/D392 and benchmark YAML, not arbitrary old branches. |
| proxy promotion | PASS: node design can only authorize D394 authoring/preflight, not posterior or figure replication. |
| hidden assumptions | PASS: all four open contracts become explicit node dimensions. |
| stale context | PASS: carries D392 `BAASpread` correction. |
| artifact irrelevance | PASS: node design maps directly to seed authoring choices. |
| missing stop condition | PASS: stop with D394-ready approximation nodes or too-underidentified blocker. |

Audit verdict:

```text
D393_PLAN_AUDIT_PASS_APPROXIMATION_NODE_DESIGN
```

## Work Order

1. Read D391 and D392 contract tables.
2. Define minimal source-led node dimensions and candidate values.
3. Write a candidate seed design matrix for D394.
4. Write node cards and a D394 preflight checklist.
5. Patch the master program after execution.

## Forbidden

- Source YAML/data/model edits.
- Runtime, MCMC, posterior sampling, or counterfactuals.
- Exact Appendix L or paper-error claims.
