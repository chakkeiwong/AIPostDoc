# Reset Memo: Audit-Replicate Controller Mission-Control Activation

Date: 2026-07-07

## What Changed

Created a separate lane-level mission control for the future one-command
forensic replication controller:

- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`
- `docs/AIpostdoc/audit_replicate_controller/state.json`
- `docs/AIpostdoc/audit_replicate_controller/milestones.json`
- `docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`

Updated `AGENTS.md` so future audit-replicate tasks read and validate this
lane-level control plane.

## Boundary

This lane supplements the existing AI Junior PI mission control. It does not
replace `docs/AIpostdoc/mission_control.md`.

The governing scientific contract is:

```text
exact replication where evidence and artifacts allow;
otherwise strongest defensible reconstruction plus true-blocker certificate.
```

## Current Status

`arc_milestone_00_control_plane_activation` is complete with limits.

The active milestone is now:

```text
arc_milestone_01_bgs_backtest_specification
```

## Next Action

Create the BGS backtest specification:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_backtest_specification_2026_07_07.md
```

It should define the required D447 replay targets, pass/fail gates, exact versus
best-reconstruction categories, report/code package requirements, and
anti-fake-work checks.

## Validation

Run:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Both passed during activation.
