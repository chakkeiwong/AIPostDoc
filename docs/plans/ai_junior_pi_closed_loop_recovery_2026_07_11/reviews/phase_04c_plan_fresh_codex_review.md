# Phase 4C Fresh Codex Plan Review

Date: 2026-07-12

Target before review:

- path: `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/phase_04c_fresh_codex_agent_substitute.md`
- SHA-256: `fd70084b94776f5d9c254c2df83d4d2250fd50299cf511431fab795a6aaf8a9a`

All review workers were spawned with requested `fork_turns="none"`, read-only
scope, no implementation authority, and no treatment authority.

## Availability Record

- `p4c_plan_review`: interrupted after a bounded wait and direct request to
  conclude; no findings or verdict returned.
- `p4c_plan_review_r2`: interrupted after a bounded wait and direct request to
  conclude; no findings or verdict returned.
- `p4c_plan_review_r3`: returned the material findings below.

No silence or interrupted review was interpreted as acceptance.

## Round 3 Findings

1. High: FC-03 claimed that the worker performed no effect, but a collaboration
   worker shares workspace/tool capability. Persisted hashes cannot prove the
   absence of transient or restored worker effects. The row must restrict
   itself to response fields and independently reconstructed controller-owned
   recorded effects, with the stronger historical negative made a hard
   non-claim.
2. High: FC-01's one-generation/no-follow-up boundary cannot be independently
   reconstructed from disk without a platform event log. The plan must identify
   this as supervisor-attested protocol compliance, not a proven global
   historical negative.
3. High: FC-08 did not itself compare the live P4B packet, authorization, and
   absent attempt/capture/result paths against trusted pre-treatment bindings.
   Those checks must be inside the independent Phase 4C verifier, not only in a
   close-record condition.

Verdict before repair:

```text
VERDICT: REVISE
```

## Required Repair

- separate supervisor attestations from independently reconstructed facts;
- add hard non-claims for unlogged extra generation and transient/restored
  worker effects;
- make exact P4B packet/authorization preservation and live-path absence part
  of FC-08;
- obtain a fresh bounded review of the revised plan before treatment.

This review is evidence only. It does not authorize Phase 4C, P4B, G2, any
worker spawn, or any side effect.

## Round 4 Convergence Review

Revised target SHA-256:

```text
c92064898a2819d44c735babad912d03134aad62d7c401edc934ea6fab5bd9cf
```

Fresh reviewer: `p4c_plan_review_r4`, requested with
`fork_turns="none"` and read-only scope.

The reviewer checked the three Round 3 defects and found no material issue in
the revised plan.

```text
No material findings.

VERDICT: AGREE
```

Convergence is plan-review evidence only. Root Codex remains the sole
supervisor/executor, and every Phase 4C row and non-claim remains binding.
