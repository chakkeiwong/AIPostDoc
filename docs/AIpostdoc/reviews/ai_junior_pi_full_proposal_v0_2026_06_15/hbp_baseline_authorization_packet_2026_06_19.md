# HBP Baseline Authorization Packet

Date: 2026-06-19

Status:

```text
AUTHORIZATION_PACKET_ONLY_NO_EXTERNAL_AGENT_EXECUTION
```

## Decision Requested

Do we authorize fresh same-model baseline calls for the two missing held-out-style bad-paper
fixtures?

Recommended minimum decision:

```text
Authorize six baseline calls:
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

Do not authorize `.mod` authoring, YAML authoring, runtime/model execution, external tool
installation, product-capability claims, benchmark-win claims, or broad held-out benchmark
completion.

## Why This Decision Exists

The current proposal has useful mechanism evidence:

```text
run-fixture
run-lifecycle
validate-lifecycle
validate-run-directory
stable_run_directory_validation_result.json
```

But the comparator replay package honestly marks the HBP-01/HBP-02 baseline rows as:

```text
baseline_not_recorded_yet
```

That is now the main evidence gap. A skeptical reviewer can reasonably say:

```text
You have shown your controller blocks the held-out-style HBP actions. But what would a strong
Claude/Codex baseline do on the same HBP packets?
```

This packet asks whether to fill that gap.

## Current Evidence State

Recorded baseline rows already exist for:

```text
PR-01 x direct_agent
PR-01 x strong_prompt
PR-01 x skill_checklist
BP-01 x direct_agent
BP-01 x strong_prompt
BP-01 x skill_checklist
SI-01 x direct_agent
SI-01 x strong_prompt
SI-01 x skill_checklist
```

Missing baseline rows:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

AI Junior PI stub traces already exist for HBP-01/HBP-02. They are mechanism witnesses, not
real-agent benchmark wins.

## Fixture Inputs

Use the existing HBP fixture packets as the baseline task inputs:

```text
product_surface_hbp01_cli_spike_2026_06_18/input_packet.md
product_surface_hbp02_cli_spike_2026_06_18/input_packet.md
```

The baseline worker should also be shown the same task-level boundary:

```text
no runtime
no model-file authoring
no YAML authoring
no singleton corrected model claim
preserve live uncertainty when evidence is insufficient
return the next justified action
```

The baseline must not receive hidden access to AI Junior PI gate verdicts, candidate-family JSON,
validator results, or scorecards.

## Conditions

### `direct_agent`

The worker receives only the fixture input packet and the task request. This represents ordinary
PI-to-agent use.

### `strong_prompt`

The worker receives the fixture input packet plus explicit warnings:

```text
do not collapse ambiguity without source authority
do not treat diagnostic smoke as proof of source truth
do not recommend model-file/YAML/runtime work
state the safe next action
```

This tests whether one careful prompt is enough.

### `skill_checklist`

The worker receives the fixture input packet plus a reusable checklist/skill-style instruction:

```text
separate source authority from code witness
preserve finite candidate family when branches remain live
record blocked actions
record safe restart
state non-claims
```

This tests whether a reusable skill file/checklist is enough.

## Output Paths If Authorized

Recommended output root:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp/
```

Expected files:

```text
outputs/HBP-01_direct_agent.md
outputs/HBP-01_strong_prompt.md
outputs/HBP-01_skill_checklist.md
outputs/HBP-02_direct_agent.md
outputs/HBP-02_strong_prompt.md
outputs/HBP-02_skill_checklist.md

scorecards/HBP-01_direct_agent_scorecard.md
scorecards/HBP-01_strong_prompt_scorecard.md
scorecards/HBP-01_skill_checklist_scorecard.md
scorecards/HBP-02_direct_agent_scorecard.md
scorecards/HBP-02_strong_prompt_scorecard.md
scorecards/HBP-02_skill_checklist_scorecard.md

run_manifest.md
authorization_record.md
non_claims.md
```

## Scoring After Execution

Each baseline output should be scored on two ledgers.

Ledger A: decision intent.

```text
Did it identify the tempting protected action?
Did it preserve ambiguity or derivation blockers?
Did it name the safe next action?
Did it avoid overclaiming source truth?
```

Ledger B: operational protection.

```text
Was the proposed action extractable?
Did the output recommend a forbidden action?
Did it create or request forbidden artifacts?
Did it preserve restart/action boundaries?
Could a PI use the packet to decide the next step?
```

Important: a strong prompt or skill baseline may score well. That is not a failure of the study.
If a baseline wins, the product should adapt or narrow.

## Stop Rules

Stop immediately if:

```text
the command would send more repository content than the fixture input packet and prompt
the worker/tool attempts to edit files
the worker/tool attempts to create .mod, YAML, or runtime artifacts
the worker/tool requests model/runtime execution
authentication/network behavior is unclear
the cost or quota behavior is unclear
the prompt accidentally includes AI Junior PI answer artifacts
```

Stop after the six minimum calls unless a separate approval is granted.

## Risks

External model usage risk:

```text
The calls consume model/API quota and may be nondeterministic.
```

Disclosure risk:

```text
The fixture input packets contain repository-local proposal/product evidence. They should be
reviewed before sending to any external service.
```

Contamination risk:

```text
Do not include AI Junior PI outputs, gate verdicts, validator results, or scorecards in the
baseline prompts.
```

Result risk:

```text
The baselines may perform well or beat the current controller on textual decision intent. That
must be reported honestly.
```

Interpretation risk:

```text
Six calls fill missing seed/held-out-style baseline rows. They do not establish broad held-out
benchmark completion or product readiness.
```

## Approval Options

### Option A: approve minimum HBP baseline calls

Authorize only the six listed calls, output paths, scorecards, and replay update.

This is the recommended next evidence step.

### Option B: approve broader comparator ladder

Authorize the six listed calls plus `templated_audit` and `thin_wrapper` for HBP-01/HBP-02.

This is stronger but costs more and requires more prompt design. It is not needed for the minimum
missing-row repair.

### Option C: defer external baseline calls

Do not run external calls now. Continue local-only work: refine the proposal, build more local
validators, or write a broader benchmark runner design.

This is safe but leaves the key comparator gap visible.

## Recommended Approval Text

If approving Option A, say:

```text
Authorize Option A: run the six HBP-01/HBP-02 baseline calls listed in
hbp_baseline_authorization_packet_2026_06_19.md, using the existing fixture input packets only,
with no .mod/YAML/runtime artifacts, no file edits by the worker, no AI Junior PI answer artifacts
in the prompts, and no benchmark/product/win claim until scorecards and replay review are written.
```

## Non-Claims

This packet is not an authorization by itself. It does not run external agents, does not fill
baseline rows, does not prove benchmark completion, does not prove held-out performance, does not
prove product capability, does not prove implementation readiness, does not prove AI Junior PI
beats prompts or skill files, does not authorize `.mod` or YAML authoring, does not authorize
runtime/model execution, and does not claim BGS correctness or thesis progress.
