# Round 03 Claude Plan Review

Date: 2026-05-24
Target class: `anti_fake_work_foundation_plan_review`
Command:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

## Verdict

```text
REJECT
```

## Required Changes

- Add a hard requirement to patch
  `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md`
  itself, not just list it.
- Add an explicit comparator-before-prose veto into the concrete governance patch text.
- Add explicit governance text saying file existence or review acceptance without row-level
  evidence is invalid.
- Make hostile fresh review mandatory before foundation prose is considered accepted.
- Add a binding reviewer rule that `fake_work_detection_review` must reject both the failed
  2026-05-23 `foundation_chapters.tex` and `thesis_snapshot_07.tex`.
- Tighten equation metadata so every displayed equation has a LaTeX label plus nearby
  machine-readable annotation/table-row reference exposing IDs.
- Add a hard stop against foundation-like prose outside `foundation_chapters.tex` before substrate
  acceptance.
- Tie primary foundation choice to both equation inventory scope and comparator scope.

