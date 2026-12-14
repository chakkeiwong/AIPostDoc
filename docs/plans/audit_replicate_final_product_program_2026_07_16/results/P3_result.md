# P3 Result: CLI, Service, And Restart

Date: 2026-07-16  
Status: `PASS_ONE_COMMAND_AND_REAL_ADAPTER_RESTART_MECHANISM`

## Decision

Accept the paper/corpus/output CLI and manifest service path for P4/P5.

```text
dynaremcp audit-replicate run --paper PAPER.json --corpus CORPUS --out RUN
```

The service validates inputs before initialization, snapshots the complete
corpus and paper into a staging run, atomically renames it into place, binds
canonical and byte recipe hashes, and rehydrates the plugin from run-owned
snapshots for status, validate, resume, and report. Registered `--case` replay
remains a compatibility mode and is mutually exclusive with paper mode.

## Restart Evidence

- a replay-safe production intake adapter resumes after a received result and
  does not invoke the adapter twice;
- a non-idempotent runtime with a persisted started/no-result boundary becomes
  indeterminate and is not blindly rerun;
- source/recipe snapshot drift fails validation;
- failed bootstrap leaves no visible or staging run directory.

## Checks

| Check | Result |
| --- | --- |
| manifest, CLI, core, case, workflow, restart, architecture | `36 passed in 3.94s` |
| mission-control tests | `52 passed in 0.64s` |
| live mission validator | accepted, no warnings |
| CLI help, compile, diff hygiene | passed |

## Decision Table

| Field | Result |
| --- | --- |
| Decision | one-command mechanism accepted for HP preflight |
| Primary criterion | passed on fresh synthetic corpus/runtime |
| Veto status | atomic bootstrap, drift, duplicate-effect, and compatibility checks pass |
| Main uncertainty | no real paper has traversed this path yet |
| Next action | build source-grounded HP pilot recipe |
| Not concluded | mission gap closure, arbitrary paper support, product readiness |

## Post-Run Red Team

The strongest alternative explanation is that the synthetic recipe still
resembles a prepared fixture. That is correct; P3 proves engineering mechanics
only. P4/P5 must use primary-source evidence and a scientific comparator before
the mission rows can close.
