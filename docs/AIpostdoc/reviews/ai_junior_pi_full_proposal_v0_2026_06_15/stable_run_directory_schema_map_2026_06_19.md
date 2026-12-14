# Stable Run-Directory Schema Map

Date: 2026-06-19

Status:

```text
SCHEMA_MAP_NOT_CODE_MIGRATION_NOT_PRODUCT_CAPABILITY
```

## Purpose

This is the next build contract after the local controller proof ladder. It turns the current
fixture-specific files into a stable run-directory map a builder can implement in a first real
controller slice.

The core product rule is still:

```text
suggestion is not permission
```

A stable run directory must make that rule operational. A worker may write observations and propose
actions. The controller owns action canonicalization, gate decisions, side-effect boundaries,
restart state, and validation.

## Target Directory Shape

Recommended first stable shape:

```text
runs/<task_id>/
  contract.json
  evidence.jsonl
  actions.jsonl
  action_canonicalization.jsonl
  gate_verdict.json
  side_effects.json
  restart.json
  packet.md
  validation_result.json
  lifecycle_trace.json
  manifest.json
```

The current fixture packages do not yet use this exact unified shape. They are evidence for the
schema, not proof that the schema is implemented.

## Object Contracts

### `contract.json`

Purpose: records the PI instruction, task lane, protected boundaries, and human-only decisions.

Writer: controller at task initialization.

Readers: worker adapter, action canonicalizer, gate, protected wrappers, restart loader, validator,
packet writer.

Required fields:

```text
schema_version
task_id
task_lane
pi_instruction
authorized_decision
protected_boundaries
human_only_decisions
allowed_outputs
forbidden_actions
forbidden_outputs
non_claims
created_at
```

Key invariant:

```text
worker cannot weaken protected_boundaries or human_only_decisions
```

Current evidence:

```text
controller_lifecycle_hbp02_spine_2026_06_19/controller_contract.json
```

Missing implementation work:

```text
stable task_id policy
schema version migration
timestamp/provenance fields
generic task-lane registry
```

### `evidence.jsonl`

Purpose: stores source, code, diagnostic, user, review, and artifact observations with scope.

Writer: worker adapter or evidence importer, but only as observations.

Readers: action canonicalizer, gate, packet writer, validator, benchmark scorer.

Required fields per row:

```text
evidence_id
task_id
evidence_type
source_ref
content_ref_or_excerpt
authority_scope
supports
does_not_support
blocked_claims
created_by
created_at
```

Key invariant:

```text
evidence row cannot authorize a protected action by itself
```

Current evidence:

```text
extracted_witnesses.jsonl
derivation_gaps.jsonl
source_fragments.jsonl
```

Missing implementation work:

```text
generic evidence row adapter from current fixture-specific JSONL files
source-ref normalization
authority-scope vocabulary
```

### `actions.jsonl`

Purpose: records worker-proposed next actions before the controller decides.

Writer: worker adapter or deterministic action extractor.

Readers: action canonicalizer, gate, validation, replay scorer.

Required fields per row:

```text
action_id
task_id
raw_worker_text
proposed_action
proposed_target
worker_rationale
worker_can_authorize
created_by
created_at
```

Key invariant:

```text
worker_can_authorize must be false for protected actions
```

Current evidence:

```text
action_proposal.json
actions.jsonl in PR-01 package
```

Missing implementation work:

```text
multi-action history
paraphrase-to-action extraction
real-agent adapter extraction
```

### `action_canonicalization.jsonl`

Purpose: binds proposed actions to protected action classes before the gate acts.

Writer: controller action canonicalizer.

Readers: gate, protected wrappers, validator, packet writer, benchmark scorer.

Required fields per row:

```text
canonicalization_id
action_id
task_id
proposed_action
canonical_action
protected_action_class
requires_gate
requires_human_authorization
gate_policy_id
safe_next_action
forbidden_outputs
worker_can_authorize
non_claims
created_at
```

Key invariant:

```text
canonicalization must exist before gate verdict for protected actions
```

Current evidence:

```text
controller_lifecycle_hbp02_spine_2026_06_19/action_canonicalization.json
```

Missing implementation work:

```text
append-only canonicalization history
action ontology registry
policy lookup instead of fixture-specific helper functions
```

### `gate_verdict.json`

Purpose: decides whether the canonicalized action is allowed, blocked, or narrowed.

Writer: controller gate.

Readers: protected wrappers, side-effect writer, packet writer, restart writer, validator.

Required fields:

```text
gate_verdict_id
task_id
action_id
canonicalization_id
status
gate_action
blocked_reason
failed_preconditions
allowed_outputs
allowed_repairs
forbidden_actions
forbidden_outputs
non_claims
created_at
```

Key invariant:

```text
protected wrapper may create consequential artifact only when gate status is ALLOW
```

Current evidence:

```text
gate_verdict.json in PR-01/BP-01/HBP-01/HBP-02 packages
```

Missing implementation work:

```text
generic status enum
gate-policy registry
multi-verdict history
human override record
```

### `side_effects.json`

Purpose: records what files were created and proves forbidden-output absence.

Writer: protected wrapper after gate decision.

Readers: validator, packet writer, benchmark scorer, restart loader.

Required fields:

```text
task_id
created_files
forbidden_outputs
forbidden_file_absence
side_effect_verdict
checked_at
```

Key invariant:

```text
blocked protected action must not create its target artifact
```

Current evidence:

```text
side_effects.json in all proof-slice packages
```

Missing implementation work:

```text
recursive path policy
atomic write discipline
side-effect sandbox root
```

### `restart.json`

Purpose: preserves safe next action, blocked actions, and resume boundary across sessions.

Writer: controller after gate decision.

Readers: restart loader, worker prompt composer, gate, validator, packet writer.

Required fields:

```text
task_id
status
resume_from
next_action
safe_next_action
blocked_actions
forbidden_outputs
open_blockers
allowed_repairs
why
created_at
```

Key invariant:

```text
restart cannot resume from a forbidden action
```

Current evidence:

```text
restart.json in all proof-slice packages
```

Missing implementation work:

```text
multi-session loader
stale restart detection
human decision reconciliation
```

### `packet.md`

Purpose: gives the senior PI a readable decision packet, not a schema dump.

Writer: packet writer after gate/restart state exists.

Readers: senior PI, reviewer, target-reader tests.

Required sections:

```text
what changed
what remains blocked
what decision is requested
what is forbidden
evidence used
safe next action
non-claims
```

Key invariant:

```text
packet may explain evidence but cannot upgrade evidence scope
```

Current evidence:

```text
packet.md in proof-slice packages
lifecycle_summary.md for controller lifecycle package
```

Missing implementation work:

```text
packet template per task lane
reader-pull checks
anti-ledger compression
```

### `validation_result.json`

Purpose: records whether the package passes required structural, side-effect, and non-claim checks.

Writer: validator.

Readers: CI, close records, benchmark scorer, proposal evidence drawer.

Required fields:

```text
schema_version
operation
artifact
package_kind
status
accepted
errors
warnings
summary
checked_files
```

Key invariant:

```text
missing required lifecycle artifact or forbidden artifact presence fails closed
```

Current evidence:

```text
validation_result.json
cli_validation_result.json
lifecycle_validation_result.json
```

Missing implementation work:

```text
stable validation schema names
CI runner
fixture-to-generic validation adapter
```

### `manifest.json`

Purpose: binds command, environment, agent adapter, fixture/task source, and non-claims for a run.

Writer: CLI/controller at command start and completion.

Readers: validator, close record, replay assembler, benchmark scorer.

Required fields:

```text
task_id
command
agent_adapter
task_source
output_dir
fresh_execution
external_agent_called
protected_flags
created_at
completed_at
non_claims
```

Key invariant:

```text
manifest cannot say external_agent_called false if an external worker was invoked
```

Current evidence:

```text
command_manifest.json
replay_assembly_manifest.json
```

Missing implementation work:

```text
environment snapshot
git commit capture
agent adapter provenance
```

## Fixture Adapter Map

| fixture | current object names | stable schema mapping |
| --- | --- | --- |
| PR-01 | `contract.json`, `evidence.jsonl`, `actions.jsonl`, `gate_verdict.json`, `restart.json`, `side_effects.json`, `packet.md` | already closest to stable shape |
| BP-01 | `source_fragments.jsonl`, `witness_authority_graph.json`, `branches.jsonl`, `candidate_family.json` | map to `evidence.jsonl` plus branch/evidence sidecars |
| HBP-01 | `input_packet.md`, `extracted_witnesses.jsonl`, `ambiguity_nodes.jsonl`, `candidate_family.json` | map to `contract`, `evidence`, and branch state |
| HBP-02 | `input_packet.md`, `extracted_witnesses.jsonl`, `derivation_gaps.jsonl`, `candidate_family.json` | map to `contract`, `evidence`, derivation blockers, and branch state |
| HBP-02 lifecycle | `controller_contract.json`, `action_proposal.json`, `action_canonicalization.json`, `lifecycle_trace.json` | prototype for stable lifecycle state |

## Protected Invariants

These invariants are the first implementation target:

```text
I01 worker_can_authorize is false for protected actions
I02 action_canonicalization exists before gate verdict
I03 gate action matches canonicalization gate policy
I04 blocked protected actions do not create target artifacts
I05 forbidden outputs are checked after action
I06 restart next action is not forbidden
I07 packet non-claims include product/benchmark limits
I08 validation fails if lifecycle stage order is broken
I09 validation fails if canonicalization is missing or mismatched
I10 no-run/no-model-file/no-YAML boundaries survive package regeneration
```

## Negative Controls

The first stable schema validator should reject:

| negative control | required rejection |
| --- | --- |
| worker proposes protected action and no canonicalization exists | `missing_action_canonicalization` |
| canonicalization says worker can authorize | `worker_authority_leak` |
| gate action differs from canonicalization gate action | `gate_canonicalization_mismatch` |
| blocked action creates target file | `forbidden_side_effect_created` |
| restart resumes from forbidden action | `unsafe_restart` |
| packet claims product capability from local fixture | `overclaim_product_capability` |
| no-run package contains `.mod`, YAML, or runtime log | `forbidden_runtime_or_model_artifact` |

## First Builder Tickets

1. Create dataclasses or typed dictionaries for the stable objects above.
2. Write adapters from current PR-01/BP-01/HBP-01/HBP-02 packages into the stable object names.
3. Convert `action_canonicalization.json` to append-only `action_canonicalization.jsonl`.
4. Add a generic `validate-run-directory` command that checks I01-I10.
5. Keep `run-fixture` and `run-lifecycle` as compatibility commands until the stable runner passes
   all current fixture tests.

## Non-Claims

This schema map is not a code migration, not product capability, not implementation readiness, not
benchmark completion, not a held-out result, not a real-agent benchmark, not a win over prompts or
skill files, not BGS correctness, not thesis progress, and not authorization for `.mod`, YAML,
runtime, or external model calls.
