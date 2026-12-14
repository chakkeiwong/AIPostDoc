# Audit-Replicate V39 Detached Phase 0-1 Supervisor Plan

Date: 2026-07-11

Status: `DRAFT_OPTIONAL_ALTERNATIVE_PENDING_SEPARATE_AUTHORIZATION`

## Purpose

This is the detached alternative to the visible Phase 0-1 run. It is not part
of the visible runbook and must not run in parallel with visible execution.

The shared launcher copies the repository to an isolated workspace and
bind-mounts only the log directory back to the source workspace. Therefore:

- source-worktree files are not modified by the detached run;
- only logs return automatically;
- copied-workspace changes are candidate changes, not integrated work;
- reintegration requires a later reviewed and explicitly authorized action.

Because the source worktree may contain another agent's dirty work at launch,
the detached supervisor must snapshot the Phase 0-1 allowed files inside the
copied workspace before editing. Its candidate diff is against that snapshot,
not against Git HEAD. Pre-existing dirty changes outside the V39 allowed-file
manifest must never enter the candidate diff.

## Scope

Allowed phases:

- Phase 0 control-plane truth and validator repair;
- Phase 1 evidence-bound frontier transitions;
- Phase 1 result, reset memo, review trail, diff bundle, and stop handoff.

Forbidden:

- Phase 2 or later;
- real research workers;
- public retrieval;
- Dynare, pydsge, MCMC, HBP, or model/API baseline execution;
- source model/data/YAML edits;
- commits, pushes, publication, destructive commands, or automatic
  reintegration.

## Entry Conditions

- master program, Phase 0-1 subplans, and this plan passed local consistency
  checks and material plan review;
- explicit detached-launch authorization exists;
- source worktree status is captured;
- both control-plane validators pass at preflight baseline;
- the exact copied-workspace supervisor prompt exists;
- logs directory exists or may be created;
- no visible Phase 0-1 execution is active.

## Supervisor Contract

The supervisor is a fresh non-interactive Codex process in the isolated
workspace. It must:

1. read `AGENTS.md`, both mission controls, the master program, this plan, and
   both Phase 0-1 subplans;
2. remain the implementation executor;
3. use Claude only through the bounded read-only review gate;
4. execute Phase 0 then Phase 1 with the repair loop;
5. hard-stop after Phase 1 regardless of remaining safe Phase 2 work;
6. write a candidate diff, changed-file manifest, test summary, review summary,
   and handoff into the bind-mounted log directory;
7. make no attempt to update the source worktree or git history.

Supervisor prompt:

- `docs/plans/audit_replicate_v39_detached_phase0_1_supervisor_prompt_2026_07_11.md`

## Exact Proposed Launch

The exact command is recorded in the authorization packet. Its supervisor
command uses:

```text
codex exec --dangerously-bypass-approvals-and-sandbox --ephemeral --cd "$LAUNCH_ROOT" -
```

This is acceptable only inside the launcher's isolated user/mount namespace,
after explicit approval, because the copied workspace is the containment
boundary. The prompt is supplied from the copied repository.

The detached launch is an alternative to visible execution. Approval for a
Claude planning review or visible Phase 0-1 work does not authorize this
command.

Before namespace handoff or Codex startup, the launcher's explicit
`--copy-cmd` must resolve `$LAUNCH_ROOT` and the outer source root, require them
to differ, write a disposable canary only through the copied path, prove it is
absent from the outer source path, remove it from the copy, and write the
source-visible containment status record. The supervisor command must check
that status record and recheck resolved-path inequality before `codex exec`.
Any failure aborts before Codex execution.

## Preflight Commands

```bash
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py tests/test_audit_replicate_cli.py -q
```

Preflight acceptance is baseline evidence only.

## Logging Contract

Source-visible log root:

```text
docs/plans/logs/audit_replicate_v39_detached/
```

Required terminal artifacts in that root:

- `<run-id>.log`;
- `<run-id>.pid` and handoff files from the launcher;
- `<run-id>-candidate.diff`;
- `<run-id>-changed-files.txt`;
- `<run-id>-test-summary.md`;
- `<run-id>-review-summary.md`;
- `<run-id>-final-handoff.md`.
- `<run-id>-containment-sentinel.txt` written before namespace handoff.

The candidate diff must include only paths in the union of the Phase 0 and
Phase 1 allowed-file manifests and must use the copied-workspace pre-edit
snapshot as its baseline.

No claim is made if the supervisor exits without the required terminal
artifacts, even if its process exit code is zero.

## Monitoring And Kill Procedure

Monitor with bounded commands:

```bash
ps -p PID -o pid,etime,stat,cmd
tail -40 LOG_FILE
```

If the supervisor violates scope, loops without artifact updates, crosses a
forbidden boundary, or corrupts its copied workspace, terminate the exact PID:

```bash
kill PID
```

Record the reason in a source-visible stop note. Do not delete the copied
workspace until evidence needed for diagnosis or reintegration is preserved.

## Reintegration Gate

Detached completion does not authorize reintegration. Before applying any
candidate diff:

1. inspect changed-file manifest and candidate diff;
2. reject unrelated or forbidden changes;
3. rerun focused checks in a fresh safe context if needed;
4. obtain a material read-only review of the diff and results;
5. ask for explicit reintegration authorization;
6. apply changes to the source worktree through a non-destructive reviewed
   method;
7. rerun both validators and required tests in the source worktree.

No automatic `git apply`, cherry-pick, merge, commit, or push is permitted by
this plan.

## Stop Conditions

The detached supervisor must stop for:

- completion of Phase 1 and required terminal artifacts;
- any Phase 2 frontier;
- five unresolved review rounds for one blocker;
- required external/runtime/destructive action;
- inability to produce a trustworthy candidate diff;
- reviewer unavailability with no independent safe Phase 0-1 work;
- explicit termination.

## Nonclaims

Detached execution does not establish integration, product readiness,
scientific correctness, generic paper support, worker autonomy, benchmark
victory, or safe unsupervised autonomy.
