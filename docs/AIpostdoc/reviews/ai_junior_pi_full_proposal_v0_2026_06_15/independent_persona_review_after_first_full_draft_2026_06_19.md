# Independent/Persona Review After First Full Draft

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_independent_persona_review_after_first_full_draft_2026-06-19.md
```

Artifact reviewed:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Review mode:

```text
LOCAL_NO_DISCLOSURE_PERSONA_REVIEW
```

No Claude, web, external service, runtime, model-file work, YAML authoring, or benchmark run was
used.

## Persona Findings

| persona | likely professional objection | verdict | same-artifact repair |
| --- | --- | --- | --- |
| panel chair generalist | The document is long; tell me why I should keep reading and what status this draft has. | `FIXABLE` | Update front status after CS46 and state the new review frontier clearly. |
| senior macro-finance reviewer | I believe the BGS story only if the proposal preserves source uncertainty and does not claim BGS correctness. | `PASS_WITH_LIMITS` | Existing proof-boundary and bad-paper sections handle this; preserve non-claims. |
| industrial AI systems practitioner | I need to know what would kill the proposal: is this just prompts, wrappers, or existing tools? | `FIXABLE` | Add a visible panel kill-test response near the front instead of relying on later benchmark sections. |
| skeptical prior-art reviewer | The prior-art chapter is now substantive, but I will still ask whether a downloaded tool plus thin wrapper can match the benchmark. | `PASS_WITH_LIMITS` | Existing kill-test section handles this; front-load the question. |
| budget/program officer | Why fund six months rather than a weekend script? | `PASS_WITH_LIMITS` | Existing supervision-interval and benchmark sections answer this; make status avoid final overclaim. |
| first-year builder proxy | I can see CLI/validator direction and roadmap, but final implementation tickets still need a production architecture supplement. | `PASS_WITH_LIMITS` | Record as next-frontier risk; do not claim final dossier. |

## Converged Kill Risks

The personas converge on three live risks:

1. **Stale status risk.** The front page still said the next review question was whole-document
   assembly even though CS46 had just completed that pass.
2. **Panel kill-test visibility risk.** The proposal contains strong answers to “is this just X?” and
   “what would make us stop?”, but a busy reviewer might not see them early enough.
3. **Final-status overclaim risk.** The draft is now coherent enough to be a first full-draft
   candidate, but final proposal status still requires independent/fresh review and likely final-dossier
   expansion or compression decisions.

## Same-Artifact Repairs To Apply

Patch the front matter of `ai_junior_pi_full_proposal_v0.tex`:

- Update `Current status` to say the whole-document assembly pass is complete.
- State the next frontier: independent review or final-dossier expansion.
- Add a compact `What could still kill this proposal` paragraph naming the key failure modes:
  prompt/skill/tool baseline matches, no supervision-interval improvement, hidden implementation
  gap, weak held-out benchmark, unreadable packets, or missing prior-art/tool.

## Review Verdict

```text
PASS_LOCAL_PERSONA_REVIEW_WITH_REQUIRED_SAME_ARTIFACT_REPAIR
```

After the repair, the proposal may be labeled:

```text
LOCALLY_PERSONA_REVIEWED_FIRST_FULL_DRAFT_CANDIDATE_WITH_LIMITS
```

It must not be labeled final proposal, final dossier, funding-ready, product-ready, benchmark-complete,
or accepted.
