# AI-PostDoc Canonical Study-Copy To Chapter Bridge Patch Plan

Date: 2026-06-03

## Objective

Patch the AI-PostDoc plans so the canonical study-copy layer is not an isolated sidecar. For DSGE
and model-foundation work, the reader-facing foundation chapter, including a Chapter 1-style
foundation chapter, must be the polished annotated reconstruction derived from the canonical
study-copy layer.

This is controller repair only. It does not write Chapter 1, create Snapshot 08, run code, install,
clone, download, commit, or push.

## Common-Sense Lesson

A human postdoc often learns a famous DSGE/macro-finance model by copying its equation order and
notation, annotating the hard parts, checking code, then rewriting that material as a readable
foundation chapter. The current controller installed the study-copy substrate, but it still leaves
implicit that the polished foundation chapter should inherit that annotated reconstruction.

## Skeptical Audit

| risk | verdict | mitigation |
| --- | --- | --- |
| Study-copy becomes a sidecar ritual and Chapter 1 becomes unrelated smooth prose | material risk | Require MS08/foundation exposition to be the polished annotated reconstruction derived from study-copy. |
| Chapter 1 copies source prose verbatim | material risk | Preserve ban on verbatim final prose while allowing canonical equation/notation/order borrowing with attribution. |
| Raw audit tables pollute the chapter | material risk | Require reader-facing annotations, not raw metadata; logs/code tables stay in sidecars or appendices. |
| Agent abandons canonical equation order in the chapter | material risk | Require canonical order/notation unless a reader-facing deviation reason is given. |
| Study-copy acceptance is treated as final chapter acceptance | material risk | Keep substrate and exposition review separate. Study-copy unlocks MS08; it does not certify MS08. |

Audit conclusion: proceed with a narrow patch.

## Required Patch

Install this bridge:

```text
canonical_model_study_copy_gate
-> derivation_based_baseline_model_gate
-> MS01-MS06 substrate
-> MS07 model reconstruction
-> MS08 polished annotated foundation chapter
```

MS08/foundation exposition must:

- follow the selected primary source's canonical equation order and notation by default;
- convert study-copy annotations into reader-facing explanation;
- use normal citations and equation references, not raw audit IDs in main prose;
- flag source typos/inconsistencies only when they help the reader, with detailed logs kept in
  sidecars/appendices;
- explain where the final exposition deviates from canonical notation/order;
- preserve derivation and code/no-run boundaries;
- not copy source prose verbatim except short attributed quotations.

## Files To Patch

```text
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

`AGENTS.md` may be patched only if needed for consistency; the narrow plan target is the plan/subplan
and skill/reviewer surfaces requested by the user.

## Review

Claude review target:

```text
ai_postdoc_canonical_study_copy_to_chapter_bridge_review
```

Maximum rounds: 5.

Claude must reject unless the patch prevents an agent from treating the study-copy sidecar as
separate from Chapter 1/foundation exposition, and prevents final prose from either becoming raw
audit metadata or verbatim source prose.
