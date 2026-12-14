# Audit-Replicate V39 Phase 02 Material Review R6 Supplement

Date: 2026-07-12

Review name: `audit-replicate-v39-phase02-material-r6-packet-only-exception`

Supervisor/executor: Codex

Reviewer: fresh internal Codex read-only fallback reviewer

## Human Authorization And Exact Scope

The user authorized exactly one review beyond the five-round limit:

```text
I authorize one packet-only R6 review beyond the five-round limit. Keep the
implementation unchanged and expose only the missing CLI and plan review
spans.
```

This is a single-use packet-only exception. It authorizes creation of this
supplement and one read-only R6 review. It does not authorize edits to any
candidate file, a second R6 attempt, R7, Phase 02 promotion without `AGREE`, a
Phase 03A subplan, worker-output ingestion, retrieval, scientific runtime,
model/data/YAML changes, publication, commit, push, or scientific/product
claims.

Claude review remains unavailable because external-disclosure policy blocked
the earlier review before process creation. No repository content was sent.
This R6 uses a fresh internal Codex reviewer and retains the lower evidence
class recorded in R5.

## Inherited R5 Packet And Finding

R6 inherits, without modifying or re-exposing new candidate regions, the
complete R5 packet:

```text
docs/reviews/audit_replicate_v39_phase02_material_review_r5_bundle_2026_07_12.md
sha256=66e1d333aa8022d58f911a29326fd8a6ed29353f382c1be0450231deed09b7cc
```

R5 independently matched the candidate binding and found no authority or
migration bypass in its authorized regions. Its sole terminal finding was
that the packet did not expose Audit-Replicate CLI registration/dispatch or
material Phase 02 plan authority spans:

```text
docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r5_2026_07_12.md
sha256=e44916411972eb05da6d694a7422d30bb61d507575686eefd2e739afd5138391
```

R6 asks whether the exact spans below close that omission. Do not demand a
different implementation merely because the R5 packet itself is immutable.

## Unchanged Candidate Binding

Recompute the R5 aggregate over the same five named files plus all 47 regular
files in the frozen fixture. It must remain:

```text
f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca
```

Named hashes remain:

```text
a4c044a0a68384ae9a9fddedd7df4d1756c4c69ea099eeeb4773b6c4ccaee757  src/dynaremcp/audit_replicate.py
cf1364987d85cb34a465e3674a0cc7926b032f0e06fe242c38f8bbcbd19af024  src/dynaremcp/audit_replicate_profiles.py
613fd3ab64a5648a2aedf8e8213c466ee8d57169df60c9f0d13930c8efc55643  src/dynaremcp/cli.py
1290917e3d8da2971a5dfcf350b59eb00a62838ddf42a9cd25eb79f8e3756162  tests/test_audit_replicate_cli.py
03caaaaaa6b4df87c9e397732b6827c7929a11b95ac8711c6fa5ed7fd2c3e6c4  docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

Frozen fixture aggregate:

```text
1ac097399257f57ebb005fa0cede2bb1344f646b2e403ebdc72fe5eb321cce40  tests/fixtures/audit_replicate_v38_golden (47 files)
```

If any value differs, return `REVISE`. Do not review or accept a changed
candidate.

## R6 Evidence Contract

Question: do the newly exposed complete CLI and plan spans close the R5
review-surface omission and confirm that Phase 02 contains no Phase 03A CLI,
dispatch, ingestion, proposal, promotion, or execution authority?

Comparator: the unchanged R5 candidate and R5 review finding.

Primary criterion: all Audit-Replicate CLI imports, command registrations, and
dispatch branches remain Phase-02-or-earlier surfaces, while the Phase 02 plan
explicitly forbids Phase 03A and requires separate review and authorization.

Vetoes:

- candidate aggregate or any named hash changes;
- a worker-output receipt/proposal/promotion/final-packet import, subcommand,
  dispatch branch, or implicit Phase 03A action in the exposed CLI regions;
- plan language authorizing Phase 03A, definition mutation, promotion, worker
  ingestion, or scientific/runtime action;
- a Phase 02 pass path that bypasses material review convergence;
- any still-truncated relevant registration, dispatch, promotion, forbidden-
  action, handoff, or stop block.

Not concluded: Phase 03A safety or authorization, worker safety, arbitrary-
paper support, scientific validity, product readiness, or replication success.

## Newly Exposed Complete CLI Surfaces

### Audit-Replicate Imports

```bash
sed -n '1,43p' src/dynaremcp/cli.py
```

This is the complete Audit-Replicate import list. It must contain no Phase 03A
receipt, proposal, promotion, or worker-output entry point.

### Audit-Replicate Command Registration

```bash
sed -n '439,889p' src/dynaremcp/cli.py
```

This is the complete contiguous Audit-Replicate subparser registration block,
from creation of the `audit-replicate` parser through its last `check-action`
argument. The next top-level parser begins at line 891. There must be no Phase
03A command or implicit worker-output/proposal/promotion surface.

### Audit-Replicate Dispatch

```bash
sed -n '1266,1496p' src/dynaremcp/cli.py
```

This is the complete contiguous `if args.command == "audit-replicate"` branch,
from its opening through the last `check-action` return. The next top-level
dispatch branch begins at line 1498. Every registered Audit-Replicate command
must terminate inside this block; no Phase 03A dispatch may exist.

## Newly Exposed Material Phase 02 Plan Surfaces

### Authorization, Objective, And Skeptical Boundary

```bash
sed -n '1,90p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

### Defaults, Required Absence Test, And Promotion Gate

```bash
sed -n '246,323p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

This includes the explicit test requiring no worker
receipt/proposal/promotion/final-packet schema or CLI command and the complete
Phase 02 promotion criteria through material review convergence.

### Forbidden Actions, Handoff, And Stop Conditions

```bash
sed -n '338,394p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

This is the complete contiguous boundary from forbidden actions through exact
next-phase handoff and Phase 02 stop conditions. Phase 03A must remain a
separately drafted, reviewed, and authorized future phase; definition mutation
belongs to a later Phase 03B protocol.

## Required Skeptical Checks

1. Recompute the exact unchanged aggregate before review.
2. Confirm the three CLI spans are complete for Audit-Replicate imports,
   command registration, and dispatch.
3. Enumerate every registered Audit-Replicate subcommand and confirm each has
   a corresponding dispatch branch, with no hidden fallthrough that creates a
   Phase 03A action.
4. Confirm no exposed import, registration, or dispatch name implements worker
   output, receipt, proposal, promotion, final packet, or Phase 03A.
5. Confirm the plan makes absence of those surfaces a test and promotion
   condition, forbids their implementation, and hard-stops Phase 03A pending a
   separately drafted/reviewed plan and new authorization.
6. Confirm the plan does not allow local tests to substitute for material
   review convergence.
7. Return `REVISE` for a material CLI/plan authority gap or any still-omitted
   relevant body. Do not return `REVISE` merely to request already complete R5
   bodies that R5 reviewed without finding a bypass.

## Required Output

Return findings by severity with exact file/line references. State whether the
full candidate binding, inherited R5 bundle hash, and inherited R5 review hash
were recomputed. End with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
