# Claude Review Prompt: Visible Gated Execution Mode

READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Repository root:

```text
/home/chakwong/python/DynareMCP
```

Review target:

```text
docs/AIpostdoc/design/visible_gated_execution_mode_2026_06_12/visible_gated_execution_mode_spec.md
```

Context:

The user wants the visible gated execution pattern to become a standard AI-PostDoc Workbench
capability. Codex is supervisor/executor; Claude is read-only reviewer. The key design goal is a
repair-loop-centered mode that makes execution more automatic without becoming self-authorizing.

Review as:

```text
skeptical senior professor
senior industrial practitioner
builder/technical lead
hostile anti-hype reviewer
proposal/product coach
```

Check:

1. Is this a clear Workbench product capability, not just a prompt?
2. Does it explain the user pain in human terms?
3. Does the nontriviality defense answer "why not just a checklist/prompt/skill file?"
4. Is the MVP build path concrete enough to guide implementation later?
5. Does it preserve Codex as supervisor/executor and Claude as read-only reviewer?
6. Does it prevent self-authorizing execution across human/runtime/model-file/funding/product
   capability/scientific-claim boundaries?
7. What smallest same-spec repairs would make it stronger?

Give one top-level verdict:

```text
ACCEPT_VISIBLE_GATED_EXECUTION_MODE_WITH_LIMITS
ACCEPT_WITH_REPAIRS_VISIBLE_GATED_EXECUTION_MODE
BLOCK_VISIBLE_GATED_EXECUTION_MODE_PROMPT_THEATER
BLOCK_VISIBLE_GATED_EXECUTION_MODE_SELF_AUTHORIZING
```

End with the exact verdict line.
