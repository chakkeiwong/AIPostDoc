# Round 05 Claude Plan Review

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

- Add a hard gate that `scholarly_foundation_chapter_review` and
  `hostile_fresh_scholarly_review` are invalid to run unless all referenced `source_equation_id`,
  `notation_id`, `derivation_obligation_id`, and `code_alignment_id` rows already exist in
  accepted substrate review artifacts.
- Require every nontrivial source-grounded displayed equation to have both machine-readable TeX
  metadata and an adjacent reader-visible citation or source-equation reference.
- Require review templates to include mandatory negative-control checklist rows for missing
  `\label`, visible citation, `foundation_equation_id`, `source_id`, `source_equation_id`,
  `notation_id`, `derivation_obligation_id`, `code_alignment_id` or certificate, accepted substrate
  review artifacts, and generic textbook paraphrase without source grounding.
- Require `scholarly_foundation_chapter_review` to actively apply the gold-standard comparator as
  a scoring instrument.
- Make older foundation-readiness and thesis-readiness review targets non-authoritative unless
  they enforce the new substrate and equation-level schema.
- Ban simplified, stripped-down, didactic, or baseline equations unless recorded as transformations
  of a specific `source_equation_id` with a derivation row explaining the reduction.
- Add a fake-work veto when fewer than 100 percent of displayed equations have accepted
  source-and-derivation linkage, even if prose has honest non-claims.
- Mark the 2026-05-23 failed foundation and Snapshot 07 files as mandatory regression fixtures in
  `AGENTS.md` and `CLAUDE.md`.

## Loop Status

This was the fifth plan-review round. The plan-review loop reached the user-specified maximum
without Claude acceptance.

