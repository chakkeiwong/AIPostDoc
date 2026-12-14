# CS53 Phase 00 Subplan: Corpus And Failure-Source Inventory

Date: 2026-06-21
Status: `CS54_READY_LOCAL_REVIEW_ACCEPTED`

## Objective

Identify the local evidence sources needed for a deep mechanism autopsy without turning the phase
into a file-count ledger.

## Budget And Shape

Target budget: 20-30 minutes during CS54 execution.

Output cap:

```text
maximum source classes: 8
representative artifacts per class: 1-3
minimum source classes: BGS lane, proposal-writing lane, benchmark/proof ladder, tool/prior-art integration
```

## Inputs

- Updated 96-page canonical v0.
- 49-page final main proposal candidate.
- CS51 failure-mechanism autopsy and close records.
- BGS D-lane close records and finite-family reports.
- Proposal-writing review/repair records.
- AI Junior PI proof-ladder, benchmark, comparator, and tool-integration packages.

## Required Output

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_00_corpus_inventory_result_2026_06_21.md
```

## Work

1. List source classes, not every file.
2. For each source class, record why it matters to the product argument.
3. Identify the minimum BGS artifacts needed to make the failure self-contained to a reviewer.
4. Identify the minimum proposal-writing artifacts needed to show the reader-pull/buildability
   failure.
5. Mark evidence gaps that would make later phases speculative.

Each source-class row must include:

```text
source class
representative artifacts or search patterns
failure mechanism it can support
reader-facing scene it can support
implementation/product consequence it can support
benchmark consequence it can support
known limits and private-lore risk
phase handoff
```

The phase should prefer a small number of evidence-rich source classes over a broad filename
inventory. A row that cannot explain a product or proposal consequence should be excluded or
marked as background only.

## Pass Criterion

The result gives Phases 1 and 2 a tractable evidence map with source classes, representative
artifacts, reader purpose, and known limits.

## Vetoes

- File registry without mechanism purpose.
- BGS private-lore dump.
- Proposal-writing embarrassment without product consequence.
- Missing handoff to Phases 1 and 2.

## Handoff To Phase 1

Phase 1 may start when BGS source classes and representative artifacts are identified and scoped.

## Handoff To Phase 2

Phase 2 may start when proposal-writing source classes, representative artifacts, reader-objection
evidence, same-artifact repair examples, and known limits are identified and scoped.

## Non-Claims

No proposal progress, product capability, BGS correctness, funding readiness, benchmark win, or
final evidence supplement claim.
