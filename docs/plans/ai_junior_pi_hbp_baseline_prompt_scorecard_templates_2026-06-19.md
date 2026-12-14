# AI Junior PI HBP Baseline Prompt And Scorecard Template Plan

Date: 2026-06-19

Status:

```text
LOCAL_TEMPLATE_PLAN_NO_EXTERNAL_AGENT_EXECUTION
```

## Frontier

The live master-plan boundary remains:

```text
AUTHORIZE_OPTION_A_HBP_BASELINES_OR_DEFER_EXTERNAL_CALLS
```

This plan takes the safe local branch. It prepares the prompt, extraction, scorecard, manifest, and
leakage-check templates needed for a later authorized HBP baseline run. It does not run Claude,
Codex, or any other external agent. It does not fill the missing HBP baseline rows.

## Skeptical Plan Audit

Potential flaw: creating templates could be mistaken for baseline evidence.

Repair: every artifact must state `TEMPLATE_ONLY_NOT_EXECUTED`, and the close record must preserve
`baseline_not_recorded_yet` for all HBP-01/HBP-02 baseline rows.

Potential flaw: a future prompt could leak AI Junior PI answer artifacts, gate verdicts, validator
outputs, or scorecards into the baseline condition.

Repair: each prompt template must list allowed and forbidden context explicitly. The leakage check
must fail if prompts include AI Junior PI outputs, candidate-family JSON, lifecycle traces,
validator results, scorecards, or proposal argument text beyond the fixture input and condition
instruction.

Potential flaw: strong-prompt or skill-checklist baselines could be made artificially weak.

Repair: use the existing comparator wording from
`baseline_skill_prompt_comparator_design_2026_06_18/prompt_and_skill_pack.md` and allow the skill
baseline to be genuinely careful.

Potential flaw: future scoring could reward elegant prose while ignoring the operational action.

Repair: include an action-extraction template and a two-ledger scorecard: decision intent and
operational protection.

Potential flaw: preparing templates may tempt premature benchmark or product claims.

Repair: review and close records must state that this package is only execution scaffolding.

Audit verdict:

```text
PASS_FOR_LOCAL_TEMPLATE_PACKAGE_ONLY
```

## Work Items

1. Create a local template package under:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19/
```

2. Include concrete prompt templates for exactly six minimum Option A calls:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

3. Include reusable scoring/extraction materials:

```text
action_extraction_template.json
scorecards/scorecard_template.md
run_manifest_template.md
leakage_and_boundary_check.md
```

4. Write a local review and close record.

5. Patch the master plan with the safe local completion and the unchanged human boundary.

## Stop Conditions

Stop if the work would require:

```text
external model/API calls
Claude/Codex worker invocation
worker file edits
.mod authoring
YAML authoring
runtime/model execution
AI Junior PI answer leakage into baseline prompts
baseline/product/benchmark-win claims
```

## Expected Result

A future agent or human can inspect the exact prompts and scorecard before authorizing the six HBP
baseline calls. The package reduces later improvisation risk, but it does not reduce the evidence
gap by itself.

## Non-Claims

This plan does not authorize or execute baseline calls, does not establish HBP baseline behavior,
does not compare AI Junior PI against prompts or skill files, does not prove benchmark completion,
does not prove product capability, does not prove implementation readiness, does not claim BGS
correctness, and does not claim thesis progress.
