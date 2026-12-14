# Claude Common-Sense Guardian Prompt: Reader-Pull Calibrated Threshold Installation

You are the common-sense guardian for an AI-PostDoc controller patch. Try to reject this patch
before accepting it.

Review target:

```text
ai_postdoc_reader_pull_calibrated_threshold_installation_review
```

Files to inspect:

```text
docs/plans/ai_postdoc_reader_pull_calibrated_threshold_installation_subplan_2026-06-01.md
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
docs/AIpostdoc/reviews/reader_pull_calibrated_threshold_installation_2026_06_01/installed_gate_fixture_rerun_prompt.md
docs/AIpostdoc/reviews/reader_pull_calibrated_threshold_installation_2026_06_01/installed_gate_fixture_rerun_output.md
docs/AIpostdoc/reviews/reader_pull_calibrated_threshold_installation_2026_06_01/installed_gate_fixture_rerun_aggregation.md
```

Start with exactly:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

Reject if any of these are true:

- The calibrated threshold is only in a side prompt, not installed in the official reader-pull
  templates/controllers.
- The May 31 dry-understandable fixture can still pass as proposal-ready.
- Forced-choice action tests are missing.
- `maybe_later` can pass.
- `only_with_extra_context` can pass.
- A concept slogan can count as reader pull.
- A reviewer may add missing motivation from outside the artifact.
- Clear, credible, responsible, or prototype-worthy writing can pass as proposal-pull strong.
- Common-sense readability can substitute for reader pull.
- Backstage specs, schemas, or audit appendices are forced to sell.
- The patch claims product acceptance, proposal acceptance, product capability, implementation
  readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
  monograph completion.

Required checklist:

| check | PASS/FAIL | evidence |
| --- | --- | --- |
| calibrated threshold installed in official gate template |  |  |
| calibrated threshold installed in official persona prompt |  |  |
| calibrated threshold installed in aggregation template |  |  |
| master program carries hard rule |  |  |
| AI-PostDoc skill carries hard rule |  |  |
| regression fixture updated |  |  |
| May 31 fixture blocks under installed gate |  |  |
| `maybe_later` blocks |  |  |
| `only_with_extra_context` blocks |  |  |
| concept slogan alone blocks |  |  |
| reviewer-added motivation blocks |  |  |
| backstage support remains exempt |  |  |
| no overclaim |  |  |

If rejecting, give exact file/section repair instructions.

Certification scope:

```text
calibrated reader-pull gate installation only
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.

