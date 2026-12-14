# Audit-Replicate V39 Visible Gated Execution Runbook

Date: 2026-07-11

Status: `PHASE0_1_EXECUTED_AND_CLOSED_PHASE2_HARD_STOP`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude Opus is a read-only reviewer only. A fallback Codex reviewer is also
read-only. No reviewer may edit files, run experiments, launch agents, change
state, or authorize a boundary crossing.

This visible runbook must not launch detached or nested agents. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

Detached execution is governed separately by
`docs/plans/audit_replicate_v39_detached_phase0_1_supervisor_plan_2026_07_11.md`.

## Program

Master program:

- `docs/plans/audit_replicate_v39_controller_repair_master_program_2026_07_11.md`

Decision Kernel:

- `docs/plans/audit_replicate_v39_controller_repair_decision_kernel_2026_07_11.json`

Execution ledger:

- `docs/plans/audit_replicate_v39_visible_execution_ledger_2026_07_11.md`

Stop handoff:

- `docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md`

Authorization packet:

- `docs/plans/audit_replicate_v39_phase0_1_authorization_packet_2026_07_11.md`

## First Authorized Tranche

Only Phase 0 and Phase 1 may run under the first execution authorization.
Phase 2 is a hard stop requiring a post-Phase-1 schema audit and refreshed
authorization.

| Phase | Name | Subplan | Required result |
| --- | --- | --- | --- |
| 0 | Control-plane truth and validator repair | `docs/plans/audit_replicate_v39_phase00_control_plane_truth_subplan_2026_07_11.md` | `docs/AIpostdoc/results/audit_replicate_v39_phase00_control_plane_truth_result_2026_07_11.md` |
| 1 | Evidence-bound frontier transitions | `docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md` | `docs/AIpostdoc/results/audit_replicate_v39_phase01_evidence_bound_transitions_result_2026_07_11.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can Phase 0 make the control plane truthful and Phase 1 make node closure evidence-bound without breaking the accepted BGS replay comparator? |
| Baseline/comparator | Git baseline `f42a7efd`, current V38 focused tests, both current control-plane validators, and the direct missing-evidence closure counterexample. |
| Primary criterion | Lane frontier state is consistent and missing, invalid, unrelated, escaped, or tampered evidence cannot create effective node closure or a valid stop. |
| Veto diagnostics | Mission/state/milestone drift survives; mutable status is trusted; legacy closure is silently verified; negative closure test accepts; BGS replay regressions fail; unrelated files change. |
| Explanatory diagnostics | Validator output length, test count, schema count, review status, and diff size. |
| Not concluded | Generic paper support, worker-output safety, scientific correctness, product readiness, or Phase 2 authorization. |
| Artifacts | Subplans/results, reset memos, logs, review bundles/status, focused test outputs, and git diff summaries. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Visible execution | Shared template and user supervision goal | Allows interruption and direct repair | Chat output can become noisy | Quiet-log pattern | Reviewed default |
| Phase 0 before source changes | Control-plane authority rule | Live state must name the repair being executed | Documentation could overclaim implementation | Phase 0 result says control-plane repair only | Reviewed |
| Phase 1 negative tests first | Audited evidence-free close | Prevents passing regressions from hiding the defect | Tests could merely assert JSON shape | Assert effective frontier and stop behavior | Reviewed |
| Material review after local checks | Review guide | Reviewer receives bounded evidence | Review becomes oracle | Local vetoes retain authority | Reviewed |
| Five-round repair limit | User prompt and repo policy | Prevents endless same-blocker loops | Premature stop after one failure | Ledger counts blocker-specific rounds | Reviewed |

## Skeptical Preflight

Before either phase:

1. Read the current subplan completely.
2. Recheck `git status --short --branch`.
3. Re-run both control-plane validators.
4. Compare live files to the subplan entry conditions.
5. Record wrong baseline, proxy, stop, assumption, environment, and artifact
   risks in the execution ledger.
6. Refuse execution if the planned commands would not answer the phase
   question.

## Quiet Visible Execution

Full output is an artifact. Predeclare log paths under:

```text
docs/plans/logs/audit_replicate_v39/
```

For potentially verbose commands:

```bash
mkdir -p docs/plans/logs/audit_replicate_v39
timeout SECONDS COMMAND > LOG_PATH 2>&1
```

Print only the exit status, artifact paths, pass/fail summary, and at most the
last 40 lines on failure. Logs do not hide failures and must be cited from the
phase result.

## Visible State Machine

For each phase:

1. `PRECHECK`
   - confirm entry conditions and worktree state;
   - restate the evidence contract;
   - append a ledger entry.
2. `SKEPTICAL_AUDIT`
   - test baseline, metric, stop, assumption, environment, and artifact logic;
   - patch the subplan before code if a material flaw appears.
3. `EXECUTE_MINIMAL`
   - implement only the current phase;
   - preserve unrelated work;
   - avoid later-phase schema additions.
4. `RUN_LOCAL_CHECKS`
   - run focused veto tests first;
   - run validators and full focused regressions next.
5. `ASSESS_EVIDENCE_GATE`
   - compare direct behavior to primary and veto criteria;
   - write the phase result and reset memo;
   - draft or refresh the next subplan.
6. `READ_ONLY_REVIEW`
   - create a compact bounded bundle;
   - use the standard review gate;
   - record status, verdict, run directory, and summary JSON.
7. `REPAIR_AND_RERUN`
   - patch the same artifact for valid findings;
   - rerun smallest exposing checks and regressions;
   - repeat within five rounds for the same blocker.
8. `ADVANCE_OR_STOP`
   - advance only after local gates and review conditions pass;
   - hard-stop after Phase 1 and write the post-schema handoff.

## Review Command

```bash
bash /home/chakwong/python/claudecodex/scripts/claude_review_gate.sh \
  --cwd /home/chakwong/python/DynareMCP \
  --review-name REVIEW_NAME \
  --bundle /home/chakwong/python/DynareMCP/docs/reviews/REVIEW_BUNDLE.md \
  --model opus \
  --effort max \
  --probe-effort low \
  --probe-timeout 90 \
  --timeout-seconds 300 \
  --max-retries 1
```

Do not pass `--allow-bounded-fallback` for the primary material gate. If the
gate itself reports a weaker fallback state, require a fresh Codex read-only
review and record the lower evidence class.

If a probe succeeds but material review times out or has no verdict, inspect
bounded logs, narrow the bundle once, and retry. Probe success establishes
transport availability only; it does not prove every failure is prompt-caused.

## Plain-Language Gate

Every phase result must distinguish:

- the stated target;
- the behavior directly checked;
- `correct`, `wrong relative to the stated target`, `unsupported`,
  `not checked`, or `heuristic only` conclusions;
- what remains unevaluated;
- the next safe frontier.

Avoid using artifact existence, clean exits, or reviewer agreement as semantic
acceptance.

## Repair Loop

For every fixable issue:

1. Assign a stable blocker ID.
2. Patch the same subplan or implementation visibly.
3. Run the smallest check that reproduces the issue.
4. Run required regressions.
5. Refresh the result and review bundle.
6. Rerun review.
7. Stop only after five unresolved rounds for that blocker.

Different blockers have independent round counts. A new valid finding is not
the fifth round of an older issue.

## Required Local Checks

```bash
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_cli.py -q
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py tests/test_audit_replicate_cli.py -q
```

Phase-specific negative tests defined in each subplan precede these commands.

## Human-Required Stop Conditions

Stop and write the handoff if continuing requires:

- Phase 2 or later execution;
- real Claude/Codex research-worker execution beyond read-only review;
- public retrieval, credentials, installation, Dynare, pydsge, MCMC, HBP, or
  external scientific runtime;
- destructive git/filesystem action, commit, push, or publication;
- changing the pass/fail criterion after seeing results;
- inventing provenance for legacy closure;
- modifying unrelated dirty user work;
- five unresolved review rounds for the same blocker;
- explicit user pause.

## Phase 1 Terminal Handoff

After Phase 1, always write:

- final status of Phase 0 and Phase 1;
- implementation and migration artifacts;
- focused and regression checks actually run;
- review trail and evidence class;
- remaining generic-profile and ingestion gaps;
- what was not concluded;
- the proposed Phase 2 subplan path;
- the exact new authorization decision required.

Do not begin Phase 2 in the same authorization tranche.
