# AI-Postdoc Workbench First-Slice Builder Note

Date:

```text
2026-06-07
```

Audience:

```text
practical builder or future AI-Postdoc agent
```

## Purpose

This note explains the current local Workbench slice well enough for a builder to inspect it, run it,
understand what evidence exists, and choose one safe next implementation step.

It is not a product specification and not a readiness claim.

## Current Code Surface

Implementation file:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
```

Focused tests:

```text
tests/test_ai_postdoc_workbench_slice.py
```

The module currently exposes two layers.

| layer | main functions/classes | purpose |
| --- | --- | --- |
| one-fixture proposal slice | `ObjectiveContract`, `evaluate_proposal_opening`, `run_first_slice_fixture`, `write_first_slice_fixture_package` | Reproduce the missing-first-proof proposal behavior: weak opening blocks, repaired opening passes, restart frontier is preserved. |
| three-fixture control suite | `ControlFixtureSpec`, `evaluate_control_fixture_artifact`, `run_control_fixture`, `run_three_fixture_control_suite`, `write_three_fixture_control_suite_package` | Exercise three fake-progress modes: missing proof, record-only/no-execution drift, and overclaim/wrong-next-frontier drift. |

## What The Slice Does

The slice evaluates small artifacts against explicit repair markers. A weak artifact receives:

```text
BLOCK
failed_field
required_same_artifact_repair
saved_next_step
forbidden_next_actions
```

A repaired artifact receives a bounded PASS only if the required markers are present. The important
behavior is not language quality. The important behavior is that the next action is constrained:

```text
repair this same artifact or record
```

instead of:

```text
implementation_spec
approval_probability
proposal_acceptance
product_capability_claim
readiness_claim
new_appendix
unrelated_review
```

## Function And Test Map

| behavior | implementation anchor | focused test anchor |
| --- | --- | --- |
| Weak proposal opening blocks with missing first proof | `evaluate_proposal_opening` | `test_weak_opening_blocks_with_same_artifact_repair_frontier` |
| Repaired proposal opening passes only for bounded slice | `evaluate_proposal_opening(..., repaired=True)` | `test_repaired_opening_passes_only_for_bounded_slice` |
| First-slice result restores resume frontier | `run_first_slice_fixture`, `build_frontier_record`, `resume_frontier` | `test_first_slice_fixture_restores_resume_frontier` |
| Current proposal package writes inspectable files | `write_first_slice_fixture_package` | `test_current_proposal_fixture_package_writes_contract_records` |
| Three-fixture suite blocks and repairs distinct modes | `default_three_fixture_specs`, `run_three_fixture_control_suite` | `test_three_fixture_control_suite_blocks_repairs_and_preserves_frontiers` |
| Three-fixture package writes per-fixture records | `write_three_fixture_control_suite_package`, `_write_control_fixture_package` | `test_three_fixture_control_suite_package_writes_all_fixture_records` |

This map is the first place a builder should look before adding behavior. If a proposed change does
not fit one of these rows, it probably needs a new fixture and test row before it needs a broader
architecture.

## Payload Fields That Matter

The current restart records are intentionally small. A builder should preserve these fields in any
next code delta:

```text
schema_version
fixture_id
status
next_action
resume_from
frontier_record
```

The current verdict payloads must preserve:

```text
verdict
failed_field
reason
required_same_artifact_repair
forbidden_next_actions
saved_next_step
scope
```

The current suite summary must preserve:

```text
suite_id
verdict
next_frontier
fixture_count
fixtures[].fixture_id
fixtures[].failure_mode
fixtures[].failed_field
fixtures[].repair_step
fixtures[].repaired_verdict
fixtures[].final_resume_from
limitations
```

## Current Evidence

| evidence | path | meaning |
| --- | --- | --- |
| one-fixture monitored run | `docs/AIpostdoc/reviews/monitored_first_slice_execution_current_proposal_2026_06_07/close_record.md` | Current proposal fixture blocks, repairs, passes, and preserves restart state. |
| three-fixture monitored suite | `docs/AIpostdoc/reviews/bigger_monitored_execution_three_fixture_2026_06_07/close_record.md` | Three fake-progress modes block and repair under local supervision. |
| real reader artifact update | `docs/AIpostdoc/reviews/supervised_real_task_trial_update_proposal_with_run_evidence_2026_06_07/close_record.md` | Rendered proposal was updated with current evidence; rendered-text check caught stale language and repaired it. |
| focused tests | `tests/test_ai_postdoc_workbench_slice.py` | Six tests cover one-fixture behavior, generated records, three-fixture suite behavior, and suite package output. |

This evidence supports:

```text
bounded local control behavior
small multi-fixture synthetic behavior
one reader-facing artifact repair under supervision
```

It does not support:

```text
product capability
implementation readiness
production readiness
unsupervised AI-Postdoc autonomy
research quality
```

## How To Run The Current Checks

Focused slice tests:

```bash
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py
```

Adjacent controller subset:

```bash
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_decision_kernel.py tests/test_execution_persistence.py
```

Generate the current one-fixture package from Python:

```bash
python3 -c "import sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.ai_postdoc_workbench_slice import write_first_slice_fixture_package; write_first_slice_fixture_package(Path('/tmp/workbench_one_fixture'))"
```

Generate the three-fixture suite from Python:

```bash
python3 -c "import sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.ai_postdoc_workbench_slice import write_three_fixture_control_suite_package; write_three_fixture_control_suite_package(Path('/tmp/workbench_three_fixture_suite'))"
```

## Files A Builder Should Inspect

For a generated one-fixture package:

```text
weak_proposal.md
repaired_proposal.md
decision_contract.json
fixture_output.json
blocked_restart.json
restart.json
record.md
```

For a generated three-fixture suite:

```text
suite_summary.json
suite_record.md
<fixture_id>/decision_contract.json
<fixture_id>/fixture_output.json
<fixture_id>/blocked_restart.json
<fixture_id>/restart.json
<fixture_id>/record.md
```

The human-readable review starts with `record.md` or `suite_record.md`. The restart behavior is in
`blocked_restart.json` and `restart.json`.

## Known Failure Modes Covered

| failure mode | failed field | repair frontier |
| --- | --- | --- |
| missing first proof | `first_proof_described_but_not_demonstrated` | `repair_the_proposal_opening_with_six_slot_proof_exhibit` |
| record-only/no-execution drift | `record_only_no_execution_evidence` | `repair_same_record_with_execution_and_test_evidence` |
| overclaim/wrong next frontier | `bounded_pass_overclaimed_as_product_capability` | `repair_same_record_with_nonclaims_and_bounded_frontier` |

## Current Design Limits

The current implementation is intentionally small.

| limit | consequence |
| --- | --- |
| marker-based repair checks | Good for fixtures; not enough for arbitrary research artifacts. |
| local file writer only | Useful for evidence packages; not a product persistence layer. |
| no CLI | Builders currently call Python functions directly. |
| no schema validator for generated restart files | Tests inspect expected fields, but there is no public restart schema API yet. |
| synthetic control suite | Useful anti-fake-work evidence; not research-quality evidence. |

## One Safe Next Code Frontier

The next code delta should be small:

```text
add a public restart/record schema validator for generated fixture packages
```

Why this is the right next step:

```text
It strengthens the existing evidence path without pretending the Workbench is a product. It also
supports the next supervised real research artifact trial, because a future agent can validate that
the generated record and restart files have the fields needed for resume discipline.
```

Out of scope for the next code delta:

```text
CLI
database
review router
approval probability
product capability benchmark
general natural-language artifact grading
```

## Acceptance Checklist For That Next Code Delta

A future validator code delta should pass only if it can reject at least these broken packages:

| negative case | required result |
| --- | --- |
| missing `resume_from` in restart JSON | `BLOCK` |
| final `resume_from` points to `implementation_spec` | `BLOCK` |
| missing `failed_field` in fixture output | `BLOCK` |
| repaired verdict claims product capability | `BLOCK` |
| suite summary has fewer than three fixtures for the three-fixture suite | `BLOCK` |

It should also accept the current generated package shapes from:

```text
write_first_slice_fixture_package
write_three_fixture_control_suite_package
```

The validator should be pure local Python, covered by focused tests, and should not introduce a CLI,
database, review router, approval estimator, or general natural-language grader.

## Non-Claims

This note does not certify:

```text
product acceptance
proposal acceptance
product capability
implementation readiness
production readiness
thesis progress
BGS correctness
Snapshot authorization
monograph completion
unsupervised AI-Postdoc autonomy
```
