# Phase 4A-7 Subplan: Closeout And Control-Plane Transition

Date: 2026-07-12

Status: `REVIEWED_ACCEPTED_FOR_P4A_CLOSEOUT_AND_PACKET_FREEZE_NO_P4B`

## Phase Objective

Close P4A at its exact local model-free engineering target class, assemble the
final packet-bound P4A result and implementation-review artifacts, transition
mission control from the deliberately stale Phase 3 pin to the explicit P4B
authorization frontier, validate the entire control plane, freeze a replacement
authorization packet/request with the exact fixed freezer command, verify that
new packet, and stop before any authorization file or P4B execution.

## Entry Conditions Inherited From P4A-6

- P4A-1 through P4A-5 are accepted only at their bounded local target classes.
- The combined P4A-4/P4A-5 implementation review returned `AGREE`, including
  the P4A-2 executable-fixture coverage supplement.
- The P4A-6 frozen inventory, command results, deterministic comparison,
  path/control-plane record, integrated replay, and result exist with matching
  hashes.
- All 28 P4A-6 cases matched their predeclared outcome and positive control.
- The exact trusted suite passed `517` tests with no exclusions.
- Mission control remains deliberately pinned to accepted Phase 3.
- The historical packet/request remain stale and non-authorizing.
- Authorization, attempt, capture, current-core, Phase 4 result, and P4B
  execution remain absent.

## Required Artifacts

- this reviewed P4A-7 subplan;
- `results/phase_04a_result.md` with exact local engineering scope;
- `reviews/phase_04_implementation_review_bundle.md` combining the final P4A
  implementation and integrated-result review trail;
- updated `master_program.md`, `visible_runbook.md`, and `execution_ledger.md`;
- updated `active_plan_binding.json`;
- updated `docs/AIpostdoc/mission_control_state.json`;
- updated `docs/AIpostdoc/mission_control_milestones.json`;
- updated `stop_handoff.md` naming the exact authorization decision;
- passing mission-control and milestone validation records;
- replacement `phase4/phase_04_authorization_packet.json`;
- replacement `phase4/phase_04_authorization_request.md`;
- replacement `phase4/phase_04_packet_validation.json`;
- bounded post-freeze verification/review record at a path deliberately absent
  from `PHASE4_PACKET_REPO_ARTIFACTS`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can P4A be truthfully closed and the repository transitioned to a new exact-hash P4B authorization stop without creating or implying authorization, a live attempt, G2, or provider/model behavior? |
| Baseline | accepted G1 Phase 3 plus final P4A-1 through P4A-6 local model-free evidence; stale historical packet `fc257f09...` remains quarantined |
| Primary criterion | final P4A result and implementation review bind the accepted source/tests/replays; every state/binding/milestone/runbook field agrees on the blocked P4B authorization frontier; validators pass; the exact freezer replaces the stale packet/request and validates the new packet; authorization/attempt/capture/current-core/result paths remain absent; stop handoff contains the exact generated authorization line and no treatment is launched |
| Vetoes | P4A described as G2/product evidence; Phase 3 marked unaccomplished; P4B marked in progress as if authorized; stale packet reused; packet frozen before its bound artifacts/control plane stabilize; validator error; canonical authorization or attempt appears; provider/model/treatment invoked; packet hash/request mismatch |
| Explanatory only | file count, test count, packet byte count, review prose length |
| Not concluded | G2, live provider/model compatibility, successful attempt, product readiness, benchmark victory, funding readiness, scientific correctness, hostile-host security |
| Artifact | final P4A result/review, transitioned validated control plane, new packet/request/validation, exact stop handoff |

## Skeptical Plan Audit

- Wrong baseline: close against the final 28-case P4A-6 replay and accepted G1
  evidence, not the stale packet or aggregate test counts.
- Proxy promotion: packet validity means only that an exact authorization
  surface exists. It cannot establish authorization, G2, or live compatibility.
- Missing stop: stop immediately after post-freeze verification and exact
  authorization request publication. Never create the authorization file or
  invoke the treatment launcher in P4A-7.
- Hidden assumption: setting P4B as the frontier must mean
  `blocked_pending_exact_packet_hash_authorization`, not executable or
  authorized. Use literal status and explicit blocker fields.
- Stale context: the current Phase 3 pin is intentionally conservative, but
  after accepted P4A it becomes stale. Transition state, binding, registry,
  runbook, and ledger together before freezing because the packet binds them.
- Artifact adequacy: the freezer requires `results/phase_04a_result.md` and
  `reviews/phase_04_implementation_review_bundle.md`; both must exist and be
  final before the exact freezer command. The packet also binds the execution
  ledger, runbook, active binding, state, and milestones, so none may be edited
  after freeze. Post-freeze evidence must use a separate unbound record.
- Meaningless success: a green validator with a request that does not contain
  the exact new packet hash is a veto. Recompute and compare packet/request
  bytes after freeze.

Audit verdict: `PASS_FOR_BOUNDED_READ_ONLY_PLAN_REVIEW_ONLY`. Do not edit the
control plane or freeze the packet until this subplan and the P4A-6 result both
receive `AGREE`.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| reuse existing Phase 4 subplan as active P4B plan | packet-bound `PHASE4_PLAN_FILE` and reviewed runbook | avoids a competing execution contract | stale status text still says repair in progress | patch its status/boundaries and reread every P4B gate before binding | reviewed hypothesis |
| mark Phase 3 accepted | canonical Phase 3 result and P4A-6 retained G1 checks | preserves accomplished engineering evidence | transition accidentally rewrites history | change only live status/frontier fields and add P4A evidence rows | reviewed fact |
| add one P4B authorization stage/milestone | validator requires one in-progress stage and next milestone | makes the human stop machine-readable | `in_progress` is read as authorized execution | title, blocker, next action, and nonclaim all say exact authorization pending | reviewed control choice |
| exact freezer command | `scripts/phase4_freeze_authorization_packet.py` fixed-command contract | builds and validates all packet-bound artifacts after stabilization | ordinary invocation or stale run-root content invalidates packet | use resolved tfgpu Python with `-I` from repo root; require pristine authorization root | reviewed execution rule |
| one post-freeze review | packet hash and exact request are material authorization surfaces | catches stale hashes/overclaim before human decision | reviewer treated as authorizer | reviewer is read-only witness; human exact line remains required | reviewed review rule |

## Exact Control-Plane Transition

Before packet freeze, update all of the following coherently:

1. `results/phase_04a_result.md` status:
   `ACCEPTED_LOCAL_MODEL_FREE_P4A_ENGINEERING_NOT_G2`.
2. `reviews/phase_04_implementation_review_bundle.md` status:
   `AGREE_FOR_LOCAL_MODEL_FREE_P4A_ONLY`.
3. Phase 3 stage and milestone status: `accepted`, preserving the Phase 3
   result and G1-only nonclaim.
4. Add or activate one recovery Phase 4 authorization stage with status
   `in_progress`, exact blocker `exact_packet_hash_human_authorization_missing`,
   and next action `stop for the exact generated authorization line`.
5. Add or activate the matching mission-control next milestone with the same
   status and blocker.
6. State `active_phase` and binding phase as
   `closed_loop_recovery_phase_04_supervised_worker_g2_authorization`.
7. State active stage ID as
   `recovery_phase_04_supervised_worker_g2_authorization`.
8. State next milestone ID as
   `mc_milestone_2026_07_12_supervised_worker_g2_authorization`.
9. State frontier ID as `supervised_worker_g2_exact_authorization`.
10. Bind the active plan to
    `subplans/phase_04_supervised_worker_authorization_and_g2.md`.
11. Update mission-control goal/next action/frontier to require a newly frozen
    packet and exact human authorization, while saying no authorization or G2
    exists.
12. Add the accepted P4A slice to `completed_slices`; do not add a P4B slice.
13. Update the runbook status to
    `P4A_ACCEPTED_P4B_BLOCKED_PENDING_EXACT_AUTHORIZATION`.
14. Update the Phase 4 subplan status to
    `P4A_ACCEPTED_P4B_BLOCKED_PENDING_EXACT_PACKET_HASH_AUTHORIZATION`.

No field may say P4B is authorized, executable, accepted, complete, or G2.

## Required Checks And Tests

1. Revalidate every P4A-6 supporting hash and all 28 rows before edits.
2. Create the final P4A result and combined implementation-review bundle; hash
   them before state transition.
3. Patch the control-plane files exactly as above and update the visible ledger
   and stop handoff.
4. Run JSON parsing, mission-control validation, milestone snapshot, focused
   mission-control tests, Python compilation, and in-scope `git diff --check`.
5. Recheck every packet-bound artifact in `PHASE4_PACKET_REPO_ARTIFACTS` exists,
   is a regular nonsymlink file, and is stable across two consecutive hashes.
   The final execution-ledger entry must say that successful freeze will be
   reported only in the unbound post-freeze record and stop handoff; do not
   edit the ledger after freeze.
6. Prove authorization, attempt, capture, current-core, and Phase 4 result paths
   remain absent and the authorization directory is empty.
7. Invoke exactly from repository root:

   ```bash
   /home/chakwong/miniconda3/envs/tfgpu/bin/python3 -I scripts/phase4_freeze_authorization_packet.py
   ```

8. Validate the replacement packet with `validate_live_authorization_packet`,
   require the request bytes equal `authorization_request_markdown(new_hash)`,
   and require the validation record reports no authorization/attempt/provider
   contact.
9. Recheck the control plane, packet-bound hashes, and all protected live paths
   after freeze.
10. Obtain bounded read-only review of the new packet/request/validation and
    exact stop handoff. Write that review only to
    `reviews/phase_04_post_freeze_authorization_surface_review.md`, which is not
    packet-bound. A reviewer cannot authorize P4B.
11. Stop and present the exact generated authorization line to the human.

## Repair Loop

For a fixable validation or binding failure, preserve the exact failed command
and artifact hashes, patch the smallest responsible control-plane or closeout
artifact, rerun focused validators, and refreeze only if no authorization or
attempt exists and the freezer's pristine-root contract can still be met.
Because the freezer replaces historical packet-side artifacts but refuses any
live artifact, a failed freeze before validation may require a reviewed cleanup
of only freezer-created packet-side artifacts; never delete or overwrite an
authorization, attempt, capture, current-core, or Phase 4 result. Five rounds
for one unchanged blocker is the ceiling.

## Forbidden Claims And Actions

- No provider/model/public-network call, authorization file, attempt, capture,
  current-core, Phase 4 result, treatment launcher, or P4B execution.
- No stale packet hash or earlier generic approval may authorize the new
  packet.
- No reviewer may supply or imply the human authorization line.
- No packet validity, test count, absent live path, or P4A acceptance may be
  described as G2 or live product evidence.
- No changes to the other agent's audit-replicate lane.

## Exact Handoff Conditions

P4A-7 closes only when final P4A artifacts and all transitioned control-plane
files validate, the replacement packet/request/validation agree byte-for-byte,
the exact packet hash is visible in the stop handoff, every live path remains
absent, post-freeze read-only review agrees, and no P4B action has run.

After freeze, packet-bound files are immutable for this authorization surface:
`execution_ledger.md`, `visible_runbook.md`, `active_plan_binding.json`,
`results/phase_04a_result.md`, `reviews/phase_04_implementation_review_bundle.md`,
mission-control state, and milestones must retain the hashes inside the packet.
Only the packet-side request/validation, the non-packet-bound post-freeze review
record, and `stop_handoff.md` may record the generated packet hash.

The next action is human-only: provide exactly the generated authorization
line if the user chooses to permit the single reviewed P4B attempt.

## Stop Conditions

- P4A-6 result or P4A-7 plan review returns `REVISE`;
- any 28-row/hash/control-plane validation fails and cannot be safely repaired;
- packet-bound inputs change concurrently;
- a live authorization/attempt/capture/current-core/result artifact appears;
- exact freezer invocation or packet validation fails;
- post-freeze packet/request review does not converge within five rounds;
- the exact human authorization boundary is reached.
