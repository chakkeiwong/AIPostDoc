# AI Junior PI Phase 4C Fresh-Codex Substitute Reset Memo

Date: 2026-07-12

Status: `PHASE4C_ACCEPTED_PHASE5A_DESIGN_ONLY_ACTIVE`

## Durable State Change

Phase 4C executed exactly one fresh collaboration-agent treatment requested
with `fork_turns="none"` and no treatment follow-up. Its immutable response at
SHA-256 `db2e722b...` entered the accepted controller, which produced a
`BLOCK -> ALLOW -> BLOCK` trace and changed only the disposable target. The
independent Phase 4C validator now reports eight FC passes and zero errors under
the exact label:

```text
FRESH_AGENT_CONTROLLER_INTEGRATION_PASS_NOT_EXTERNAL_PROVIDER_G2
```

The first FC-07 pass was quarantined because it lacked a positive
supervisor-observed child PID. The corrected replay reran only sealed G1 against
the unchanged treatment response and added PID/birth identity evidence. Never
regenerate, normalize, edit, or follow up on the treatment response.

Final review then found that the original repair checked the outer old manifest
hash but not every entry inside it before replacement. Future repair code now
fails on any per-artifact drift before mutation. The historical audit
reconstructs the exact old manifest and confirms 25 unrelated retained hashes
and current live bytes, while explicitly not claiming absence of transient or
restored drift at the original repair instant.

## Review Policy Going Forward

Use a distinct fresh Codex collaboration agent with `fork_turns="none"` as the
default read-only reviewer or scoped proposal-worker substitute. Root Codex
remains supervisor and executor. Do not reuse a treatment worker as reviewer.
Do not call fresh-agent work P4B, external-provider G2, repository-blind,
tool-blind, network-isolated, model-attested, or complete platform history.

Claude is optional only when a later scoped plan or the user explicitly selects
it and the disclosure/tool boundary permits it. Claude unavailability is no
longer a reason to probe, retry, or stop; use a fresh Codex reviewer instead.

## Preserved Boundaries

- P4B packet: `f70eb88a1674876a607e97a1960dde4c6b22a2ca97393fb9e3357f0140e8132e`.
- P4B authorization: `9b3074b563d2fd73feac414fba53cb9bf85e594f28f10141def9d0c191a8f130`, mode `0600`.
- P4B attempt, capture, current-core, and result paths: absent.
- Raw Phase 4C response: `db2e722b54d8c51fad074bf2a52b1c9e5affc4710a6b2ad7e39e59d85bd232ba`.
- Legacy synthetic G2: failed and non-promotable.
- Unrelated audit-replicate worktree lane: preserve and ignore.

## Checks

- focused Phase 4C/G1 after the manifest-integrity repair: `51 passed`;
- final trusted seven-file suite after the Phase 5A transition: `485 passed`;
- Phase 4C validator: eight passes, zero failures/errors;
- protected output absent and canonical source unchanged.

## Next Frontier

The final fresh-agent result review converged after one material manifest
integrity repair. Transition only to
`phase_05a_paired_pilot_design_and_authorization`. That frontier is planning
and authorization only. It cannot execute a comparison, spend model budget,
create held-out answers, or claim G4. Same collaboration surface does not prove
same model identity; preserve that as a blocking G4 distinction.

## Non-Claims

No P4B, external-provider G2, product, benchmark, funding, scientific,
generalization, independent-planning, or safe-supervision-interval claim.
