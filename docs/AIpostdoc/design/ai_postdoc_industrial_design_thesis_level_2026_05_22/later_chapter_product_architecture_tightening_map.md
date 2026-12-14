# Later-Chapter Product Architecture Tightening Map

Date: 2026-05-25

Purpose: convert the accepted review weaknesses into concrete thesis deltas so later chapters
inherit Chapter 1's product-architecture clarity.

| chapter/part | current product role | weakness relative to Chapter 1 | required tightening | action | target section/body delta |
| --- | --- | --- | --- | --- | --- |
| Ch. 2 BGS Case Evidence | evidence console motivation | mostly conceptual; lacks input/output shape | add EvidenceCard fields and console output example | sample-rewrite | add paragraph/table showing rendered witness, parsed witness, conflict badge, permitted use, blocked use |
| Ch. 3 Failure Taxonomy | failure library | good surface idea but no row schema | add FailureClass schema and replay behavior | sample-rewrite | add product row showing local signal -> tempting move -> blocked claim -> allowed action |
| Ch. 5 Decision Kernel | contract panel | strong product role but no CLI payload | add ObjectiveContract payload and validator response | sample-rewrite | add example `admit_task` payload/result |
| Ch. 6 Execution Persistence | frontier queue | needs persistence object detail | add FrontierItem persisted JSON and resume flow | sample-rewrite | add example queue row and resume command |
| Ch. 8 Review Routing | authority ledger | needs ReviewEvent schema and state transition | add review event example | rewrite-now | connect review acceptance to post-acceptance weakness controller |
| Ch. 9 Witness Cards | evidence/claim map | useful but still prose-heavy | add EvidenceCard object and claim wording transition | defer | later implementation-spec expansion |
| Ch. 13 Cross-MCP Requirements | tool boundary console | already close; needs command/adapter examples | add ToolBoundary status example | defer | later MCP spec |
| Ch. 17 Review/Rollout | rollout program | risks sounding governance-only | add builder roadmap tied to MVP milestones | rewrite-now | include M1-M6 as design-to-build bridge |
| Ch. 18 Non-Claims | boundary/handoff | good non-claim ledger; needs mandatory frontier after accept | add post-acceptance weakness controller as handoff law | rewrite-now | make ACCEPT-with-weaknesses nonterminal |

## Immediate Sample Repair Set

Rewrite now:

- Ch. 8 Review Routing And Human Intervention Policy;
- Ch. 17 Review Protocol And Industrial Rollout;
- Ch. 18 Non-Claims And Future Research Program.

Reason: these chapters directly govern review acceptance, future frontier, and rollout. They should
inherit the new Phase 9 law immediately.

## Deferred Tightening

Chapters 2, 3, 5, and 6 should be next if another pass is requested. They need examples and object
payloads, but the MVP spec chapter will already carry the core schemas and CLI flow.

## Non-Claims

This map does not claim Phase 7 acceptance, implementation readiness, production readiness,
monograph completion, BGS correctness, or corrected-model status.
