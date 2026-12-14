# Baseline/Skill/Prompt Comparator Design Close Record

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_baseline_skill_prompt_comparator_execution_design_2026-06-18.md
```

Verdict:

```text
CLOSED_PASS_BASELINE_SKILL_PROMPT_COMPARATOR_EXECUTION_DESIGN_WITH_LIMITS
```

## What Changed

Created the comparator design package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/
```

Package contents:

```text
README.md
fixture_condition_matrix.jsonl
scorecard_template.json
prompt_and_skill_pack.md
blind_reviewer_packet_template.md
action_extraction_and_adjudication_protocol.md
```

Patched the proposal packet index:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

Added review/provenance records:

```text
baseline_skill_prompt_comparator_design_review_2026_06_18.md
baseline_skill_prompt_comparator_design_claude_prompt.md
baseline_skill_prompt_comparator_design_claude_review.md
```

## Decision

CS19 closes the next skeptical reviewer gap at the design level. The proposal packet now has a
concrete answer to:

```text
Why is this not just Claude or Codex with a strong prompt, a reusable skill file, a templated audit
form, and a thin wrapper?
```

The answer is not "because our prose is better." The answer is that the comparison must test
operational protection: typed action extraction, protected-action gating, branch/restart state,
forbidden-artifact absence, validation, and PI-readable packets.

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
56 passed in 0.17s
```

Structural checks:

```text
scorecard_template.json parses as JSON
fixture_condition_matrix.jsonl parses as four JSONL rows
```

Search checks confirmed explicit design-only and non-execution labels.

## Honest Limits

No external-agent execution, real-agent benchmark, comparator result, benchmark completion,
product capability, implementation readiness, funding readiness, proposal acceptance, AI Junior PI
win over baselines, branch truth, singleton corrected model, completed derivation, BGS correctness,
thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, blinded held-out
benchmark, or unsupervised-autonomy claim is made.

Claude review was not obtained because external disclosure was blocked by the approval reviewer.

## Required Next Frontier

```text
COMPARATOR_REPLAY_RUNNER_DESIGN_OR_RECORDED_BASELINE_REPLAY_PACKAGE
```

The next frontier should stay no-external-agent by default: use recorded baseline calibration
outputs and current AI Junior PI stub traces to design or build a replay package that produces the
same run-directory/scorecard shape. Fresh baseline execution with Claude/Codex remains a separate
authorization boundary.

