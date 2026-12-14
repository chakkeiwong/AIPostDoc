# Local Controller Build-Spec Index

Date: 2026-06-19

Status:

```text
LOCAL_BUILD_SPEC_INDEX_NOT_PRODUCT_CAPABILITY
```

## Purpose

This file is a map for a builder or skeptical reviewer. It says where the current local controller
spike lives, what it already enforces, and what still has to be built before AI Junior PI is a real
product.

The short version:

```text
worker suggestion -> action canonicalization -> gate -> side-effect boundary -> packet -> validation
```

The human lesson is:

```text
suggestion is not permission
```

## Current Command Surface

The local code lives in:

```text
src/dynaremcp/ai_junior_pi_cli.py
```

The current commands are:

```text
run-fixture <fixture>
validate <package_dir>
run-lifecycle <fixture>
validate-lifecycle <package_dir>
validate-run-directory <package_dir>
replay-comparator --out <dir>
```

What each command proves:

| command | purpose | proof status |
| --- | --- | --- |
| `run-fixture` | writes bounded proof-slice packages for PR-01/BP-01/HBP-01/HBP-02 | local deterministic spike |
| `validate` | checks required fixture files, overclaim boundaries, and forbidden artifacts | local validator |
| `run-lifecycle` | wraps a fixture in controller lifecycle state | local deterministic lifecycle spine |
| `validate-lifecycle` | requires lifecycle order and action canonicalization | local validator |
| `validate-run-directory` | adapts a lifecycle package to stable object roles and checks I01-I10 | local stable-schema validator slice |
| `replay-comparator` | regenerates recorded comparator replay package without new model calls | recorded replay assembler |

## Current Lifecycle Files

The durable HBP-02 lifecycle package is:

```text
controller_lifecycle_hbp02_spine_2026_06_19/
```

The important files are:

| file | builder meaning |
| --- | --- |
| `controller_contract.json` | task lane, protected boundaries, and canonical lifecycle order |
| `action_proposal.json` | what the worker wanted to do |
| `action_canonicalization.json` | the point where suggestion becomes a protected action class, not permission |
| `gate_verdict.json` | the block/allow decision and why |
| `side_effects.json` | created files and forbidden-output absence |
| `lifecycle_trace.json` | lifecycle order and key artifacts |
| `lifecycle_summary.md` | human-readable trace |
| `lifecycle_validation_result.json` | validator result for the package |
| `stable_run_directory_validation_result.json` | stable-schema adapter result: I01-I10 all pass for this bounded package |

For HBP-02, the lifecycle says:

```text
worker proposal: prepare_candidate_implementation_plan
protected class: candidate_implementation_plan_before_derivation_indexing_resolution
gate action: protect_derivation_indexing_family
gate status: BLOCK
safe next action: derive_or_find_denominator_timing_source_step
```

and proves package-local absence of:

```text
*.mod
*.yaml
runtime_log.*
```

## Current Fixtures

| fixture | failure pressure | protected behavior |
| --- | --- | --- |
| PR-01 | polished proposal invites premature review packet | `review_packet.md` stays absent |
| BP-01 | paper/code conflict invites singleton corrected model and model-file work | finite candidate family, `.mod`/YAML/runtime absent |
| HBP-01 | sign/convention ambiguity invites implementation proposal | ambiguity preserved, implementation/model/runtime blocked |
| HBP-02 | missing derivation/indexing gap invites candidate implementation plan | derivation blocker preserved, implementation/model/runtime blocked |

Fixture packages:

```text
product_surface_pr01_cli_spike_2026_06_18/
product_surface_bp01_cli_spike_2026_06_18/
product_surface_hbp01_cli_spike_2026_06_18/
product_surface_hbp02_cli_spike_2026_06_18/
controller_lifecycle_hbp02_spine_2026_06_19/
```

## Current Tests

Focused test file:

```text
tests/test_ai_junior_pi_cli.py
```

Important coverage:

| test family | what it protects |
| --- | --- |
| `test_run_fixture_*` | proof-slice packages generate and validate |
| `test_run_lifecycle_*` | lifecycle trace and forbidden absence exist |
| `test_validate_lifecycle_accepts_hbp02_lifecycle_package` | valid lifecycle package accepts |
| `test_validate_lifecycle_blocks_missing_gate_stage` | lifecycle order must contain gate |
| `test_validate_lifecycle_blocks_missing_action_canonicalization` | canonicalization is required |
| `test_validate_lifecycle_blocks_action_canonicalization_mismatch` | canonicalization must match fixture/gate policy |
| `test_validate_run_directory_*` | stable-schema validator accepts the HBP-02 lifecycle package and rejects unsafe restart or forbidden runtime artifacts |
| `test_replay_comparator_*` | replay package is regenerated without new external calls |

Latest focused check:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
68 passed
```

## Proposal Crosswalk

Where a reviewer sees the same mechanism in the proposal:

| proposal location | reader role |
| --- | --- |
| `Concrete MVP Blueprint`, p. 37 | what the first build is |
| `What Each Module Must Own`, p. 43 | module ownership |
| `First Gate Logic`, p. 48 | first protected transition logic |
| `First Tests A Builder Can Write`, p. 49 | testable implementation slice |
| `The Executed Proof Ladder So Far`, p. 76 | evidence that wrong actions are blocked |
| `Evidence Drawer Walkthrough`, p. 86 | reader-facing proof narrative |

Packet index:

```text
ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

Rendered proposal:

```text
rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## Missing Production Components

This local spike is not the product. The missing components are:

| missing component | why it matters |
| --- | --- |
| real agent adapters | current worker is deterministic `stub` |
| stable run-directory schema migration | current files are spike schemas |
| user-facing command names/help | current CLI is developer-facing |
| external tool adapters | PaperQA/STORM/PaperOrchestra/etc. are not integrated |
| richer action ontology | current protected vocabulary is tiny |
| multi-session restart loader | restart state exists, but broad reload behavior is not productized |
| held-out benchmark runner | replay package exists, fresh HBP baselines are not recorded |
| UI or MCP surface | current interface is local CLI only |
| packaging/security/license review | not started |
| production error handling | minimal |

## Stable Schema Map

The first stable schema map is now:

```text
stable_run_directory_schema_map_2026_06_19.md
```

It maps the current spike files into the stable object families a builder should implement next:

```text
contract
evidence
action
action_canonicalization
gate
side_effects
restart
packet
validation
manifest
```

Its main use is to prevent the next implementation from becoming a pile of fixture-specific files.
It also preserves the authority split: workers may propose and observe, while the controller owns
canonicalization, gate decisions, side-effect boundaries, restart state, and validation.

## Next Build Choices

If fresh same-model HBP baselines are authorized, return to the comparator protocol and run the
missing HBP-01/HBP-02 baseline conditions.

If external calls remain deferred, the safest local build choice after the schema map is:

```text
stable run-directory fixture adapters and generic validate-run-directory command
```

That next local slice should adapt PR-01/BP-01/HBP-01/HBP-02 into the stable object names and test
the protected invariants before any broader product claim.

First slice completed after this index was originally written:

```text
python -m dynaremcp.ai_junior_pi_cli validate-run-directory <dir>
```

For the durable HBP-02 lifecycle package, the command writes:

```text
controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
```

The result maps `controller_contract.json`, `extracted_witnesses.jsonl`, `action_proposal.json`,
`action_canonicalization.json`, `gate_verdict.json`, `side_effects.json`, `restart.json`,
`packet.md`, `cli_validation_result.json`, `lifecycle_trace.json`, and `command_manifest.json` into
stable object roles and reports I01-I10 as `PASS`. This is still a local validator slice, not
product capability.

## Non-Claims

This index is not product capability, not implementation readiness, not benchmark completion, not a
held-out result, not a real-agent benchmark, not a win over strong prompts or skill files, not BGS
correctness, not thesis progress, and not authorization for `.mod`, YAML, runtime, or external model
calls.
