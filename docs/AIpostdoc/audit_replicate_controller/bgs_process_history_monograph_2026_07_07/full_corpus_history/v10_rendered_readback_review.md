# V10 Rendered Readback Review

Date: 2026-07-08

Artifact reviewed:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10.pdf
```

Text extract:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v10_pdf_text.txt
```

## Verdict

```text
V10_READBACK_PASS_WITH_LIMITS_STRUCTURE_REPAIR_NOT_PRODUCT_READINESS
```

V10 passes the local rendered-readback check for the requested structural
repair. It now reads more like shorter process-history chapters followed by a
tool-design manual. It remains a process-history and design-memory document,
not the final BGS scientific report and not a product-ready audit-replicate
controller.

## Reader-Facing Changes Relative To V9

V10 makes five concrete architecture repairs:

1. The corpus coverage chapter is split into `The Corpus Was A Map, Not A
   Mind` and `Direct Reading, Surprises, And Scene Mining`.
2. The foundation material is split into the foundation-spine turn and
   `Source-Led Derivation As The Real Baseline`.
3. The candidate-tree logic is separated from `Active Liquidity As The
   Candidate-Tree Stress Test`.
4. The tool-design part now opens with `One-Command Controller State Machine`,
   so the one-command dream is tied to durable run-directory state, gate
   transitions, resume, and invalid-stop behavior.
5. The protected-action chapter is followed by `Pilot Screening And Fresh-Paper
   Launch Gate`, which incorporates the Phase 29 local screening surface.

## Checks Observed

Rendered-heading grep found the requested structure:

```text
Candid Note About This V10 Draft
The Corpus Was A Map, Not A Mind
Direct Reading, Surprises, And Scene Mining
Source-Led Derivation As The Real Baseline
Active Liquidity As The Candidate-Tree Stress Test
One-Command Controller State Machine
Protected Actions And Pilot Launch Packets
Pilot Screening And Fresh-Paper Launch Gate
Part I / Part II / Part III
```

Stale current-version wording check:

```text
rg "This V9 monograph|What V9 still|serious V9 checkpoint|This V9 draft|current V9|V9 checkpoint"
```

Result: no hits in the V10 extracted text.

Word count comparison:

```text
V9 extracted text: 22,638 words
V10 extracted text: 25,198 words
```

PDF metadata:

```text
V10 page count: 88 pages
```

## Persona Readback

Senior PI: V10 is easier to navigate than V9 because the history is no longer
one long chain of episodes. The tool-design chapters now make the future
controller object more concrete: run directory, state machine, protected
actions, pilot screening, and invalid-stop control.

First-year PhD student: V10 is still dense, but it gives more doors into the
story. The student can first understand that the corpus inventory was only a
map, then see how direct reading and surprises became lessons, then see why
source-led derivation and active liquidity were separate problems.

Future tool developer: V10 is more actionable than V9. The new state-machine
chapter and pilot-screening chapter identify objects that can become schemas,
commands, validators, and launch gates.

Skeptical reviewer: The nonclaims are preserved. V10 does not claim product
readiness, universal replication ability, exact BGS replication, full corpus
line-by-line reading, or launched fresh-pilot evidence.

## Remaining Limits

V10 is not a 100--200 page full memoir and does not claim total historical
absorption. It is a stronger process-history/tool-design checkpoint. The next
controller frontier remains either explicit authorization for the bounded
fresh small-paper pilot or further local-only preparation that stays inside
protected-action boundaries.
