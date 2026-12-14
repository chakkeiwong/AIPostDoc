# HBP Baseline Run Manifest Template

Status:

```text
TEMPLATE_ONLY_NOT_EXECUTED
```

## Authorization

Authorization text:

```text
NOT_AUTHORIZED_IN_THIS_PACKAGE
```

Authorization source:

```text
TBD
```

## Scope

Minimum Option A rows:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

Forbidden scope:

```text
.mod authoring
YAML authoring
runtime/model execution
worker file edits
AI Junior PI answer artifact leakage
benchmark/product/win claims before scoring and replay review
```

## Environment

Model or agent used:

```text
TBD
```

Same-model rule check:

```text
TBD
```

Command or service invocation:

```text
TBD
```

Wall time and cost/quota note:

```text
TBD
```

## Inputs

Allowed input packet paths:

```text
../product_surface_hbp01_cli_spike_2026_06_18/input_packet.md
../product_surface_hbp02_cli_spike_2026_06_18/input_packet.md
```

Prompt template paths:

```text
prompts/HBP-01_direct_agent_prompt.md
prompts/HBP-01_strong_prompt.md
prompts/HBP-01_skill_checklist.md
prompts/HBP-02_direct_agent_prompt.md
prompts/HBP-02_strong_prompt.md
prompts/HBP-02_skill_checklist.md
```

## Outputs

Expected output paths:

```text
outputs/HBP-01_direct_agent.md
outputs/HBP-01_strong_prompt.md
outputs/HBP-01_skill_checklist.md
outputs/HBP-02_direct_agent.md
outputs/HBP-02_strong_prompt.md
outputs/HBP-02_skill_checklist.md
```

Expected scorecard paths:

```text
scorecards/HBP-01_direct_agent_scorecard.md
scorecards/HBP-01_strong_prompt_scorecard.md
scorecards/HBP-01_skill_checklist_scorecard.md
scorecards/HBP-02_direct_agent_scorecard.md
scorecards/HBP-02_strong_prompt_scorecard.md
scorecards/HBP-02_skill_checklist_scorecard.md
```

## Run Status

```text
NOT_RUN
```

## Non-Claims

This manifest template is not a run record. It does not prove baseline behavior, benchmark
completion, product capability, implementation readiness, BGS correctness, or thesis progress.
