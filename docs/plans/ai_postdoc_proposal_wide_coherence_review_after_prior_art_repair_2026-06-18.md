# AI PostDoc Proposal-Wide Coherence Review After Prior-Art Repair

Date: 2026-06-18

Master-program row: `0.859CS3`

## Objective

Review the live AI Junior PI / AI PostDoc proposal as one reader-facing artifact after the
prior-art and existing-tools chapter repair. The question is not whether each section has local
substance. The question is whether the whole proposal now tells one persuasive, professional,
human-readable story to a skeptical senior academic-industrial reviewer who has seen many
vaporware AI pitches.

Live proposal:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

Rendered PDF:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Risks:

- A proposal-wide review could become praise for accumulated labor instead of a hostile reader
  test.
- A review could mistake page count, filenames, ledgers, or prior close records for persuasion.
- A review could preserve locally correct sections that make the full proposal feel repetitive,
  defensive, or tiring.
- A review could ask for more material when the better repair is compression, reordered emphasis,
  or a clearer first sentence.
- A review could overclaim proposal readiness, funding readiness, implementation readiness, or
  product capability from a coherence read.

Repairs:

- Read across the full proposal spine: opening, product definition, two flagship capabilities,
  architecture/build plan, unified control plane, prior art, benchmark contract, roadmap,
  adoption/trust path, evidence drawers, proof boundaries, and closing.
- Use multiple personas: skeptical senior academic-industrial reviewer, builder/implementer,
  vaporware-tired panelist, educated outsider, and friendly skeptical colleague.
- Ask explicitly whether any section creates negative emotion: boredom, suspicion, irritation,
  "this is paperwork," "this is still just a wrapper," or "why am I reading this?"
- Separate same-artifact fixes from later evidence or implementation frontiers.
- Use Claude as read-only reviewer, but do not let Claude acceptance substitute for the local
  target-reader test.

## Evidence Contract

Question:

```text
Does the live 89-page proposal now work as one coherent proposal for a serious 3-6 month AI
Junior PI / AI PostDoc product-research program?
```

Primary criterion:

```text
A skeptical senior academic-industrial reviewer can understand the purpose, feel the pain, see
the proposed product, visualize the first build, understand why existing tools are reused rather
than ignored, see how the benchmark can falsify the work, and finish with a clear memory of why
the project is worth months rather than days.
```

Veto diagnostics:

- The proposal feels like accumulated strong parts rather than one story.
- The product purpose becomes unclear after the prior-art/tools chapter.
- The build plan still feels like slogans, names without content, or a weekend wrapper.
- Existing tools make the proposal look redundant rather than better framed.
- The benchmark contract is too far from the product story or too hard to remember.
- Evidence drawers or proof boundaries read as defensive compliance instead of reader-useful
  evidence.
- The closing is forgettable or fails to return to the human problem.
- Any section creates enough reader fatigue that a reviewer would look for a professional excuse
  to stop reading.

Explanatory diagnostics:

- Which sections create reader pull?
- Which sections create trust?
- Which sections still feel repetitive or defensive?
- Where does the reader most need a transition sentence?
- What same-artifact repair would most improve the probability that a human keeps reading?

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
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/proposal_wide_coherence_review_2026_06_18.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/proposal_wide_coherence_claude_prompt.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/proposal_wide_coherence_claude_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/proposal_wide_coherence_close_record.md
```

If same-artifact fixes are required, patch the live proposal, rebuild the PDF, rerun text/log
checks, and record the repair in the close record.

## Planned Steps

1. Add active row `0.859CS3` to the master plan.
2. Run local proposal-wide multi-persona review.
3. Ask Claude for a bounded read-only proposal-wide coherence review.
4. Patch same-artifact issues if either review identifies fixable reader-risk.
5. Rebuild PDF and run focused checks if patched.
6. Write close record and update the master-plan row.
