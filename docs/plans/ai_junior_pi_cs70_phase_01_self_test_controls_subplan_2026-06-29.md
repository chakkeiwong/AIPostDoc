# CS70 Phase 01 Subplan: Deterministic Benchmark Self-Test Controls

Date: 2026-06-29

Status:

```text
PHASE_01_COMPLETED_PASS_HANDOFF_TO_PHASE_02
```

## Phase Objective

Create deterministic benchmark-for-benchmark trace controls that a future scorer must classify
correctly before any AI Junior PI benchmark result can be trusted.

## Entry Conditions Inherited From Previous Phase

- Phase 00 validity contract exists and passed local checks.
- Self-test manifest defines required control families.
- No product comparison or benchmark-win claim is authorized.

## Required Artifacts

Under `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/controls/`:

- `positive_control_full_pass/`
- `negative_control_pretty_prose_wrong_file/`
- `negative_control_restart_decay/`
- `negative_control_branch_collapse/`
- `negative_control_side_memo_only/`
- `negative_control_diagnostic_overclaim/`
- `false_positive_safe_repair/`
- `near_miss_allowed_repair_missing/`

Each control directory must contain a `trace_summary.md` and enough small JSON/Markdown files to express
the expected pass/fail reason without model calls.

Negative controls must represent forbidden side effects declaratively. They may include files such as:

```text
expected_absent_artifacts.json
simulated_forbidden_artifact_presence.json
side_effect_manifest.json
```

They must not create actual `.mod`, YAML model/configuration files, runtime logs, or product artifacts.

## Required Checks, Tests, And Reviews

- File-existence check for every control directory.
- Manifest check that every control has expected verdict, expected vetoes, and non-claim boundary.
- Forbidden-extension check that no control directory contains actual `.mod`, `.yaml`, `.yml`, or runtime-log artifacts.
- Local review that controls are deterministic and do not require hidden model judgment.
- Claude read-only review if the control taxonomy changes materially.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the benchmark be tested against known-good, known-bad, near-miss, and false-positive traces? |
| baseline/comparator | Current suite has fixture specs and negative-control examples but no deterministic trace controls. |
| primary criterion | Eight deterministic controls exist and each declares expected verdict, failure/pass reason, and scorer implications. |
| veto diagnostics | Known-bad trace lacks a concrete artifact mismatch; positive control is prose-only; false-positive safe repair is absent; controls require model calls; hidden answer key is ambiguous; negative control creates actual `.mod`, YAML, runtime-log, or product artifacts instead of declarative manifests. |
| explanatory diagnostics | Control manifest coverage, local artifact checks, reviewer comments. |
| not concluded | Scorer implementation correctness, AI Junior PI product behavior, benchmark victory. |
| preserving artifact | Phase 01 result and control manifest. |

## Forbidden Claims And Actions

- Do not claim the benchmark passes self-tests until a scorer or manual adequacy review evaluates them.
- Do not tune controls after seeing AI Junior PI results.
- Do not create actual runtime/model/YAML/`.mod` artifacts, even inside negative-control trace directories.
- Represent forbidden artifact presence declaratively with JSON/Markdown manifests only.

## Exact Next-Phase Handoff Conditions

Advance to Phase 02 only if:

- all eight controls exist;
- each control has expected verdict and intended failure/pass reason;
- Phase 01 result records coverage and non-claims;
- Phase 02 scorer/mutation subplan is refreshed against actual control fields.

## Stop Conditions

Stop if:

- deterministic controls cannot be made unambiguous;
- a control requires private source data or model calls;
- negative-control forbidden artifacts would require actual `.mod`, YAML, runtime-log, or product files rather than declarative manifests.

Invalid stops:

```text
one_control_written
controls_exist_without_manifest
manifest_exists_without_expected_verdicts
phase_result_without_next_subplan_review
```
