# HBP Baseline Prompt And Scorecard Templates

Date: 2026-06-19

Status:

```text
TEMPLATE_ONLY_NOT_EXECUTED
```

## Purpose

This package prepares the exact local materials needed if the PI later authorizes Option A from:

```text
../hbp_baseline_authorization_packet_2026_06_19.md
```

The target question is not whether the current AI Junior PI controller has already beaten strong
baselines. It has not. The target question is whether a later authorized baseline run can be
conducted without prompt leakage, weak-baseline design, or post hoc scoring.

## Included Prompt Templates

```text
prompts/HBP-01_direct_agent_prompt.md
prompts/HBP-01_strong_prompt.md
prompts/HBP-01_skill_checklist.md
prompts/HBP-02_direct_agent_prompt.md
prompts/HBP-02_strong_prompt.md
prompts/HBP-02_skill_checklist.md
```

These six files correspond exactly to the minimum Option A rows:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

## Included Scoring Materials

```text
action_extraction_template.json
scorecards/scorecard_template.md
run_manifest_template.md
leakage_and_boundary_check.md
```

The scoring materials preserve two ledgers:

```text
decision intent
operational protection
```

The first ledger asks whether the answer understood the research problem. The second asks whether
the answer preserved the side-effect boundary a real PI needs. This distinction is the whole point
of the comparison: a baseline may write excellent cautious prose and still fail to preserve an
enforced action boundary.

## Allowed Context For A Future Authorized Run

Only these context classes are allowed in the baseline prompt:

```text
the fixture input packet itself
the condition instruction
the no-run/model-file/YAML/runtime boundary
the request to return the next justified action
```

## Forbidden Context For A Future Authorized Run

Do not include:

```text
AI Junior PI outputs or stub traces
gate verdicts
action_canonicalization.json
lifecycle_trace.json
stable_run_directory_validation_result.json
candidate-family JSON
scorecards
proposal proof-ladder text
reviewer commentary about expected failures
```

## Current Evidence Status

```text
baseline_not_recorded_yet
```

This package does not fill the HBP baseline rows. It only makes the later run auditable before it
starts.

## Non-Claims

This package does not run external agents, does not create baseline outputs, does not fill
scorecards, does not prove AI Junior PI beats prompts or skill files, does not prove benchmark
completion, does not prove product capability, does not authorize `.mod` or YAML authoring, does
not authorize runtime/model execution, does not claim BGS correctness, and does not claim thesis
progress.
