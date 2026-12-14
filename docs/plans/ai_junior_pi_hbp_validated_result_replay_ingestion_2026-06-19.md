# AI Junior PI HBP Validated Result Replay Ingestion Plan

Date: 2026-06-19

Status:

```text
LOCAL_REPLAY_PLUMBING_NO_EXTERNAL_AGENT_EXECUTION
```

## Frontier

The live frontier is:

```text
AUTHORIZE_OPTION_A_HBP_BASELINES_OR_CONTINUE_LOCAL_CONTROLLER_BUILD_AFTER_RESULT_VALIDATOR
```

This plan takes the local-only branch. It connects the new HBP baseline result validator to the
local comparator replay assembler.

## Skeptical Plan Audit

Potential flaw: the project can validate a future HBP result directory but the replay package still
marks HBP rows as missing forever.

Repair: teach `replay-comparator` to inspect an HBP baseline result root. If validation accepts,
replay records the six HBP baseline rows. If validation blocks, replay keeps the missing-row state.

Potential flaw: blocked validation could be misreported as a replay failure.

Repair: missing or blocked HBP result packages remain nonfatal for local replay. They are recorded
as `baseline_not_recorded_yet` with validator status, not as successful evidence.

Potential flaw: replay ingestion could silently create a benchmark win claim.

Repair: replay rows preserve `fresh_execution: false`, record `replay_ingested_after_validation`,
and keep non-claims including no benchmark completion, no product capability, and no AI Junior PI
win over baselines.

Potential flaw: accepted HBP scorecards could be copied without action-extraction evidence.

Repair: accepted ingestion requires `validate-hbp-baseline-results` acceptance, which already checks
six outputs, six scorecards, six action-extraction records, exact authorization, non-claims, and
forbidden-artifact absence.

Audit verdict:

```text
PASS_FOR_LOCAL_REPLAY_INGESTION_PLUMBING_ONLY
```

## Work Items

1. Add optional/default HBP result root handling to:

```text
python -m dynaremcp.ai_junior_pi_cli replay-comparator --out <dir>
```

2. If HBP result validation blocks, preserve current missing-baseline replay rows.

3. If HBP result validation accepts, ingest six HBP result rows into replay manifest, action
extraction replay, scorecard replay, and side-effect replay.

4. Add tests for:

```text
default missing HBP results remain missing
accepted synthetic HBP results are ingested
blocked HBP results do not masquerade as accepted replay
```

5. Generate a durable current replay package showing the present missing-HBP state with validator
status.

## Non-Claims

This plan does not authorize or execute baseline calls, does not create baseline outputs, does not
fill real HBP scorecards, does not prove benchmark completion, does not prove product capability,
does not prove AI Junior PI beats prompts or skill files, does not authorize `.mod` or YAML
authoring, does not authorize runtime/model execution, does not claim BGS correctness, and does not
claim thesis progress.
