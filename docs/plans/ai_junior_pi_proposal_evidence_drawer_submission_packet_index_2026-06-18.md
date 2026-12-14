# AI Junior PI Proposal Evidence-Drawer And Submission Packet Index

Date: 2026-06-18

Master-program row: `0.859CS4`

## Objective

Create a human-readable proposal packet index for the live 89-page AI Junior PI / AI PostDoc
proposal. The packet should help a skeptical senior academic-industrial reviewer decide how to
read the proposal and which evidence drawer answers which natural objection.

The artifact must be a reader aid, not an internal file ledger. It should tell the reviewer what
to read first, what to inspect if they doubt the product, what evidence exists, what evidence is
still missing, and what decision is being requested.

Live proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- The packet could become a filename index, reviving the user's original objection.
- The packet could sound defensive, as if appendices exist to prevent blame rather than to reward
  curiosity.
- The packet could imply proposal acceptance, funding readiness, implementation readiness, or
  product capability.
- The packet could hide missing proofs behind smooth language.
- The packet could duplicate the proposal instead of creating a reading path.

Repairs:

- Organize by reviewer question, not artifact name.
- Keep the first page human: what this is, why it is worth reading, and what the decision is.
- For each evidence drawer, state the skeptical question, the one-sentence answer, where to look,
  what the drawer proves now, and what it does not prove yet.
- Include an honest missing-proof map without turning it into a governance section.
- Use local target-reader review and Claude read-only review.

## Evidence Contract

Question:

```text
Can a skeptical reviewer use the packet index to navigate the proposal and evidence drawers without
feeling punished by internal artifacts?
```

Primary criterion:

```text
The packet makes the proposal easier and more emotionally satisfying to read: it tells the reviewer
what to read first, how to test the core product claim, how existing tools are treated, what the
benchmark would prove, what evidence exists now, and what proof remains missing.
```

Veto diagnostics:

- The packet is mainly a list of filenames.
- The packet is mainly a defensive compliance note.
- The packet makes claims stronger than the proposal supports.
- The packet does not state the requested decision.
- The packet does not help a reviewer answer "is this just a prompt/wrapper/text-file archive?"
- The packet does not distinguish proposal evidence from implemented product evidence.
- The packet would make a tired reviewer less willing to read the proposal.

Explanatory diagnostics:

- Which drawer creates the most trust?
- Which drawer still feels thin?
- Which missing proof matters most before submission or external review?
- Whether the proposal body itself needs a small same-artifact repair after writing the packet.

Non-claims:

- No proposal acceptance.
- No funding readiness.
- No implementation readiness.
- No product capability.
- No benchmark execution or AI PostDoc win over baselines/existing tools.
- No exhaustive market survey, final dependency selection, license/security review, or
  third-party install/run.
- No BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML
  authorization, or unsupervised autonomy.

## Planned Artifacts

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/submission_packet_index_reader_review_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/submission_packet_index_claude_prompt.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/submission_packet_index_claude_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/submission_packet_index_close_record.md
```

## Planned Steps

1. Add active row `0.859CS4` to the master plan.
2. Draft the reader-facing packet index.
3. Run local target-reader review.
4. Ask Claude for a bounded read-only skeptical review.
5. Repair the same packet if review finds fixable reader-risk.
6. Patch the proposal only if the packet reveals a same-artifact proposal failure.
7. Write close record and update the master-plan row.
