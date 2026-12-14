# Round 04 Claude Plan Review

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

- Add a hard patch requirement for `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md`.
- Add a hard patch requirement or explicit deprecation for
  `docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md`.
- Add a hard patch requirement or explicit demotion for
  `docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md`.
- Specify concrete schema/veto changes for
  `docs/AIpostdoc/templates/foundation_coverage_gate_template.md`.
- Specify concrete schema/veto changes for
  `docs/AIpostdoc/templates/foundation_package_template.md`.
- Require mechanical negative-control mapping under patched templates and reviewer rules, not only
  conceptual checks.
- Use one canonical equation-ID field name everywhere.
- Add explicit rule that pre-substrate explanatory foundation prose in any review/report/template
  artifact fails `fake_work_detection_review`.

