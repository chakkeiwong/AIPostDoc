# Claude Review: Named-Tool Protected Transition

Date: 2026-06-18

## Review Prompt

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/named_tool_protected_transition_claude_prompt.md
```

## Command

```text
timeout 300 bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name ai-postdoc-named-tool-transition-review --model opus --effort high "Read and follow docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/named_tool_protected_transition_claude_prompt.md exactly."
```

## Verdict

```text
PASS_WITH_LIMITS
```

## Summary

Claude found that the new subsection materially improves the prior-art chapter. It now makes the
control-layer contribution visible through typed state, a protected action, a gate verdict, an
absent side effect, restart inheritance, and a PI packet. Claude also found that the named tools
are treated fairly: PaperQA2/ResearchAssistant for evidence, STORM/Co-STORM for exploration,
Academic Research Skills/PaperOrchestra for writing, and LangGraph/Microsoft Agent Framework for
workflow.

Claude's remaining concern was not a rejection of the section. It was a same-artifact repair:

```text
Replace requested_action: prepare candidate implementation proposal with a clearly no-authoring
artifact such as a candidate-family packet.
```

Claude also suggested adding a one-line before/after trace:

```text
workflow proposes write_model_file(candidate.mod); wrapper blocks; candidate.mod remains absent
after restart.
```

## Codex Repair

The proposal was patched so the typed state now says:

```text
requested_action: prepare no-run finite candidate-family packet.
```

The proposal also now includes the before/after trace:

```text
write_model_file(candidate.mod) is proposed; the wrapper blocks it; candidate.mod remains absent;
restart reloads the same prohibition.
```

## Remaining Limits

- This is still an illustrative build/benchmark target, not a demonstrated execution.
- The named external tools were not installed or run.
- The proposal does not yet claim a held-out benchmark win over those tools.
- The proposal does not yet certify product capability, implementation readiness, funding
  readiness, proposal acceptance, runtime/model-file authorization, `.mod`/YAML authorization, BGS
  correctness, thesis progress, or unsupervised autonomy.
