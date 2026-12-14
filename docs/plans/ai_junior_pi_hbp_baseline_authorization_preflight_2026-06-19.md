# AI Junior PI HBP Baseline Authorization Preflight Plan

Date: 2026-06-19

Status:

```text
LOCAL_AUTHORIZATION_PREFLIGHT_NO_EXTERNAL_AGENT_EXECUTION
```

## Frontier

The live frontier is:

```text
AUTHORIZE_OPTION_A_HBP_BASELINES_OR_CONTINUE_LOCAL_CONTROLLER_BUILD_AFTER_PROPOSAL_REFRESH
```

This plan takes the local-only branch. It adds a preflight command that checks the validated HBP
baseline prompt package and refuses to proceed unless the exact Option A authorization text is
present.

## Skeptical Plan Audit

Potential flaw: a preflight command could become a disguised execution command.

Repair: the command must never call external models, never write baseline outputs, never fill
scorecards, and must report `external_agent_called = false` and `fresh_baseline_execution = false`.

Potential flaw: the command could treat approximate approval as enough.

Repair: require the exact Option A authorization text from
`hbp_baseline_authorization_packet_2026_06_19.md`.

Potential flaw: a blocked preflight could look like a failure of the prompt package.

Repair: report prompt-validation status separately from authorization status.

Potential flaw: the proposal could hide why execution stopped.

Repair: write a durable blocked result showing planned rows, planned output files, accepted prompt
validation, missing/mismatched authorization, and non-claims.

Audit verdict:

```text
PASS_FOR_LOCAL_AUTHORIZATION_PREFLIGHT_ONLY
```

## Work Items

1. Implement:

```text
python -m dynaremcp.ai_junior_pi_cli preflight-hbp-baseline-run <prompt_package_dir>
```

2. Add tests for:

```text
blocked without exact authorization
accepted with exact authorization but still no execution
```

3. Generate the current blocked result:

```text
hbp_baseline_authorization_preflight_blocked_result.json
```

4. Patch proposal/packet/master records.

## Expected Current Result

Because Option A has not been explicitly authorized in this thread state, the current durable
preflight should block with:

```text
missing_or_mismatched_option_a_authorization
```

The blocked result is not a failure of the prompt package. It is proof that the authorization
boundary is active.

## Non-Claims

This plan does not authorize or execute baseline calls, does not fill HBP baseline rows, does not
produce baseline outputs, does not score baseline behavior, does not prove AI Junior PI beats prompts
or skill files, does not prove benchmark completion, does not prove product capability, does not
authorize `.mod` or YAML authoring, does not authorize runtime/model execution, does not claim BGS
correctness, and does not claim thesis progress.
