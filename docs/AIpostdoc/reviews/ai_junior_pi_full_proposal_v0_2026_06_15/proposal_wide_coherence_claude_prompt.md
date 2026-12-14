# Claude Read-Only Prompt: Proposal-Wide Coherence Review

You are a read-only reviewer. Do not edit files. Do not propose a new proposal. Review the live
AI Junior PI / AI PostDoc proposal as one reader-facing artifact after the prior-art/tools repair.

Primary artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Local review to audit:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/proposal_wide_coherence_review_2026_06_18.md
```

Plan/evidence contract:

```text
docs/plans/ai_postdoc_proposal_wide_coherence_review_after_prior_art_repair_2026-06-18.md
```

Please answer as a skeptical senior academic-industrial reviewer who has seen many vaporware AI
proposals. Also briefly consider a builder/implementer, vaporware-tired panelist, educated outsider,
and friendly skeptical colleague.

Questions:

1. Does the proposal now tell one coherent story, or does it still feel like accumulated strong parts?
2. Can the reader understand the product, the pain, the first build, the role of existing tools, the
   benchmark contract, and the six-month ask?
3. Does any section create negative emotion: boredom, suspicion, irritation, "this is paperwork,"
   "this is just a wrapper," or "why am I reading this?"
4. Are the local same-artifact fixes proposed in the local review sufficient and correctly scoped?
5. Are there any must-fix issues before closing this coherence gate?

Return a concrete verdict using one of:

```text
PASS
PASS_WITH_LIMITS
REPAIR_REQUIRED
FAIL_RETHINK_SPINE
```

If `REPAIR_REQUIRED`, list only same-artifact repairs that should be done now. If `PASS_WITH_LIMITS`,
name limits that should not block closure. Do not claim proposal acceptance, funding readiness,
implementation readiness, product capability, benchmark execution, AI PostDoc win over existing
tools, BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization,
or unsupervised autonomy.
