Review target: ai_postdoc_canonical_study_copy_to_chapter_bridge_review

First line exactly: ACCEPT or REJECT.

Inspect:
- AGENTS.md
- CLAUDE.md
- docs/plans/ai_postdoc_master_program_2026-05-25.md
- docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
- docs/AIpostdoc/skills/ai_postdoc/SKILL.md
- docs/plans/ai_postdoc_canonical_study_copy_to_chapter_bridge_patch_plan_2026-06-03.md

Question:
Does the patch install the missing bridge that says the reader-facing foundation chapter/Chapter 1
is the polished annotated reconstruction derived from canonical study-copy and accepted
reconstruction, not an unrelated fresh chapter and not a raw sidecar?

Reject unless the patched files:
- require MS08/foundation exposition to consume accepted study-copy/reconstruction;
- preserve canonical equation order and notation by default unless a reader-facing reason is given;
- transform study-copy annotations into readable explanatory prose;
- keep raw audit IDs, typo logs, code-alignment rows, and source-equation tables out of main prose;
- preserve the ban on verbatim source prose in final exposition while allowing attributed equations,
  notation, and equation order;
- make study-copy acceptance an unlock for writing, not final chapter acceptance;
- add failure labels for detached foundation exposition, untransformed annotations, and abandoned
  canonical order without reason.

If REJECT, list exact file-level patches required. If ACCEPT, state remaining risks briefly.
