# Generic Blind Review v2 Unseen Ramey Evaluation

Date: 2026-07-21  
Lane: `audit_replicate_controller` only  
Status: `skeptically_audited_execution_in_progress`

## Objective

Run one bounded, source-only evaluation of the generic blind-review v2
mechanism contract on a locally available paper/code corpus that did not inform
the contract design. The target is Ramey (2011), *Identifying Government
Spending Shocks: It's All in the Timing*.

This is not an exact-replication attempt. Author code will not be executed.

## Research Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Can two fresh workers use the v2 mechanism matrix to produce a source-anchored, independently challenged audit of an unseen paper/code package without answer-key access? |
| Mechanism under test | Manifest-scoped corpus, v2 mechanism rows, checked-row source anchors, finding mechanism tags, distinct discovery/red-team sessions, and deterministic controller merge. |
| Expected failure mode | Mechanism rows are filled mechanically, a cross-file paper/code mismatch is omitted, a source gap is overstated as paper error, or a static concern is promoted to runtime fact. |
| Engineering pass | v2 request/result validation, exact mechanism coverage, distinct sessions, complete dispositions, deterministic repeat validation, source preservation, and clean report rendering. |
| Scientific pass | Every high/critical final finding is source-supported and independently confirmed or narrowed; no red-team material objection is dropped; a separate scorer finds no unsupported high/critical claim. |
| Scientific non-pass | There is no frozen answer key, so no numerical recall threshold or completeness claim is permitted. Finding count and mechanism-row completion are explanatory only. |
| Continuation veto | Corpus contamination, manifest drift, worker source receipt outside the corpus, schema-invalid output requiring scientific rewriting, author-code execution, or source mutation. |
| Repair trigger | Mechanical v2 schema formatting failure with unchanged scientific content; repair only the output envelope and revalidate. No production-code repair after exposure. |

## Evidence Contract

| Item | Required evidence |
| --- | --- |
| Comparator | Paper claims/methods and author README/entrypoints/data routes within the frozen corpus. |
| Primary criterion | Valid merged finding ledger after independent red-team review, with every v2 mechanism accounted for. |
| Veto diagnostics | Unsupported high/critical claim; runtime claim without execution; missing mechanism; undeclared source path; session reuse; corpus drift; report or integrity failure. |
| Explanatory diagnostics | Findings by family/mechanism, source-gap inventory, checked/blocked/not-applicable counts, rejected/narrowed/addition counts. |
| Nonclaims | No complete defect discovery, exact replication, runtime correctness, historical environment identity, empirical re-estimation, paper-error certainty, or universal capability. |
| Durable artifact | Plan and consolidated result note in `docs/plans`; ephemeral raw run under `/tmp`. |

## Frozen Corpus

The raw corpus will contain only:

- the published-paper text extract;
- the official-author-materials README;
- `var.do`, `varpdv.do`, and `varspf.do`;
- `govdat3908.csv`;
- the retained public data workbook as a binary provenance witness.

Local PI notes, reviews, synthesis, equation inventories, and prior conclusions
are excluded. The source directory is copied to a fresh `/tmp` directory and
hashed before worker launch.

## Execution

```text
freeze raw source-only corpus
-> prepare v2 request in a fresh absent run directory
-> fresh discovery worker
-> controller validation and red-team binding
-> distinct fresh red-team worker
-> deterministic ingest and repeated validation
-> fresh source-support/omission scorer
-> consolidated result and closure checks
```

## Skeptical Plan Audit

`PASS`. The baseline is the implemented v2 source-review contract, not the
earlier Corenflos answer key. No proxy becomes scientific success: mechanism
completion is engineering evidence only. There is no numerical recall claim
without a frozen independent reference. The target was selected because it has
local paper, code, README, and data witnesses and was absent from the contract
design; target identity does not enter production code or tests. The smallest
diagnostic is request preparation and corpus contamination validation before
any worker launch. A valid source-only negative result remains informative and
does not veto future runtime work. No install, network, GPU, author-code
execution, source mutation, publication, commit, push, or destructive action is
required.

## Stop Conditions

Stop on source-boundary violation, corpus drift, repeated schema-invalid worker
output that would require scientific rewriting, unsupported high/critical
claims that cannot be narrowed from source, or any need to execute author code.
Do not stop merely because the paper package lacks a runtime witness or exact
reproduction path; record that as a source gap.

