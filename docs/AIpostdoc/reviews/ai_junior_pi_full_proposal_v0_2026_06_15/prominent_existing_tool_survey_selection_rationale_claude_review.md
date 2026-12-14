# Claude Review: Prominent Existing-Tool Survey And Selection Rationale

Date: 2026-06-18

## Review Prompt

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/prominent_existing_tool_survey_claude_prompt.md
```

## Round 1 Verdict

```text
PASS_WITH_LIMITS
```

Claude found that the proposal now treats the existing-tool discussion as part of the main proposal
rather than an appendix afterthought. It specifically cited:

- the early `Why This Is Not Just A Prompt` pointer;
- the `AI PostDoc As A Unified Research Control Plane` narrative;
- the dedicated `Existing Tools, Reuse, And The "Is This Just X?" Test` section;
- the `Selection Criteria`, `Tool-Family Survey And Current Decision`, and `Current Build
  Decision` subsections.

Claude also found that the proposal mostly justifies the tool choices rather than merely
name-dropping them. It credited the role-based selection framing and the explanation of what gap
AI PostDoc still owns for each tool family.

## Round 1 Must-Fix Limits

Claude's strongest remaining objection was that `best first candidates` was still supported mainly
by bounded README-level inspection and narrative argument, not by a compact comparative decision
surface.

Requested must-fix edits:

1. Add a compact comparative decision table or ledger.
2. Tie each first-choice adapter/substrate to the first proof slice.
3. Make the bounded README-level evidence status unmistakable.

## Codex Repair

The proposal was patched with:

- a bounded-evidence disclaimer under `Selection Criteria`;
- new subsection `Prototype Selection Ledger`;
- a compact role/candidate/why-first/replacement-trigger ledger;
- a `Current Build Decision` paragraph explaining why PaperQA2, ResearchAssistant, Academic
  Research Skills, PaperOrchestra, AI Scientist, Agent Laboratory, LangGraph, Microsoft Agent
  Framework, MathDevMCP, and DynareMCP are first proof-slice choices or comparator targets.

## Follow-Up Verdict

```text
PASS_WITH_LIMITS
```

Claude found that the prior must-fixes were materially addressed. The remaining limit is that the
ledger is still role-oriented rather than a full side-by-side procurement matrix. This limit is
accepted for the current proposal because the section's job is reader-facing selection rationale,
not final dependency procurement.

## Non-Claims

No Claude verdict certifies exhaustive market survey, final dependency choice, license clearance,
security review, implementation readiness, benchmark win, product capability, funding readiness,
proposal acceptance, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy.
