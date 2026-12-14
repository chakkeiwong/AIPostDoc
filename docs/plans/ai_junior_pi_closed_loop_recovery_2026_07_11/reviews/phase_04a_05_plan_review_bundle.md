# Phase 4A-5 Plan And Execution-Identity Contract Review

Date: 2026-07-12

Scope: bounded read-only review of the P4A-5 subplan and normative execution-
identity/publication contract. No source edit, provider/model call, packet
freeze, authorization, live attempt, capture, current-core creation, Phase 4
result publication, or P4B authority was granted.

Claude review was unavailable because external-workspace disclosure was
rejected before transmission. One existing Codex reviewer became unresponsive;
it was interrupted and its silence was not counted. A fresh read-only Codex
reviewer then completed three substantive rounds.

## Initial Reviewed Bindings

- subplan:
  `606bb2207f52d04233cc618b10b31b364942a9d8782a112c6cfd5583db55b818`;
- normative contract:
  `c8e66bd394fa5bcd960c908e6b33f4718954938ec4934220c7ce2ddeb68290fb`.

## Round 1 Findings And Repairs

Verdict: `REVISE`.

1. The model-free G1 path prohibited a live nonce but shared an invocation
   schema that required one, so its exact nonpromotion wire contract was not
   implementable. The plan now requires disjoint live and synthetic invocation
   and stdout schemas. Synthetic objects carry the fixed
   `P4A_MODEL_FREE_NONPROMOTABLE` marker and no nonce, process identity, or
   chronology; live and synthetic parsers reject each other's schemas and any
   mixed field set.
2. The proposed G1 parent-before-child observation order depended on scheduler
   timing although no release handshake created that causality. The plan now
   keeps supervisor-owned ledger points in strict total order and treats the
   parent and child identity observations as a partial order: both are after
   spawn request and before completion, with no required relative order.

Revised bindings after round 1:

- subplan:
  `cdd26cff0ee1251926fc7f2a7c4b660d5a5c1404ac51e45c08bace5b947f9696`;
- normative contract:
  `10688d70a7d24a0fd809272c3c1d551f7d5eb0e0cf782ae7b2b420e67db0367c`.

## Round 2 Finding And Repair

Verdict: `REVISE`.

The subplan still said all monotonic values came from the supervisor, which
contradicted the independently child-attested observation. That sentence now
applies only to supervisor-owned ledger points. The child observation is bound
to the same boot monotonic domain, G1 interval, nonce, and equal birth tuple.

Revised subplan binding after round 2:

`5f07d249d0abbf90424903dec693962d3e6f659210d55ef1773c753ae9e26ab4`.

The normative contract remained
`10688d70a7d24a0fd809272c3c1d551f7d5eb0e0cf782ae7b2b420e67db0367c`.

## Round 3 Verdict

The same reviewer confirmed the ownership contradiction was closed, both
hashes matched, and no material plan contradiction remained.

`VERDICT: AGREE`

## Gate

Status: `AGREE_FOR_LOCAL_P4A5_IMPLEMENTATION_ONLY`.

The final plan-file status labels were then changed only from pending review to
reviewed for local implementation; their final hashes are recorded in the
execution ledger before source edits.

This review cannot establish P4A-4/P4A-5 implementation acceptance, G2,
provider/model behavior, product readiness, authorization, or P4B authority.
