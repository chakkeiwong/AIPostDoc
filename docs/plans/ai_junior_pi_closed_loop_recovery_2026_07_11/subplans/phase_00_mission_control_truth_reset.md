# Phase 0 Subplan: Mission-Control Truth Reset

Date: 2026-07-11

Status: `ACCEPTED_G0_CONTROL_PLANE_ONLY`

## Objective

Make the closed-loop engineering milestone the active safe frontier and make
mission-control summaries report literal registry statuses without inferring
that narrative criteria were accomplished.

## Entry Conditions

- Repository starts clean at `f42a7efd313ef87cdad844c0b7b217cee39828f7`.
- Current mission-control validation accepts structurally.
- Audit evidence shows the active HBP baseline frontier contains no AI Junior
  PI treatment and cannot answer the core product question.
- No HBP retry, model call, runtime, model-file write, or network action is
  authorized or required.

## Skeptical Audit

- This phase does not claim controller progress; it repairs prioritization and
  reporting only.
- The baseline is the current validator output: 9/9 stages and 20/24 roadmap
  records reported accomplished despite limited statuses and live blockers.
- The primary criterion is semantic truth in the live state and summary, not a
  passing schema validator by itself.
- Existing historical milestones and HBP evidence must not be deleted or
  rewritten as failures.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Status summaries use literal status names | Audit of current aggregation | Prevents any status count from implying criteria were substantively verified | Consumers keep treating `accepted` as accomplished | remove `accomplished` keys and document status-only scope | reviewed |
| Active plan comes from state | Mission state already has the field | Removes dated code changes for every frontier | Traversal/symlink/missing path passes | resolve a regular non-symlink repo-relative Markdown path strictly beneath `docs/plans` | reviewed |
| Canonical `must_read` plus active plan | Mission contract | Avoids hard-coded historical plan wall | Important anchor omitted | exact required canonical set test | reviewed |

## Files Expected To Change

- `src/dynaremcp/mission_control.py`
- `tests/test_ai_junior_pi_cli.py`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/mission_control.md` only if needed to clarify status semantics
- `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/active_plan_binding.json`
- this program's ledger, result, and Phase 1 subplan

## Required Implementation Delta

1. Remove the dated `DEFAULT_ACTIVE_PLAN_PATH`, `EXPECTED_ACTIVE_PLAN_PATH`,
   and full historical `EXPECTED_MUST_READ` contract.
2. Validate `active_plan_file` as a relative path with no `..`, resolving to an
   existing regular `.md` file strictly beneath the resolved repository
   `docs/plans` directory. Starting from the resolved repository root, inspect
   every lexical path component with `lstat`; reject if the final file or any
   intermediate component is a symlink. Also reject absolute paths, traversal,
   missing components, and non-regular final paths.
3. Require `must_read` to contain canonical anchors and the normalized active
   plan path exactly.
4. Remove `accomplished_*` and `*_accomplished_count` outputs. Expose literal
   `accepted`, `accepted_with_boundary`, `complete_with_limits`, `in_progress`,
   `blocked`, and `planned` IDs/counts. These are status reports only; the
   validator does not certify the truth of narrative accomplishment criteria.
5. Require any row with status `accepted` to have an empty blocker list. This
   is necessary but not sufficient evidence that its narrative criteria are
   true.
6. Set the live state to active P0 recovery work, with HBP retained as a
   deferred blocked milestone.
7. Add a P0 closed-loop recovery roadmap row and point `next_milestone_id` to
   it without deleting historical rows.
8. Enforce cross-file frontier coherence: the state's `active_phase`,
   `active_plan_file`, `next_frontier.frontier_id`, and the milestone registry's
   `active_stage_id` and `next_milestone_id` must match the companion binding
   object defined below. Do not infer coherence by substring or prose matching.
   The active goal, next action, proposal mapping, and non-claim boundary must
   also name the closed-loop recovery program rather than a stale HBP frontier.

The exact companion path is carried by a new required state field:

```text
active_plan_binding_file
```

For this phase it is:

```text
docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/active_plan_binding.json
```

The binding object is parsed as JSON and has this contract:

```json
{
  "schema_version": "ai_junior_pi_active_plan_binding.v1",
  "program_id": "ai_junior_pi_closed_loop_recovery_2026_07_11",
  "active_plan_file": "docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/phase_00_mission_control_truth_reset.md",
  "active_phase": "closed_loop_recovery_phase_00_mission_control_truth_reset",
  "active_stage_id": "recovery_phase_00_mission_control_truth_reset",
  "next_milestone_id": "mc_milestone_2026_07_11_closed_loop_mission_truth_reset",
  "frontier_id": "closed_loop_mission_truth_reset"
}
```

Validation requires exact equality between these fields and their state or
milestone-registry counterparts. The binding file follows the same lexical
component, containment, regular-file, and no-symlink checks as the active plan,
except its suffix must be `.json`. The binding's `active_plan_file` must equal
the normalized state path and `must_read` entry.

## Required Artifacts

- focused test output;
- accepted mission-control validation;
- milestone snapshot showing separate literal status counts and no
  `accomplished` fields;
- `results/phase_00_result.md`;
- refreshed `subplans/phase_01_controller_contracts.md`.

## Checks

```text
python -m pytest tests/test_ai_junior_pi_cli.py -q
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones
git diff --check
```

Targeted negative tests must cover a missing active plan, absolute path,
traversal, final-file symlink, intermediate-directory symlink, non-regular
path, active plan outside `docs/plans`,
missing or denormalized active plan in `must_read`, an accepted row with
blockers, the absence of all `accomplished` output keys, and mismatches among
state phase, plan, binding, frontier, active stage, and next milestone.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does live mission control point to the smallest safe product-building frontier and report status honestly? |
| Baseline | HBP active frontier and 9/9, 20/24 accomplished aggregation |
| Primary criterion | Active state, plan, frontier, and milestone records cohere on P0; status summaries are literal and contain no accomplishment implication |
| Vetoes | HBP row deleted, historical evidence changed, unsafe active-plan path accepted, stale cross-file frontier accepted, any `accomplished` key remains |
| Explanatory | Number of old milestones and documents |
| Not concluded | Controller implementation progress or product capability |

## Forbidden Actions And Claims

- No HBP/model/provider probe or retry.
- No model/API call except the read-only plan review gate.
- No deletion of prior evidence or milestones.
- No product, benchmark, funding, scientific, or supervision-interval claim.
- Do not label P0 as G1 progress.

## Handoff To Phase 1

Draft Phase 1 only after the revised mission validator and live state agree.
Phase 1 entry requires G0, a clean focused test result, and an exact module/API
contract that does not expand the legacy CLI further than command dispatch.

## Repair Loop

For a fixable validator/test mismatch, patch the same P0 implementation and
rerun the focused checks. Review only a material semantic change. Do not create
another governance milestone for a P0 defect.

## Stop Conditions

- Existing unrelated user changes overlap the required files.
- Dynamic active-plan validation cannot be made fail-closed.
- Repair would delete or reinterpret historical evidence.
- Pass criteria would need to be weakened after tests.
