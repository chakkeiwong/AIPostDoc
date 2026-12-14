# Claude Review Prompt: Panel Russian-Doll Proposal Architecture Patch

You are a read-only reviewer. Do not edit files. Review only whether the newly added `MS10P-G`
panel Russian-doll proposal architecture patch correctly addresses the user's correction:

```text
Funding/panel proposals are often layered due-diligence dossiers, not short pitch decks. A serious
proposal may be hundreds of pages if details are navigable and useful to working groups. The current
AI-Postdoc proposal is understandable but not panel-ready; it needs layered architecture, not
compression.
```

Files/sections to inspect:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
  - MS10P-G Panel Russian-Doll Proposal Architecture
  - MS10P-F Panel-dossier boundary
  - Controller Stages row 0.865

docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
  - MS10P-G Panel Russian-Doll Proposal Architecture
  - MS10P-F panel-readiness boundary
  - Micro-step table row MS10P-G

docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
  - Panel Russian-Doll Proposal Architecture Review
```

Review questions:

1. Does the patch correctly distinguish a panel due-diligence dossier from a compressed pitch deck?
2. Does it preserve the earlier good rule that the outer shell must be understandable?
3. Does it require progressively deeper, more persuasive, more technical, and more inspectable
   layers?
4. Does it catch the specific failure mode where an agent says "too long" by default for a panel
   dossier?
5. Does it catch the opposite failure mode: page count, appendix mass, or governance residue
   masquerading as due-diligence detail?
6. Does it clearly state that the current/revised PDF can be a Layer 1 prototype but not panel-ready?
7. Are the failure labels and review target strong enough for future agents to obey?

Return exactly one top-level verdict:

```text
ACCEPT
```

or

```text
BLOCK
```

If `BLOCK`, list the minimal required repairs. If `ACCEPT`, still list any non-blocking caveats.

Do not claim this patch certifies product readiness, proposal acceptance, funding readiness, or
panel readiness. It is only a controller/plan patch.
