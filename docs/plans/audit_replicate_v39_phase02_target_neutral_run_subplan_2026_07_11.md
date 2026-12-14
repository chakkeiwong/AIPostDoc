# Audit-Replicate V39 Phase 02 Subplan: Target-Neutral Run Substrate

Date: 2026-07-11

Status: `AUTHORIZED_IN_PROGRESS_LOCAL_ONLY`

## Authorization Record

On 2026-07-12 the user supplied the explicit Phase 02 decision:

```text
I authorize and approve
```

This authorizes only the reviewed local target-neutral substrate in this
subplan. It does not authorize Phase 03A, worker-output ingestion, model/API
workers, retrieval, scientific runtimes, model/data/YAML authoring,
publication, commit/push, destructive actions, or broader external disclosure.

## Phase Objective And Milestone Mapping

Under `arc_milestone_03_gate_engine`, separate reusable controller state from
BGS/D447 replay state and add one static non-BGS initialization/validation
fixture without weakening the Phase 01 evidence-bound transition contract.

This phase is target-neutral schema evidence only. It does not ingest worker
output, fetch sources, execute scientific runtimes, author model files, or
establish support for arbitrary papers.

## Entry Conditions Inherited From Phase 01

Execution may begin only after all conditions are true:

- Phase 01 result is `PASSED_WITH_LIMITS` after material read-only review;
- the post-schema audit accepts the transition schema as a dependency;
- both mission-control validators accept;
- the live mission-control contract and authorization packet are refreshed to
  name Phase 02 explicitly;
- the user gives new explicit Phase 02 execution authorization;
- allowed implementation files have no unexplained concurrent overlap;
- no model/API worker, retrieval, runtime, model/data/YAML, publication,
  commit/push, or destructive action is included in the authority grant.

If any entry condition is absent, stop with
`phase02_execution_not_authorized` and perform no implementation write.

## Skeptical Pre-Execution Audit

The current module is BGS-coupled: `BGS_PAPER_ID` appears 122 times and the
principal BGS constants appear in 267 source locations. A mechanical rename or
optional `paper_id` argument would leave hidden BGS gates, nonclaims,
reconstructions, and report state in generic runs.

The plan therefore passes pre-execution audit only with these constraints:

1. profile definitions are code-reviewed static objects, never arbitrary
   run-authored authority;
2. core validation receives an explicit resolved profile;
3. BGS scientific artifacts remain in the BGS profile/compatibility adapter;
4. generic initialization begins at intake with no accepted scientific gate,
   blocker certificate, reconstruction verdict, report readiness, or BGS
   nonclaim copied in;
5. Phase 01 definition/gate anchors include profile identity and still reject
   mutation, insertion, deletion, reordering, stale evidence, and path escape;
6. persisted Phase 01 BGS runs remain readable through an exact, code-reviewed
   legacy BGS adapter with no silent write or evidence promotion;
7. no worker-output or proposal schema is introduced opportunistically.

Material failure of any constraint blocks execution until this subplan is
revised and reviewed.

### 2026-07-12 Execution Audit Verdict

The live Phase 01 source, CLI, tests, and frozen V38 heartbeat/progress hashes
match the accepted boundary. Both mission-control validators accept, and no
concurrent edit overlaps this lane's implementation files.

The plan passes skeptical execution audit with one binding refinement:

- do not mechanically parameterize the 122 `BGS_PAPER_ID` branches;
- introduce explicit immutable profile objects and resolve a profile before
  initialization or authority validation;
- keep the Phase 01 BGS resolver exact and read-only for persisted runs;
- build the smallest generic file set from target-neutral factories instead of
  deleting BGS content after initialization;
- run leakage and authority-consumer tests before broad regression tests.

Wrong baseline, proxy promotion, hidden assumptions, environment mismatch,
stop conditions, artifact fitness, and Phase 01 durability inheritance were
checked. The execution environment is deterministic CPU-only Python with
`CUDA_VISIBLE_DEVICES=-1`; no scientific runtime is needed. Audit verdict:
`PASSED_FOR_AUTHORIZED_LOCAL_PHASE02_EXECUTION`.

## Exact Profiles And CLI Contract

Introduce exactly two static profiles:

```text
bgs_d447_replay_v1
generic_paper_v1
```

Preserve the existing compatibility invocation:

```bash
dynaremcp audit-replicate init --paper BGS --seed-root SEED_ROOT --out RUN_DIR
```

It must resolve to `bgs_d447_replay_v1` and retain current BGS behavior.

Add the explicit generic invocation:

```bash
dynaremcp audit-replicate init \
  --profile generic_paper_v1 \
  --paper-id STATIC-FIXTURE-001 \
  --title "Static target-neutral fixture" \
  --out RUN_DIR
```

The CLI must reject ambiguous combinations, including simultaneous legacy
`--paper BGS` and generic profile/identity flags, missing generic paper ID or
title, unknown profiles, empty identity, and path/identity values that attempt
to select BGS state indirectly.

## Required Architecture

### Core/Profile Separation

Prefer a new bounded module such as:

```text
src/dynaremcp/audit_replicate_profiles.py
```

It should define immutable profile records containing:

- profile schema and stable profile ID;
- allowed initialization mode;
- identity policy;
- required directory/file set;
- profile-specific definition factory;
- nonclaim policy;
- validator dispatch IDs;
- compatibility/migration policy;
- forbidden inherited state.

The core controller must not branch on free-form paper IDs. It resolves one
known profile, then passes that profile through initialization, validation,
status, resume, frontier projection, stop checking, and scheduler operations.

### Generic Initial State

`generic_paper_v1` must initialize only target-neutral control substrate:

- explicit run/profile/paper identity;
- intake evidence contract;
- empty source/corpus intake scaffold;
- empty candidate, runtime, validation, blocker, reconstruction, report, and
  review evidence where those ledgers are part of core state;
- one open target-neutral intake/scope frontier definition with a typed,
  code-reviewed close gate;
- fresh definition anchor and empty transition/migration ledgers;
- protected-action and authorization boundary records;
- controller state at `intake_and_scope_gate` with no accepted scientific gate.

It must not contain:

- `BGS`, D447, active-lambda, pydsge/Dynare parity, Appendix I--L, QE, or BGS
  seed-artifact content;
- accepted BGS gates;
- BGS blocker certificates or reconstruction verdicts;
- BGS report/readiness/close claims;
- BGS-specific nonclaims presented as generic evidence;
- an inferred exact-replication or product-readiness state.

An empty generic scientific ledger is honest initialization, not a blocker
certificate and not progress toward replication.

### BGS Compatibility

New BGS runs should record explicit profile identity. Persisted Phase 01 BGS
runs without that field may resolve only through an exact compatibility
adapter keyed by their existing schema, `paper_id=BGS`, replay mode, and BGS
manifest/gate shape. The adapter performs no writes and cannot accept a
partially generic or modified run.

Do not add a broad "infer profile" heuristic. If a persisted run is neither an
exact Phase 01 BGS shape nor an explicit Phase 02 profile run, fail with a
specific profile-migration/unknown-profile error and preserve diagnostic state.

### Evidence-Bound Transition Preservation

The Phase 01 authority model is a hard dependency:

- complete ordered definitions/gates remain anchored;
- profile identity is included in the authoritative definition context;
- manifests and artifacts remain run-contained and controller-validated;
- all authority consumers share the effective projection;
- invalid authority state cannot empty the safe frontier;
- raw status and legacy closed rows never become verified;
- caller-declared endpoint passage remains invalid;
- definition change remains blocked absent a separately reviewed protocol.
- the durable scheduler-operation journal, canonical operation IDs, exact
  pre/post ledger commitments, crash recovery, and cross-ledger
  heartbeat/progress/transition/stop correlations remain profile-neutral and
  fail closed under semantic tampering.

## Required Artifacts And Allowed Files

Under the explicit 2026-07-12 authorization recorded above, execution may
modify or create only:

- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`;
- `docs/AIpostdoc/audit_replicate_controller/state.json`;
- `docs/AIpostdoc/audit_replicate_controller/milestones.json`;
- `docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`;
- `tests/test_audit_replicate_mission_control.py`;
- `src/dynaremcp/audit_replicate.py`;
- `src/dynaremcp/audit_replicate_profiles.py` if the reviewed design keeps the
  profile boundary clearer than further growth of the main module;
- `src/dynaremcp/cli.py`;
- `tests/test_audit_replicate_cli.py`;
- `tests/test_audit_replicate_profiles.py` if a dedicated profile suite is
  used;
- this subplan and Phase 02 result/reset/review artifacts;
- V39 execution-ledger and terminal-handoff updates.

Fixtures may write only under pytest temporary roots or `/tmp`. Do not edit
BGS source models, data, YAML, final reports, dependencies, packaging,
repository-level AI Junior PI files, or the other agent's plans/tests.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Can one explicit generic profile initialize, validate, report status, and resume without inheriting BGS scientific state while exact BGS behavior and Phase 01 authority remain intact? |
| Exact baseline | Final reviewed Phase 01 BGS init/validate/status/resume/frontier/stop behavior at the recorded source hashes. |
| Comparator | A static local non-BGS fixture initialized through `generic_paper_v1`; no external paper or scientific result is required. |
| Primary criterion | Generic identity propagates consistently and the generic run contains zero BGS-only scientific state; BGS comparator and all Phase 01 adversarial tests still pass. |
| Veto diagnostics | BGS string/state leakage; accepted generic scientific gate at init; generic blocker/reconstruction/report prepopulation; profile inferred from free-form ID; profile identity omitted from authority; legacy BGS run breaks; raw/invalid transitions gain authority; worker schema appears. |
| Explanatory diagnostics | File counts, schema counts, source reference counts, CLI help, and runtime duration. |
| Not concluded | Arbitrary-paper replication, source understanding, scientific validity, worker safety, report quality, runtime readiness, or product readiness. |
| Preservation artifact | Phase 02 result/reset memo, static generic fixture tests, BGS compatibility tests, profile leakage scan, review record, and updated terminal handoff. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Two fixed profiles only | V39 master program | Smallest auditable separation | Free-form profiles become authority injection | Unknown-profile and run-authored-profile rejection | Reviewed plan baseline |
| Explicit generic ID/title | Target-neutral identity requirement | Prevents BGS constant substitution | Empty or BGS-derived identity leaks profile state | CLI ambiguity/identity tests | Hypothesis pending execution review |
| Exact legacy BGS adapter | Phase 01 persisted-run compatibility | Avoids silent migration and broad inference | Modified run misclassified as BGS | Exact-shape negative fixtures | Restrictive compatibility default |
| Empty generic scientific ledgers | No target evidence exists at init | Avoids invented evidence | Empty ledger mislabeled as blocker or result | Artifact-content and status assertions | Reviewed honest default |
| One open generic intake node | Workflow spine begins at intake | Gives scheduler an explicit safe frontier | Gate is too generic or self-authorizing | Typed gate/anchor and evidence-free close tests | Planned code-reviewed default |
| No external source fixture | Phase scope is schema only | Isolates target-neutrality from research claims | Static fixture overclaimed as arbitrary support | Nonclaim and CLI wording tests | Convenience fixture, not scientific evidence |
| Phase 01 authority unchanged | Accepted dependency | Prevents schema refactor from reopening closure bugs | Profile branch bypasses replay | Full Phase 01 adversarial suite | Hard invariant |

## Required Checks And Tests

Add focused tests for at least:

1. explicit generic init succeeds with non-BGS identity;
2. generic validate/status/resume agree on identity/profile/current intake gate;
3. legacy BGS invocation remains accepted and resolves to BGS profile;
4. a persisted final Phase 01 BGS-shaped fixture remains readable without
   writes or evidence promotion;
5. unknown, missing, empty, conflicting, or ambiguous profile/identity flags
   fail before run creation;
6. generic run artifact contents contain no BGS/D447 scientific state;
7. generic init has no accepted scientific gates, blocker certificates,
   reconstruction verdicts, report readiness, or close claim;
8. generic run has one open typed intake node, valid anchor, empty transition
   ledger, and evidence-free closure rejection;
9. generic definition/gate/profile identity mutation fails closed;
10. generic transition, manifest, artifact, and path tampering remains rejected
    by every authority consumer;
11. BGS definitions, gates, nonclaims, seed witnesses, and replay artifacts
    retain exact comparator behavior;
12. a BGS-like free-form generic paper ID cannot select the BGS profile;
13. run-authored or unknown profile definitions cannot enter authority;
14. no worker receipt/proposal/promotion/final-packet schema or CLI command is
    introduced;
15. generic and BGS scheduler operations preserve the Phase 01 durable journal,
    exact-retry, operation-correlation, crash-recovery, and completed-journal
    semantic-tamper rejection contract;
16. full Phase 01 adversarial, combined, and repository regressions pass.

Required commands, with exact focused selectors finalized before execution:

```bash
PYTHONPATH=src python3 -m py_compile \
  src/dynaremcp/audit_replicate.py \
  src/dynaremcp/audit_replicate_profiles.py \
  src/dynaremcp/cli.py
PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_cli.py -q \
  -k 'profile or generic or target_neutral or bgs_compatibility'
PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_cli.py -q
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py tests/test_audit_replicate_cli.py -q
PYTHONPATH=src python3 -m pytest -q
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
git diff --check
```

If the optional profile module or test file is not created, omit it from the
command rather than creating an empty artifact.

## Promotion Criteria

Phase 02 passes only if:

- every required target-neutral and leakage test passes;
- generic state is semantically empty of BGS scientific evidence, not merely
  renamed;
- profile selection is explicit and static;
- persisted Phase 01 BGS compatibility and current BGS invocation pass;
- every Phase 01 authority and endpoint veto remains effective;
- every Phase 01 scheduler-operation durability and correlation veto remains
  effective for both profiles;
- changed files stay within the renewed allowed manifest;
- no Phase 03 worker-output surface appears;
- both mission-control validators and full repository regressions accept;
- a material implementation/result review converges within five rounds.

## Required Phase Result

Write Phase 02 result and reset memo with:

- exact profile schemas and compatibility behavior;
- generic-versus-BGS artifact/state comparison table;
- profile leakage scan;
- run manifest and changed-file manifest;
- engineering/numerical/scientific three-ledger assessment;
- decision table, strongest alternative explanation, falsifier, weakest
  evidence, and nonclaims;
- next Phase 03 draft and separate authorization boundary.

## Forbidden Actions And Claims

- Do not execute this subplan unless the explicit Phase 02 authorization
  recorded above remains the live mission-control decision.
- Do not ingest worker output or add receipt/proposal/promotion schemas.
- Do not accept arbitrary run-authored profiles, gates, validators, or required
  file lists.
- Do not fetch a paper, appendix, repository, code, data, or issue thread.
- Do not run Dynare, pydsge, MCMC, HBP, CUDA, or any scientific/model runtime.
- Do not create or edit model, data, YAML, paper, thesis, or report artifacts.
- Do not silently migrate or rewrite persisted Phase 01 runs.
- Do not treat empty generic ledgers or static fixture success as a blocker
  certificate, replication progress, generic capability, or product readiness.
- Do not edit, commit, push, publish, or destroy outside renewed authority.

## Exact Next-Phase Handoff Conditions

Only after a separately authorized and reviewed Phase 02 execution passes may
the lane draft/review Phase 03A quarantined worker-output ingestion. Phase 03A
must not add proposal promotion or change the authoritative definition set;
those require a separately reviewed Phase 03B append-only definition-evolution
protocol. The valid
handoff is:

```text
phase02_target_neutral_substrate=passed_with_limits
generic_fixture=static_local_schema_only
bgs_compatibility=preserved
phase01_authority=preserved
phase03a_subplan=draft_reviewed_not_authorized
phase03a_definition_mutation=forbidden
phase03b_definition_evolution=not_yet_planned_or_authorized
phase03a_execution=hard_stop_pending_new_human_authorization
```

## Stop Conditions

Stop with a durable blocker result if:

- explicit Phase 02 authorization is absent;
- target-neutrality requires weakening Phase 01 authority or inferring a
  profile from untrusted run data;
- generic initialization cannot avoid inherited BGS scientific state without
  a materially broader refactor than this reviewed plan;
- persisted BGS compatibility requires silent mutation or invented evidence;
- another agent edits an allowed implementation file concurrently;
- any external/runtime/model/data/YAML/destructive action becomes necessary;
- a material blocker remains after five repair/review rounds;
- the user pauses or redirects the lane.

Current execution state:

```text
phase02_subplan=reviewed_authorized_local_only
phase02_execution=in_progress
phase03a_execution=hard_stop_pending_new_human_authorization
```

## Material Review Repair Ledger

Round 1 returned six material findings on generic claim smuggling, legacy tree
exactness, legacy writer authority, scheduler pre-write authentication,
BGS-derived generic identity, and rejected-migration sibling-lock creation.
All six were patched and passed the focused and repository checks recorded in
the Phase 02 execution ledger.

Round 2 found one remaining exact-compatibility defect:
`_json_schema_shape()` preserved array lengths and row shapes but erased scalar
identities, allowing same-shaped source-witness, protected-action, scheduler
progress, and scheduler-heartbeat rows to be permuted before migration.

The bounded repair keeps structural shape validation and adds a second frozen
semantic-order commitment over stable `*_id`/`*_ids` fields plus scheduler and
endpoint decisions. It excludes run-directory-derived `run_id`, absolute
paths, content hashes, sizes, and prose. Adversarial tests must show that all
four same-shape permutations fail validation and migration, perform zero
writes, leave the run tree byte-identical after rejection, and create no
sibling lock.

The supervisor's pre-close R3 audit then found a privilege-expansion variant:
`authorization_records.jsonl.authorized_scope` is an ordered action-ID list
but its key does not end in `_ids`. The downstream validator accepted any known
action ID, and `_active_authorization_for_action()` consumes that list as live
authority. The repair therefore also binds `authorized_scope` and the complete
canonical built-in authorization row, including its `authorization_type` and
`status`, and adds a counterexample that substitutes
`bounded_public_retrieval` into built-in local authority. Validation, action
checking, and migration must all remain blocked with zero writes and no sibling
lock. Because explicit-profile BGS runs do not use the legacy compatibility
hash, the live authorization validator now also requires the built-in
`safe_local_control_actions` record to retain its exact canonical safe-local
scope, ID, type, and active status. A separate current-profile adversarial test
proves the substituted protected action remains blocked. The stale pre-audit
R3 binding was withdrawn before any verdict.

A frozen-source volatility audit regenerated two complete V38 terminal runs
under different run and seed directories. The only 27 differences were
directory-derived `run_id` values and absolute run/seed/stop paths. This
supports excluding those volatile values while binding ordered semantic IDs.
Broad `status` binding was considered and rejected because valid V38 runs may
occupy different reviewed states; row-level validators, including the exact
built-in authorization-status invariant, carry that evidence burden.

Repair status:

```text
round02_finding=REVISE_same_shape_semantic_permutation
round02_repair=implemented_then_strengthened_by_supervisor_authority_audit
round03_preclose_finding=authorized_scope_privilege_expansion
round03_review_verdict=REVISE_builtin_authority_discriminator_bypass
round03_followup_finding=legacy_builtin_type_status_not_bound_before_migration_lock
round03_replacement_review_verdict=REVISE_run_authored_human_grant_treated_as_authority
round03_repair=run_authored_grants_forbidden_and_lane_checks_passed
round04_review_verdict=REVISE_bounded_review_ranges_omitted_required_function_bodies
round04_repository_gate=cleared_after_concurrent_lane_owner_repair
phase02_promotion=blocked_until_review_convergence
```

The replacement review found that a later row claiming
`explicit_human_authorization` was still fully writable by the run author and
therefore could not establish an external human decision. Phase 02 has no
trusted out-of-band grant channel. The repaired contract consequently permits
exactly the canonical built-in row and treats every appended authorization row
as non-authoritative invalid run data. A future human-grant mechanism requires
its own reviewed trusted invocation or receipt boundary; it is not simulated
inside `authorization_records.jsonl`.

Withdrawn-candidate verification on 2026-07-12:

```text
authority exploit and reservation checks: 13 passed, 269 deselected
focused profile/generic/migration/legacy/authorization suite: 116 passed, 166 deselected
full Audit-Replicate suite: 282 passed
combined AI Junior PI CLI + Audit-Replicate suite: 382 passed
mission-control tests: 31 passed
trusted CPU-only full repository suite: 1126 passed, 78 subtests passed
Python compilation: passed
both mission-control validators: accepted, zero errors
git diff --check: passed
```

The restricted-sandbox full suite first reported four `EPERM` failures in
concurrent AI Junior PI Phase 4 Unix-socket tests. The exact four tests passed
in trusted CPU-only execution, and the complete trusted suite then passed.
This is recorded as an environment diagnostic, not an Audit-Replicate defect.

Latest authority repair verification on 2026-07-12:

```text
run-authored authority and built-in mutation checks: 14 passed, 269 deselected
focused profile/generic/migration/legacy/authorization suite: 115 passed, 168 deselected
full Audit-Replicate suite: 283 passed
combined AI Junior PI CLI + Audit-Replicate suite: 383 passed
mission-control tests: 31 passed
Python compilation: passed
git diff --check: passed
```

The trusted full repository gate initially reported `20 failed, 1107 passed,
78 subtests passed`; all failures were in concurrent AI Junior PI G1/Phase 4
files. This lane did not edit those files. After the concurrent-lane owner
refreshed its G1 bundle and manifest, the exact affected modules passed `253
passed`, and the trusted CPU-only full repository suite passed `1131 passed,
78 subtests passed` with only two known TensorFlow Probability deprecation
warnings. The external promotion veto is therefore cleared.

R4 independently recomputed `7ea9393ade9c50e71cb54da62d931583ff99976b293beafa15db255998874aee`
and found the authority repair correct in the visible regions, but returned
`REVISE` because its bounded ranges stopped before complete bodies for the
protected-action writer/check path, historical-prefix validator, and future
post-migration V39 append test. R5 must expose those complete bodies; no code
change was implied by the first two omissions. A follow-up skeptical audit
found that the suite had only a negative copied-V38-row test, not a direct
positive proof that valid V39 rows remain appendable after migration. R5 adds
that smallest positive scheduler test and must expose its complete body.

Final R5 verification after the positive prefix/appended-row test:

```text
historical-prefix positive and negative checks: 8 passed, 276 deselected
run-authored authority and built-in mutation checks: 14 passed, 270 deselected
focused profile/generic/migration/legacy/authorization suite: 115 passed, 169 deselected
full Audit-Replicate suite: 284 passed
combined AI Junior PI CLI + Audit-Replicate suite: 384 passed
mission-control tests: 31 passed
trusted CPU-only full repository suite: 1132 passed, 78 subtests passed
Python compilation: passed
both mission-control validators: accepted, zero errors
git diff --check: passed
```

Only the two known TensorFlow Probability `distutils.version` deprecation
warnings occurred in the trusted repository suite. They are explanatory and
unrelated to this phase.
