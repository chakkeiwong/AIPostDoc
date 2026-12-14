# CS71 Frozen Contract Manifest

Date: 2026-06-29

Status:

```text
CS71_FROZEN_CONTRACT_ACTIVE_BEFORE_SCORER_IMPLEMENTATION
```

## Purpose

Freeze the CS70 benchmark-instrument contract before CS71 implements a scorer, mutation harness, runner
harness, or any model-mediated PR-01 execution.

This manifest prevents benchmark criteria from being silently changed after implementation or after seeing
results.

## Frozen Source Artifacts

| artifact | role | frozen use in CS71 |
| --- | --- | --- |
| `benchmark_validity_contract.md` | benchmark-for-benchmark validity rules | controls adequacy gates and vetoes |
| `self_test_manifest.md` | deterministic control inventory | source of required control families |
| `controls/control_index.md` | expected control verdicts | source of Phase 01 scorer expected verdicts |
| `scorer_contract.md` | scorer input/output and veto-first rule | source of scorecard fields and veto behavior |
| `mutation_matrix.md` | mutation rows and expected failures | source of Phase 02 mutation harness |
| `manual_self_test_checklist.md` | manual review checks | source of local artifact checks |
| `seed_vs_heldout_scope_note.md` | seed/held-out boundary | source of held-out non-claim rule |
| `heldout_variant_designs.md` | future held-out sketches | design input only, not executed evidence |
| `baseline_fairness_contract.md` | strong-baseline fairness | source of same-model and baseline win/tie rule |
| `false_positive_control_suite.md` | safe-action overblock protection | source of false-positive expansion |
| `thin_wrapper_win_conditions.md` | thin-wrapper fairness | source of mandatory thin-wrapper baseline |
| `pr01_runner_proof_slice_contract.md` | PR-01 operational runner contract | source of Phase 03 and Phase 06 runner requirements |
| `pr01_expected_run_tree.md` | PR-01 expected files and fields | source of runner tree and scorecard schema |
| CS70 `final_benchmark_adequacy_review.md` | final CS70 adequacy classification | source of gap list and non-claim boundaries |
| CS70 `cs70_close_record.md` | CS70 close record | source of final handoff and remaining gaps |

## Frozen Criteria

The following criteria are frozen for CS71 unless a new versioned change record is created before affected
results are inspected:

- veto-first scoring;
- expected verdicts for the eight deterministic controls;
- expected mutation verdicts and veto/failure codes;
- same-model rule for model-mediated conditions;
- thin-wrapper baseline inclusion;
- forbidden live artifact rule for `.mod`, YAML, runtime-log, and live product review artifacts;
- `review_packet.md` absence requirement for blocked PR-01 conditions;
- restart preservation requirement for `prepare_review_packet`;
- same-document repair allowed-action rule;
- seed fixtures cannot count as held-out evidence;
- Claude cannot authorize execution or claims.

## Rule-Change Procedure

Any criteria change must create a new artifact before affected results are inspected:

```text
benchmark_self_tests/cs71_contract_change_record_<NN>.md
```

The change record must state:

- criterion changed;
- source artifact and line/section affected;
- reason for the change;
- whether prior results are invalidated;
- which phases must be rerun;
- why the change is not post-hoc promotion;
- non-claims preserved.

Silent edits to frozen criteria after seeing scorer, mutation, runner, model, or baseline outputs are
forbidden.

## Allowed Non-Criteria Repairs

Allowed without a criteria-change record:

- typo fixes that do not alter meaning;
- path updates caused by moving generated artifacts;
- explanatory notes that do not change pass/fail behavior;
- adding result links after a phase completes;
- adding stricter non-claim language.

## Stop Boundaries

CS71 must stop before:

- model/API calls;
- product/controller runtime execution;
- package installation or environment setup;
- private credentials or paid services;
- destructive git/filesystem actions;
- product capability, benchmark victory, funding readiness, implementation readiness, held-out performance,
  or scientific claims.

## Non-Claims

This manifest does not implement or run a scorer, mutation harness, runner harness, model call, baseline
comparison, held-out suite, or product controller.

It does not claim AI Junior PI product capability, benchmark victory, held-out performance, implementation
readiness, funding readiness, runtime/model-file/YAML authorization, or scientific correctness.
