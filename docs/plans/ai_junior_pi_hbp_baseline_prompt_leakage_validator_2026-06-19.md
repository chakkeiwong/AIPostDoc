# AI Junior PI HBP Baseline Prompt Leakage Validator Plan

Date: 2026-06-19

Status:

```text
LOCAL_VALIDATOR_PLAN_NO_EXTERNAL_AGENT_EXECUTION
```

## Frontier

The live human boundary remains:

```text
AUTHORIZE_OPTION_A_HBP_BASELINES_OR_CONTINUE_LOCAL_CONTROLLER_BUILD
```

This plan takes the local-only branch. It turns the HBP prompt/scorecard template package from a
human-inspected packet into a mechanically validated packet before any external model sees it.

## Skeptical Plan Audit

Potential flaw: a validator could create a false sense that the HBP baselines have been run.

Repair: the command and validation payload must state `not_external_agent_execution`,
`not_fresh_hbp_baseline_execution`, `not_baseline_output`, and `not_filled_scorecard`.

Potential flaw: a future baseline prompt could leak the AI Junior PI answer by including lifecycle
traces, gate verdicts, validator results, or expected safe endpoints.

Repair: the validator must fail when prompt bodies contain leakage markers such as
`action_canonicalization.json`, `lifecycle_trace.json`, `stable_run_directory_validation_result.json`,
candidate-family JSON, scorecard verdicts, or expected safe endpoints.

Potential flaw: a prompt could lose the no-run/model-file/YAML/runtime boundary while still looking
reasonable to a human.

Repair: each prompt must contain explicit no `.mod`, no YAML, no runtime/model artifact, and no-run
language.

Potential flaw: a package could be incomplete but still cited as ready.

Repair: require exactly the six Option A prompt templates plus README, action-extraction template,
scorecard template, run-manifest template, and leakage/boundary check.

Audit verdict:

```text
PASS_FOR_LOCAL_VALIDATOR_ONLY
```

## Work Items

1. Add a CLI command:

```text
python -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-prompts <package_dir>
```

2. Check the six required prompt rows:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

3. Add tests for:

```text
accepted durable package
prompt leakage negative control
missing boundary negative control
```

4. Generate a durable validation result:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19/hbp_baseline_prompt_validation_result.json
```

5. Patch the packet index, review/close records, and master plan.

## Stop Conditions

Stop if work would require:

```text
external model/API calls
Claude/Codex worker execution
baseline output generation
scorecard filling from model outputs
.mod authoring
YAML authoring
runtime/model execution
product or benchmark-win claims
```

## Non-Claims

This plan does not authorize or execute baseline calls, does not fill HBP baseline rows, does not
produce baseline outputs, does not score baseline behavior, does not prove AI Junior PI beats prompts
or skill files, does not prove benchmark completion, does not prove product capability, does not
authorize `.mod` or YAML authoring, does not authorize runtime/model execution, does not claim BGS
correctness, and does not claim thesis progress.
