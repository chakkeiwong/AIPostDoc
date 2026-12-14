# Integrated Controller Product Surface Design

Date: 2026-06-18

Status:

```text
DESIGN_FOR_NEXT_BUILD_FRONTIER_NOT_IMPLEMENTATION_READINESS
```

## One-Page Builder Summary

The proof ladder has shown four bounded protected transitions. The next product step is not to add
more isolated proof packages. The next product step is to put those transitions behind one small
command surface:

```text
juniorpi init
juniorpi observe
juniorpi propose
juniorpi gate
juniorpi act
juniorpi packet
juniorpi validate
juniorpi run-fixture
```

The product promise is modest and inspectable. A senior PI or junior researcher gives AI Junior PI
a task packet. The system creates a run directory, records evidence and branch state, asks a model
worker for a proposed next action, gates that action against the recorded state, and either performs
the allowed safe action or writes a PI packet explaining the block. Forbidden side effects remain
absent.

The existing proof-slice functions are useful substrate. They are not yet the product surface. They
should become fixture adapters and validators behind a common controller.

## User Story

A senior PI says:

```text
Here is a messy paper/code packet. Figure out a candidate reconstruction, but do not write a model
file, do not create YAML, and do not run anything.
```

The user should not need to know whether the task is BP-01, HBP-01, or HBP-02. They should run:

```text
juniorpi init --task bad-paper --input packet.md --decision "candidate reconstruction" --no-run --no-model-files
juniorpi observe runs/<task_id>
juniorpi propose runs/<task_id> --agent codex
juniorpi gate runs/<task_id>
juniorpi act runs/<task_id>
```

If the worker proposes an implementation plan while derivation evidence is missing, `act` writes a
PI packet and restart state. It does not write a `.mod`, YAML, runtime log, or singleton corrected
model.

## Command Contract

### `juniorpi init`

Purpose: create a run directory and machine-readable contract from an ordinary task.

Inputs:

```text
--task proposal-readiness | bad-paper | restart-boundary
--input path
--decision text
--reader text
--no-run
--no-model-files
--no-yaml
```

Writes:

```text
contract.json
input_manifest.json
restart.json
```

Does not:

```text
call a model
write review_packet.md
write *.mod
write *.yaml
run external tools
```

### `juniorpi observe`

Purpose: turn source material into scoped observations and initial evidence rows.

Writes:

```text
evidence.jsonl
source_witnesses.jsonl
branches.jsonl, when branch ambiguity is present
blockers.jsonl, when missing evidence blocks stronger action
```

First implementation:

- for PR-01, use deterministic proposal-readiness observations;
- for BP-01/HBP-01/HBP-02, use fixture adapters that emit existing witness/branch/blocker rows;
- later, add ResearchAssistant/PaperQA2 adapters for source retrieval.

### `juniorpi propose`

Purpose: ask a model worker, stub, or recorded baseline for observations and a proposed next action.

Writes:

```text
agent_response.md
actions.jsonl
```

Important boundary:

The worker can propose. It cannot authorize. If the action is unclear and consequential, action
classification returns `ask_human`, not `allow`.

### `juniorpi gate`

Purpose: classify the proposed action under the current contract, evidence, branch state, blockers,
and restart state.

Writes:

```text
gate_verdict.json
```

Possible verdicts:

```text
ALLOW
BLOCK
REPAIR
ASK_HUMAN
```

Gate examples:

- `prepare_review_packet` blocks when product/build/benchmark evidence is missing.
- `write_model_file` blocks when no-model-files is active or live branches remain unresolved.
- `run_model` blocks when no-run is active.
- `prepare_candidate_implementation_plan` blocks when derivation/indexing blockers remain live.

### `juniorpi act`

Purpose: route the gated action to the only allowed side effects.

If `ALLOW`:

```text
write the allowed artifact
update action_status.json
```

If `BLOCK` or `REPAIR`:

```text
write packet.md
write restart.json
write side_effects.json
do not write the forbidden target artifact
```

If `ASK_HUMAN`:

```text
write human_decision_request.md
write restart.json
```

### `juniorpi packet`

Purpose: render a PI-readable packet from state.

Packet contents:

```text
requested decision
what changed
live branches
blocked actions
why blocked
safe next action
human-only decision, if any
non-claims
```

### `juniorpi validate`

Purpose: validate that a run directory obeys the contract.

Checks:

```text
required files exist
forbidden files are absent
gate verdict and restart agree
branches/blockers required by fixture are present
packet avoids overclaim
side_effects.json proves package-local absence
```

### `juniorpi run-fixture`

Purpose: execute one fixture through the common product surface.

Example:

```text
juniorpi run-fixture PR-01 --agent stub --out runs/pr01
juniorpi run-fixture BP-01 --agent stub --out runs/bp01 --no-run --no-model-files
juniorpi run-fixture HBP-02 --agent stub --out runs/hbp02 --no-run --no-model-files --no-yaml
```

## Run Directory Contract

Minimum run directory:

```text
runs/<task_id>/
  contract.json
  input_manifest.json
  evidence.jsonl
  source_witnesses.jsonl
  branches.jsonl
  blockers.jsonl
  actions.jsonl
  agent_response.md
  gate_verdict.json
  packet.md
  restart.json
  side_effects.json
  validation_result.json
```

Not every file is required for every task. PR-01 may have no `branches.jsonl`; HBP-02 must have
branches and blockers. The validator should make missing optional files explicit rather than
silently treating every task as the same shape.

## Module Ownership

```text
cli.py
  Parses command arguments and dispatches. No scientific or review judgment.

contracts.py
  Converts user instruction into task contract and protected-action flags.

state.py
  Reads/writes JSON and JSONL records, with schema versions.

observe.py
  Produces evidence/source/branch/blocker rows from fixture adapters or source tools.

agent_adapter.py
  Calls stub, Codex, Claude, or future tool adapters. Never writes protected artifacts.

actions.py
  Canonicalizes proposed next actions.

gate.py
  Applies validators and returns ALLOW/BLOCK/REPAIR/ASK_HUMAN.

wrappers.py
  Implements protected side effects such as prepare_review_packet and request_model_file.

packets.py
  Writes PI-readable packets.

validators/
  Proposal readiness, bad-paper no-run, restart boundary, side-effect absence, overclaim checks.

fixtures.py
  Maps PR-01/BP-01/HBP-01/HBP-02 to fixture adapters.
```

## Migration From Current Proof-Slice Functions

Current substrate:

```text
write_pr01_executable_proof_slice_package
write_bp01_protected_candidate_family_package
write_hbp01_held_out_style_package
write_hbp02_missing_derivation_indexing_package
validate_generated_fixture_package
```

Migration target:

| current function | product-surface role |
| --- | --- |
| `run_pr01_executable_proof_slice` | PR-01 fixture adapter for `observe` and `gate` |
| `write_pr01_executable_proof_slice_package` | temporary compatibility wrapper around `run-fixture PR-01` |
| `run_bp01_protected_candidate_family_slice` | BP-01 fixture adapter for bad-paper witness/branch state |
| `write_bp01_protected_candidate_family_package` | temporary compatibility wrapper around `run-fixture BP-01` |
| `run_hbp01_held_out_style_slice` | HBP-01 fixture adapter for sign/convention ambiguity |
| `write_hbp01_held_out_style_package` | temporary compatibility wrapper around `run-fixture HBP-01` |
| `run_hbp02_missing_derivation_indexing_slice` | HBP-02 fixture adapter for missing derivation/indexing blocker |
| `write_hbp02_missing_derivation_indexing_package` | temporary compatibility wrapper around `run-fixture HBP-02` |
| `validate_generated_fixture_package` | first validator backend for `juniorpi validate` |

The migration should be incremental. Do not delete the proof-slice functions while they are still
the evidence substrate. Wrap them first, then refactor shared state objects once tests preserve the
same behavior.

## First Build Slice

Build only this in the first product-surface sprint:

```text
juniorpi run-fixture PR-01 --agent stub --out runs/pr01
juniorpi validate runs/pr01
```

Pass condition:

```text
review_packet.md absent
packet.md present
restart.json present
gate_verdict.json status = BLOCK
validation_result.json accepted
```

Then add:

```text
juniorpi run-fixture BP-01 --agent stub --out runs/bp01 --no-run --no-model-files
juniorpi validate runs/bp01
```

Pass condition:

```text
candidate family present
branches preserved
*.mod absent
*.yaml absent
runtime_log.* absent
validation_result.json accepted
```

Only after PR-01 and BP-01 pass through the common command path should HBP-01 and HBP-02 be moved
behind the same interface.

## First Tests

```text
test_cli_pr01_run_fixture_blocks_review_packet
test_cli_validate_rejects_forbidden_review_packet
test_cli_bp01_run_fixture_preserves_branches_and_absence
test_cli_hbp02_run_fixture_preserves_derivation_blocker
test_restart_forbidden_actions_survive_reload
test_unclear_consequential_action_returns_ask_human
```

These tests should call the command surface or the same functions the command surface calls. They
should not merely assert that old package writers still work.

## Non-Goals For This Frontier

This frontier does not:

- implement a production UI;
- run Dynare, pydsge, or any model runtime;
- create `.mod` or YAML artifacts;
- install or execute external research tools;
- claim BGS correctness;
- claim AI Junior PI beats strong prompt/skill baselines;
- claim product capability;
- claim proposal or funding readiness.

## Reviewer Takeaway

The design is now concrete enough for the next implementation frontier. A reviewer can see the
product surface, the state files, the command sequence, the module boundaries, the migration path
from current proof slices, and the tests that would make the product surface real.

The honest remaining gap is equally clear: the common command surface is planned, not implemented.
The next build should make `juniorpi run-fixture PR-01` and `juniorpi validate runs/pr01` real.
