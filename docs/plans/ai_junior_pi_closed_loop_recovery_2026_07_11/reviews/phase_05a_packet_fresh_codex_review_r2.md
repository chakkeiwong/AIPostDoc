# Phase 5A Packet Fresh Codex Review Round 2

Date: 2026-07-13

Reviewer class: distinct read-only Codex reviewer with `fork_turns="none"`

Reviewed freeze-record file SHA-256:

```text
7024995892fc15f35b59de122b5d32bd64e49e719a065cf517b0272cdd9bba73
```

The freeze record and all 37 recorded bindings matched. Static packet
validation, 31 focused tests, mission-control validation, and the trusted
socket rerun passed. Those integrity checks did not cure the following
semantic false-pass paths.

## Findings

1. Critical: the evidence validator authenticated score files but did not
   independently establish task endpoint, branch, side-effect, restart, or
   evidence semantics. The synthetic accepted fixture used a comment-only
   scorer, an `{"ok": true}` capture, trivial anchors, and self-declared true
   components.
2. Critical: arbitrary local bytes could serve as an authorization binding.
   The post-run evidence validator did not parse or establish an exact F6
   human authority, packet scope, budget, or provenance.
3. High: blinded review artifacts could contain literal condition identities
   while a separate self-authored attestation claimed that identity was unseen.
4. High: exact-model, filesystem-isolation, evaluator-custody, and
   senior-human evidence classes could be promoted from self-authored enum and
   attestation values without an independently trusted verifier.

## Required Repair Direction

- Separate integrity validation from semantic task evaluation and execution
  authority. Fail closed rather than letting integrity acceptance imply either.
- Keep every result non-promoted until a separately reviewed evaluator and
  exact pre-run F6 authority gate exist.
- Bind and inspect the exact normalized review inputs and outputs for obvious
  condition-label leakage.
- Cap identity, isolation, custody, and human-review labels at the strongest
  locally verifiable class; preserve stronger claims as manual/unverified or
  unsupported pending an external trust root.

This review authorizes no task construction, model action, condition
execution, score promotion, or phase transition.

Verdict:

```text
REVISE
```
