# Phase F3 Round 01 Claude Review

Date: 2026-05-17
Phase: F3 fifteen-node research queue
Target class: `research_queue_governance`

## Verdict

`REJECT`

## Findings

Claude accepted the exact 15-node count, domain coverage, and global forbidden claims, but found a
traceability weakness:

- Node 14 merged `RQ-SYN-01`, `RQ-SYN-02`, `RQ-CITE-01`, and `RQ-WRITE-01` without an explicit
  merge contract;
- Node 15 merged `RQ-TOOL-01`, `RQ-TOOL-02`, and `RQ-REVIEW-01` without an explicit merge
  contract;
- the fifteen-node budget blocker should map to the queue artifact itself, not to Node 15 alone;
- Markdown and JSON needed to preserve the same merge and traceability language.

## Required Patches

1. Add explicit merge contracts to Nodes 14 and 15.
2. Require separate subsection outputs or distinct deliverables for absorbed blockers.
3. Map the budget blocker to the queue artifact itself, with Node 15 only as controller support.
4. Mirror all fixes in Markdown and JSON.
