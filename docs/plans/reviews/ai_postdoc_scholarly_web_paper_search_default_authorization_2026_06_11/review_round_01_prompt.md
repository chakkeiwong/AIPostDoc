# Claude Review Prompt: Scholarly Web And Paper Search Default Authorization Plan

You are a read-only reviewer. Do not edit files. Review this plan:

```text
docs/plans/ai_postdoc_scholarly_web_paper_search_default_authorization_plan_2026-06-11.md
```

Context:

- The repo already has strong Step 0 literature/foundation corpus rules.
- The PI wants junior-PI autonomy: public web search and paper/source search should be encouraged
  for AI-Postdoc scholarly work, rather than requiring repeated PI permission.
- The new rule must not treat search results, external code, or absence of hits as correctness,
  foundation readiness, thesis progress, or product capability.
- Separate approval must remain required for private/paywalled/large downloads, author emails,
  installs, clones when unnecessary, runtime execution, destructive actions, publication, and
  other existing approval boundaries.

Review task:

1. Decide whether the plan is safe and sufficient to patch `AGENTS.md`, `CLAUDE.md`, and
   `docs/plans/ai_postdoc_master_program_2026-05-25.md`.
2. Check for wrong baseline, proxy metrics, missing stop conditions, hidden assumptions, permission
   drift, fake-progress risks, and conflict with existing Step 0 corpus discipline.
3. Give a top-level verdict exactly one of:

```text
ACCEPT
REJECT
```

Then provide concise findings. If rejecting, state the minimal required repair.
