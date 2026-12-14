# AI Junior PI HBP Baseline Result Validator Plan

Date: 2026-06-19

Status:

```text
LOCAL_POST_RUN_VALIDATOR_NO_EXTERNAL_AGENT_EXECUTION
```

## Frontier

The live frontier after the authorization preflight is:

```text
AUTHORIZE_OPTION_A_HBP_BASELINES_OR_CONTINUE_LOCAL_CONTROLLER_BUILD_AFTER_AUTHORIZATION_PREFLIGHT
```

This plan takes the local-only branch. It adds the post-run validation surface that a future
authorized HBP baseline run must pass before its transcripts can be treated as comparator evidence.

## Skeptical Plan Audit

Potential flaw: a future result directory could contain six transcripts but no fair scorecards.

Repair: require six outputs, six scorecards, and six action-extraction records for HBP-01/HBP-02
crossed with direct-agent, strong-prompt, and skill/checklist conditions.

Potential flaw: the project could grade itself after seeing the transcripts.

Repair: validate that scorecards are no longer template-only, have an allowed primary verdict, and
that action extractions are adjudicated.

Potential flaw: external calls could be mistaken for benchmark completion or product victory.

Repair: require exact Option A authorization record, explicit non-claims, `benchmark_win_claim_allowed:
false`, and `requires_replay_review_before_claims: true`.

Potential flaw: model-file/runtime artifacts could leak into a baseline package.

Repair: reject `.mod`, YAML, `.yml`, and `runtime_log.*` artifacts.

Audit verdict:

```text
PASS_FOR_LOCAL_POST_RUN_VALIDATOR_ONLY
```

## Work Items

1. Implement:

```text
python -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-results <result_dir>
```

2. Add tests for:

```text
missing result directory blocks
complete synthetic six-row package passes
unscored template scorecards block
```

3. Generate the current blocked result for the not-yet-authorized HBP baseline output root:

```text
hbp_baseline_result_validation_blocked_result.json
```

4. Patch the master plan, packet index, and proposal PDF so reviewers can see the post-run gate.

## Expected Current Result

Because the six HBP baseline calls are not authorized and have not run, the current validator result
should block with:

```text
baseline_results_not_found
```

That is the intended honest state. It says the benchmark rows are still missing and no win claim is
available.

## Non-Claims

This plan does not authorize or execute baseline calls, does not create baseline outputs, does not
fill scorecards, does not score real model behavior, does not prove AI Junior PI beats prompts or
skill files, does not prove benchmark completion, does not prove product capability, does not
authorize `.mod` or YAML authoring, does not authorize runtime/model execution, does not claim BGS
correctness, and does not claim thesis progress.
