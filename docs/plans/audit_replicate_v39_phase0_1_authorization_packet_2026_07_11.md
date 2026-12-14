# Audit-Replicate V39 Phase 0-1 Authorization Packet

Date: 2026-07-11

Status: `VISIBLE_PHASE0_1_AUTHORIZED_WITH_LOCAL_CODEX_FALLBACK_REVIEW_HARD_STOP_BEFORE_PHASE2`

## Decision Surface

The user's instruction authorizes building this program and asks that it be
launched after the required review. This packet makes the remaining external
and execution-mode decisions explicit.

Recommended route:

```text
approve one bounded Claude Opus/max read-only planning review
-> repair until AGREE or five rounds for one blocker
-> execute Phase 0 and Phase 1 visibly in the current Codex conversation
-> hard-stop before Phase 2
```

The isolated detached launch below is an alternative, not an additional or
parallel run. It requires a separate explicit approval and is not covered by
approval of the Claude planning review.

## Scope Of First Execution Tranche

Included:

- Phase 0 lane control-plane truth and validator repair;
- Phase 1 evidence-bound frontier transitions;
- local deterministic tests and validators;
- compact material plan/implementation/result review;
- results, reset memos, Phase 2 draft, and terminal handoff.

Excluded:

- Phase 2 target-neutral run substrate execution;
- Phase 3 worker-output ingestion or later phases;
- real research/model workers, public retrieval, Dynare, pydsge, MCMC, HBP,
  GPU/CUDA initialization, model/data/YAML/report edits, package installation,
  publication, commit/push, destructive action, or scientific/product claims.

## Approval A: Bounded Claude Planning Review

Disclosure surface: the compact V39 planning bundle and exact local artifacts
listed in it. No credentials, private datasets, model files, or unrelated lane
files are in scope.

The first trusted invocation attempt on 2026-07-11 was rejected by policy
before process creation because Claude is an external service and the review
would transmit repository planning/code content. No repository content was
sent. A real retry requires the user's explicit approval after being informed
of this disclosure risk.

The external disclosure would be limited to:

- the five primary V39 planning artifacts and planning preflight result listed
  in the compact review bundle;
- bounded reads of the lane validator;
- bounded frontier/stop/scheduler sections of
  `src/dynaremcp/audit_replicate.py`;
- bounded scheduler-close/direct-ledger-edit sections of
  `tests/test_audit_replicate_cli.py`.

It would not include credentials, private datasets, BGS model/data/YAML files,
the other agent's recovery lane, or permission for Claude to edit or execute.

Exact command:

```bash
bash /home/chakwong/python/claudecodex/scripts/claude_review_gate.sh \
  --cwd /home/chakwong/python/DynareMCP \
  --review-name audit-replicate-v39-master-program-phase0-1-r1 \
  --bundle /home/chakwong/python/DynareMCP/docs/reviews/audit_replicate_v39_master_program_phase0_1_review_bundle_2026_07_11.md \
  --model opus \
  --effort max \
  --probe-effort low \
  --probe-timeout 90 \
  --timeout-seconds 300 \
  --max-retries 1
```

Expected duration: normally 1-5 minutes, bounded by probe plus material
timeouts. Generated logs are under:

```text
.claude_reviews/audit-replicate-v39-master-program-phase0-1-r1/
```

Approval A permits this read-only review call and up to four further bounded
rounds for the same blocker after visible prompt/plan repair. It does not permit
Claude edits, execution, alternate models, external research, or phase
advancement by reviewer fiat.

Failure handling:

- tiny probe fails: record Claude unavailable and use one fresh Codex read-only
  fallback review;
- tiny probe succeeds but material review stalls: inspect bounded logs, narrow
  the prompt once, and retry;
- `REVISE`: patch the same artifacts, rerun local checks, and review again;
- five unresolved rounds for one blocker: write blocker result and stop.

## Visible Phase 0-1 Execution

Supervisor/executor: Codex in the current conversation.

Estimated duration: 1-3 hours depending on repair findings and test runtime.
No unattended promise is made. Verbose output is captured under:

```text
docs/plans/logs/audit_replicate_v39/
```

Allowed files are exactly the union of the manifests in:

- `docs/plans/audit_replicate_v39_phase00_control_plane_truth_subplan_2026_07_11.md`;
- `docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md`.

Before each phase, Codex must capture worktree state and stop on actual overlap
with another agent's edits to an allowed file. Unrelated dirty files remain
untouched and are excluded from V39 claims.

The visible run cannot launch `codex exec`, the detached launcher, background
supervisors, or nested execution. It ends after Phase 1 even if the Phase 2
draft is accepted.

## Approval B: Optional Detached Alternative

Approval B is not currently requested together with Approval A. If selected
later, it replaces visible execution.

Exact supervisor prompt:

```text
docs/plans/audit_replicate_v39_detached_phase0_1_supervisor_prompt_2026_07_11.md
```

Exact proposed launch command:

```bash
bash /home/chakwong/python/claudecodex/scripts/overnight_gated_launch.sh \
  --root /home/chakwong/python/DynareMCP \
  --run-id audit-replicate-v39-phase0-1-20260711-r1 \
  --log-dir /home/chakwong/python/DynareMCP/docs/plans/logs/audit_replicate_v39_detached \
  --launch-root /tmp/audit-replicate-v39-phase0-1-20260711-r1-workspace \
  --copy-cmd 'set -eu; source_root=/home/chakwong/python/DynareMCP; launch_root=/tmp/audit-replicate-v39-phase0-1-20260711-r1-workspace; canary=.v39-detached-copy-containment-canary; status=/home/chakwong/python/DynareMCP/docs/plans/logs/audit_replicate_v39_detached/audit-replicate-v39-phase0-1-20260711-r1-containment-sentinel.txt; test ! -e "$source_root/$canary"; cp -a "$source_root/." "$launch_root/"; source_resolved=$(realpath "$source_root"); launch_resolved=$(realpath "$launch_root"); test "$source_resolved" != "$launch_resolved"; printf "copy-only\n" > "$launch_root/$canary"; test -s "$launch_root/$canary"; test ! -e "$source_root/$canary"; rm "$launch_root/$canary"; printf "source_root=%s\nlaunch_root=%s\nsource_write_sentinel=passed\n" "$source_resolved" "$launch_resolved" > "$status"' \
  --preflight-cmd 'PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py' \
  --preflight-cmd 'PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py' \
  --preflight-cmd 'PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_cli.py -q' \
  --supervisor-cmd 'test -s "$OUTER_LOG_DIR/$RUN_ID-containment-sentinel.txt" && test "$(realpath "$LAUNCH_ROOT")" != "$(realpath "$SOURCE_ROOT")" && codex exec --dangerously-bypass-approvals-and-sandbox --ephemeral --cd "$LAUNCH_ROOT" - < "$LAUNCH_ROOT/docs/plans/audit_replicate_v39_detached_phase0_1_supervisor_prompt_2026_07_11.md"'
```

The dangerous Codex flag is acceptable only inside the launcher's isolated
copied workspace and only after Approval B. It is forbidden in the source
workspace.

Here `$LAUNCH_ROOT` is the copied repository path created before namespace
handoff. The explicit `--copy-cmd` runs before `unshare` or `codex exec`: it
resolves both roots, requires distinct canonical paths, writes a disposable
canary only in the copied tree, asserts the canary is absent from the outer
source tree, removes it from the copy, and writes a source-visible passed
record. The supervisor command then refuses to start Codex unless that record
exists and the resolved roots remain distinct.

Required detached source-visible outputs:

- `<run-id>.log`, PID, supervisor PID, and handoff-ready files;
- `<run-id>-candidate.diff` against the copied-workspace launch baseline and
  limited to allowed files;
- `<run-id>-changed-files.txt`;
- `<run-id>-test-summary.md`;
- `<run-id>-review-summary.md`;
- `<run-id>-final-handoff.md`.

## Detached Monitoring And Kill Procedure

Use the PID and log paths printed by the launcher:

```bash
ps -p PID -o pid,etime,stat,cmd
tail -40 LOG_FILE
```

If scope is violated, terminal artifacts stop advancing, a forbidden action is
attempted, or explicit termination is requested:

```bash
kill PID
```

Record the reason. Do not delete the copied workspace until evidence needed for
diagnosis or reintegration is preserved.

## Reintegration Procedure

Detached completion never changes or authorizes the source worktree.

Before reintegration:

1. inspect the prelaunch dirty manifests, allowed-file manifest, changed-file
   manifest, and candidate diff;
2. reject any unrelated or forbidden path;
3. obtain material read-only review of the diff and results;
4. request explicit reintegration approval;
5. apply only the reviewed allowed-file changes non-destructively;
6. rerun focused tests, both mission-control validators, and regressions in the
   source worktree;
7. record conflicts with concurrent work rather than overwriting them.

No automatic `git apply`, merge, cherry-pick, commit, push, or publication is
authorized.

## Hard Stops And Nonclaims

Hard-stop for Phase 2, a protected/runtime boundary, irreconcilable concurrent
overlap, invented legacy provenance, five failed rounds for one blocker, or an
explicit user pause.

Even a passing Phase 0-1 tranche does not establish target-neutral paper
support, worker safety, scientific truth, exact arbitrary-paper replication,
fresh-pilot readiness, product readiness, funding readiness, publication
acceptance, or unsupervised autonomy.

## Decisions To Record

```text
Approval A - bounded Claude planning review: APPROVED_BUT_POLICY_BLOCKED_NO_CONTENT_SENT
Visible Phase 0-1 execution after accepted fallback review: COMPLETED
Approval B - isolated detached alternative: NOT_REQUESTED_CONCURRENTLY
Phase 2 or later: NOT_AUTHORIZED
```

Current Approval A state:

```text
first_real_invocation=policy_rejected_before_execution
repository_content_sent_to_claude=no
required_next_decision=none_phase0_1_closed
review_status=codex_fallback_agreed_lower_evidence_class
```

Final planning-review disposition:

```text
user_external_disclosure_approval=yes
claude_execution_policy=hard_blocked_before_process_creation
repository_content_sent_to_claude=no
fallback_review=fresh_local_codex_read_only
fallback_rounds=3
fallback_verdict=AGREE
visible_phase0_1_execution=completed_passed_with_limits
detached_execution=not_authorized
phase2_execution=not_authorized
```
