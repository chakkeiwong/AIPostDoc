# AI Junior PI Controller Lifecycle Packet/Proposal Refresh

Date: 2026-06-19

## Frontier

`CONTROLLER_BUILD_PATH_PACKET_TO_PROPOSAL_REFRESH_OR_FRESH_HBP_BASELINES`

This plan executes master-program row `0.859CS26` on the safe local-only branch. Fresh HBP
baselines would require explicit external-model authorization, so the default action is to make the
reader-facing packet and proposal point to the newly concrete controller lifecycle evidence.

## Question

Can a skeptical proposal reader now find the controller mechanism that distinguishes AI Junior PI
from a prompt or skill file: worker proposal, action canonicalization, gate decision, safe repair
action, lifecycle validation, and forbidden side-effect absence?

## Skeptical Audit

Material risks:

- Human-readability risk: adding more filenames could make the proposal feel like a ledger again.
- Vaporware-defense risk: merely naming `action_canonicalization.json` is not persuasive unless the
  reader sees what it does.
- Evidence overclaim: the lifecycle package is deterministic and local; it must not become a
  product-capability, benchmark-win, or held-out-result claim.
- Stale-pointer risk: the packet still emphasizes `run-fixture` while CS25 added `run-lifecycle`
  and `validate-lifecycle`.

Audit result: proceed with a narrow reader-facing refresh. The text must explain in human language
that `run-lifecycle` shows a worker proposal being canonicalized into a protected action class
before the gate acts. It must preserve the limits: local deterministic lifecycle spine only, no
fresh baselines, no product capability.

## Evidence Contract

- Primary question: do the proposal and packet index expose the CS25 lifecycle/canonicalization
  evidence in the right reader locations?
- Comparator: pre-CS26 packet/proposal text, which pointed to `run-fixture`/`validate` but not the
  lifecycle canonicalizer or lifecycle validator.
- Pass criterion:
  - packet index mentions `run-lifecycle`, `validate-lifecycle`, and the HBP-02 lifecycle package;
  - proposal proof-ladder/evidence-drawer prose explains canonicalization without becoming a dry
    artifact list;
  - rendered PDF builds and extracted text contains `run-lifecycle`, `action_canonicalization`, and
    `canonicalize`;
  - focused tests still pass.
- Veto diagnostics:
  - LaTeX build warnings/errors/overfull/underfull/undefined-reference/citation issues;
  - proposal text claims product capability, benchmark completion, or AI Junior PI win over
    baselines from the lifecycle package;
  - packet index becomes more confusing or filename-heavy than before.
- Non-claims: no fresh HBP baseline run, no external-agent execution, no real-agent benchmark, no
  held-out result, no product capability, no implementation readiness, no benchmark completion, no
  AI Junior PI win, no runtime/model-file authorization.
- Preservation artifacts: patched packet index, patched TeX/PDF/text extraction, focused tests,
  review/close records, and master-program row update.

## Planned Actions

1. Patch the packet index Drawer 1/Drawer 2 evidence bullets.
2. Patch the proposal proof-ladder and evidence-drawer prose.
3. Rebuild/extract the proposal PDF and scan logs.
4. Run focused tests.
5. Write CS26 review/close records and patch the master program.
