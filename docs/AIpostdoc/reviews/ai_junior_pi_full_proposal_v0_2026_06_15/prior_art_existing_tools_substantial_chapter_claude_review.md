# Claude Review: Substantial Prior-Art And Existing-Tools Chapter

Date: 2026-06-18

## Review Prompt

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/prior_art_existing_tools_substantial_chapter_claude_prompt.md
```

## Round 1 Verdict

```text
PASS_WITH_LIMITS
```

Claude found that Section 14 is now much closer to a serious prior-art chapter than a defensive
name-drop. It credited the coverage of:

- retrieval/PaperQA2;
- reasoning and tool-use lineages;
- autonomous research systems;
- writing/proposal systems;
- orchestration substrates;
- local domain engines;
- explicit reuse/adapt/benchmark/build decisions.

Claude also found the section reasonably persuasive because it frames prior art as a real kill
mechanism and repeatedly separates existing tool strengths from the proposed research-control
contribution.

## Round 1 Must-Fix Limits

Claude's main limits:

1. Add adjacent `agent memory / durable state / guardrail / approval workflow` family.
2. State that the survey is representative rather than exhaustive.
3. Reduce or sharpen repeated control-layer language.
4. Add a concrete example where existing tools succeed natively but still fail the protected-work
   contract.
5. Move a canonical contribution sentence earlier.

## Codex Repair

The proposal was patched with:

- an early canonical contribution sentence:

```text
AI Junior PI is a benchmarked research-control layer over strong existing research tools: it is
not a new retriever, writer, experiment agent, orchestration framework, or skill file.
```

- representative-not-exhaustive selection rule in `The Prior-Art Map`;
- new `Memory, guardrails, and approval workflows` paragraph;
- new `Native Success, Control Failure` subsection;
- preserved bounded-evidence and non-procurement limits.

## Follow-Up Verdict

```text
PASS_WITH_LIMITS
```

Claude found the prior must-fixes materially addressed. Remaining limit: the native-success example
is still a compact illustrative miniature rather than a richer end-to-end case with named tool
instances carried through a full protected transition. This is accepted as a next-frontier limit,
not a same-artifact blocker for the current prior-art chapter.

## Non-Claims

No Claude verdict certifies exhaustive market survey, final dependency choice, license/security
review, third-party tool execution, benchmark wins, product capability, implementation readiness,
funding readiness, proposal acceptance, BGS correctness, thesis progress, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised autonomy.
