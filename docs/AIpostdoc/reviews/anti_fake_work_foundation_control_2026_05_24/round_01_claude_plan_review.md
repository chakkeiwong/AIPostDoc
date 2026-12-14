# Round 01 Claude Plan Review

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

- Add an explicit pre-prose hard stop forbidding creation or material edits to
  `foundation_chapters.tex`, thesis chapter `.tex`, or snapshot `.tex` files until substrate
  artifacts are individually accepted under named review targets.
- Require stable machine-checkable IDs inside substrate files:
  `source_id`, `code_source_id`, `primary_foundation_id`, `source_equation_id`, `notation_id`,
  and `derivation_obligation_id`.
- Make `source_equation_inventory.md` precede and govern any locally rewritten project-notation
  equation, including didactic stripped-down equations.
- Add a hard veto against source-family summaries and foundation narrative summaries inside the
  substrate files.
- Add required review artifacts and review targets for each micro-deliverable:
  `canonical_source_registry_review`, `executable_code_registry_review`,
  `primary_foundation_selection_review`, `source_equation_inventory_review`,
  `notation_provenance_review`, `derivation_obligation_review`, and
  `gold_standard_comparator_review`.
- Require the gold-standard comparator to be selected from an actual named external source or
  thesis-quality chapter exemplar with concrete comparator fields and minimum evidence.
- Strengthen hostile fresh review so it inspects the actual artifact and at least one negative
  control artifact.
- Add a fake-work detector criterion for locally invented canonical baseline code.
- Add stop labels for missing comparator and missing code registry/no-code certificate.
- Specify concrete `AGENTS.md` and `CLAUDE.md` policy language to add.
- Add execution-time negative-control requirements for both `foundation_chapters.tex` and
  `thesis_snapshot_07.tex`.

