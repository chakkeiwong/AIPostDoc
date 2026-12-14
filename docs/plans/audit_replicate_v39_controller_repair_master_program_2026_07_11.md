# Audit-Replicate V39 Evidence-Bound Controller Repair Master Program

Date: 2026-07-11

Status: `PHASE0_1_PASSED_WITH_LIMITS_PHASE2_AUTHORIZATION_REQUIRED`

Supervisor and executor: Codex.

Reviewer: Claude Opus at max effort through the bounded read-only review gate;
fresh Codex read-only fallback only under the recorded fallback conditions.

## Mission Mapping

This program repairs and advances `arc_milestone_03_gate_engine` under the
Audit-Replicate mission:

```text
exact replication where evidence and artifacts allow;
otherwise strongest defensible reconstruction plus true-blocker certificate.
```

It protects the broader AI Junior PI product contract by ensuring that worker
output, scheduler state, and close packets cannot become authority without
validated evidence.

## Governing Artifacts

- `AGENTS.md`
- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`
- `docs/AIpostdoc/audit_replicate_controller/state.json`
- `docs/AIpostdoc/audit_replicate_controller/milestones.json`
- `docs/plans/audit_replicate_v39_controller_repair_decision_kernel_2026_07_11.json`

If a stale reset memo or older V38 plan conflicts with the repaired live
control plane after Phase 0, the validated live control plane wins.

## Objective-Output Contract

| Field | Contract |
| --- | --- |
| Concrete output | An evidence-bound, target-neutral Audit-Replicate controller path with quarantined worker proposals, forced close/final-response enforcement, protected-boundary continuation, and a local non-BGS end-to-end fixture. |
| Intended user | A senior PI supervising bounded paper-replication work and a future agent resuming a governed run. |
| Prior state | V38 deterministic BGS scheduler substrate at git baseline `f42a7efd`, with passing local tests but evidence-free node closure and BGS-only initialization. |
| Required new capability | Effective node closure must derive from validated evidence; a non-BGS run must initialize and resume; worker output must remain a proposal until separately promoted. |
| Fake progress | More schemas, commands, tests, logs, reviews, or plans without closing the proven authority and target-neutrality gaps. |
| Validation target | Focused negative tests, full Audit-Replicate regressions, both control-plane validators, compact material review, and a local non-BGS end-to-end trace. |

## Current Baseline And Audited Defects

The following are facts to repair, not hypotheses to rediscover:

1. `scheduler-run --mode close_selected_node` currently changes a safe-local
   node to `closed` without proving its `required_artifact` or
   `close_condition`.
2. `audit-replicate init --paper` accepts only `BGS`, while the product mission
   and milestone 05 require a target not already encoded as BGS.
3. V38 Phase 2 names six proposal classes while the live scheduler accepts
   only three node types. Proposal classification and scheduler authority are
   conflated unless explicitly separated.
4. Lane mission-control prose names milestone 00 as immediate frontier while
   `state.json` names V38 Phase 2 under milestone 03. The current validator
   accepts the contradiction.
5. Existing tests are useful regression evidence, but one test positively
   encodes evidence-free closure. Passing count cannot promote the behavior.

## Program Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller advance and close work only from validated evidence, then safely convert structured worker output into proposed next actions on a target-neutral run substrate? |
| Baseline/comparator | Current V38 BGS-only scheduler plus D447 replay compatibility tests. |
| Primary pass criterion | No node affects effective close/stop status without a validated transition, and a static non-BGS fixture completes the local governed workflow through a valid bounded close. |
| Veto diagnostics | Evidence-free closure; mutable row trusted over transition evidence; raw prose promoted; worker-declared true blocker; protected action authorized by parsing; BGS state in generic profile; final response bypasses stop-check; detached output treated as integrated source state. |
| Explanatory diagnostics | Test count, artifact count, schema count, command help, review status, and line coverage. |
| Not concluded | Scientific correctness, exact replication of arbitrary papers, universal paper support, product readiness, benchmark victory, funding readiness, publication acceptance, or unsupervised autonomy. |
| Preservation artifacts | Phase subplans/results, reset memos, execution ledger, review bundles/log summaries, test logs, migration notes, and final local trace. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Repair closure before ingestion | Direct code probe and skeptical audit | New inputs must not feed an unsafe state transition | More typed nodes create more false-close opportunities | Missing-evidence closure regression | Reviewed ordering |
| Append-only transition ledger | Existing append-only ledgers and auditability requirement | Preserves provenance and separates definition from transition | Duplicate or contradictory transitions | Transition replay and duplicate tests | Reviewed design baseline |
| Run-relative evidence paths | Required run-directory contract | Keeps evidence portable and bounded | External evidence may sometimes be legitimate | Reject path escape now; revisit only through reviewed profile | Reviewed restrictive default |
| Hash evidence at closure | Durable-evidence contract | Detects later deletion or mutation | Hash alone cannot prove relevance | Require validator IDs and node binding too | Reviewed component, not sufficient alone |
| Legacy closure is unverified | Existing rows have no evidence manifests | Avoids silently inventing provenance | Existing BGS stop tests may regress | Explicit migration fixture and compatibility report | Reviewed migration default |
| Separate proposal class and node type | V38 taxonomy mismatch | Classification is not scheduler authority | Mapping becomes hidden or arbitrary | Exhaustive mapping table tests | Reviewed design |
| Keep BGS replay profile | D447 is the accepted comparator | Preserves regression evidence while generalizing | BGS fields leak into generic profile | Non-BGS absence assertions | Reviewed comparator |
| First launch ends after Phase 1 | Audited schema risk | Allows repair schema audit before downstream work | More supervision checkpoints | Exact Phase 1 handoff and authorization packet | Reviewed safety boundary |
| Claude Opus max effort | User request | Material architecture review benefits from a strong reviewer | Model unavailable or prompt too broad | Standard gate probe and bounded bundle | Requested review default, not authority |
| Visible execution preferred | Visible runbook template | Easier interruption, evidence inspection, and repair | Longer active conversation | Quiet logs and bounded summaries | Reviewed default |
| Detached execution isolated | Shared launcher contract | Prevents unattended edits to source workspace | Results do not automatically reintegrate | Require diff bundle and separate reintegration | Optional, separately authorized |

## Skeptical Plan Audit

### Wrong baseline

The baseline is not a generic controller. It is a BGS replay/controller
substrate. BGS replay remains the compatibility comparator, while the generic
profile and non-BGS fixture are required new evidence.

### Proxy promotion

Validator acceptance, test count, file count, Claude agreement, and clean
command exits are explanatory. Promotion requires the phase-specific negative
behavioral tests and exact handoff criteria.

### Hidden assumptions

- A human-readable `close_condition` is not machine executable. Phase 1 uses a
  typed close gate and named validators rather than trying to interpret prose.
- A worker message is not a source of truth. Phase 3 stores receipts and
  quarantined proposals only.
- A true blocker requires an independent certificate; a worker may propose
  only `blocker_candidate`.
- A copied overnight workspace is not the source repository. Its output is a
  candidate diff until separately reviewed and reintegrated.

### Environment mismatch

Phases 0-6 are local and deterministic. Phase 7 crosses model/API, retrieval,
or scientific runtime boundaries and is separately authorized. Claude review
itself uses the trusted bounded gate and remains advisory.

### Pre-mortem

The program could appear to pass while remaining misleading if:

- a close manifest proves file existence but not relevance;
- legacy BGS state is relabeled generic;
- proposals enter the live ledger during parsing;
- final packets report only governance state rather than scientific output;
- copied-workspace edits are never reintegrated;
- tests assert emitted JSON shape but not authority invariants.

The earliest discriminating checks are respectively validator-ID binding,
BGS-absence assertions, proposal-ledger isolation tests, final-packet negative
tests, diff-manifest review, and adversarial transition tests.

Audit verdict: the sequence is executable, but no Phase 2 work may start until
Phase 1 closes and receives a post-schema audit.

## Phase Index

| Phase | Name | Milestone | Subplan | Required result |
| --- | --- | --- | --- | --- |
| 0 | Control-plane truth and validator repair | `arc_milestone_03_gate_engine` | `docs/plans/audit_replicate_v39_phase00_control_plane_truth_subplan_2026_07_11.md` | `docs/AIpostdoc/results/audit_replicate_v39_phase00_control_plane_truth_result_2026_07_11.md` |
| 1 | Evidence-bound frontier transitions | `arc_milestone_03_gate_engine` | `docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md` | `docs/AIpostdoc/results/audit_replicate_v39_phase01_evidence_bound_transitions_result_2026_07_11.md` |
| 2 | Target-neutral run substrate | `arc_milestone_02_cli_contract_and_run_directory` | Draft at Phase 1 handoff | `docs/AIpostdoc/results/audit_replicate_v39_phase02_target_neutral_run_result_2026_07_11.md` |
| 3A | Quarantined structured worker-output ingestion | `arc_milestone_03_gate_engine` | Draft at Phase 2 handoff | `docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md` |
| 3B | Append-only definition evolution and proposal promotion | `arc_milestone_03_gate_engine` | Draft only after Phase 3A passes | `docs/AIpostdoc/results/audit_replicate_v39_phase03b_definition_evolution_result_2026_07_11.md` |
| 4 | Forced stop and final-response enforcement | `arc_milestone_03_gate_engine` | Draft at Phase 3 handoff | `docs/AIpostdoc/results/audit_replicate_v39_phase04_final_response_enforcement_result_2026_07_11.md` |
| 5 | Protected-boundary safe continuation | `arc_milestone_03_gate_engine` | Draft at Phase 4 handoff | `docs/AIpostdoc/results/audit_replicate_v39_phase05_protected_continuation_result_2026_07_11.md` |
| 6 | Local non-BGS end-to-end fixture | `arc_milestone_05_fresh_small_paper_pilot` prerequisite only | Draft at Phase 5 handoff | `docs/AIpostdoc/results/audit_replicate_v39_phase06_generic_fixture_result_2026_07_11.md` |
| 7 | Authorized worker/pilot evaluation | `arc_milestone_05_fresh_small_paper_pilot` | Draft only after Phase 6 and new authorization | Target-specific result path selected later |

No phase may execute without its dedicated subplan. Later subplans are drafted
or refreshed at the preceding phase handoff so they reflect the accepted live
schema rather than stale assumptions.

## Phase Contracts

### Phase 0: Control-Plane Truth

Objective: make the lane control plane describe the audited next frontier and
make its validator reject mission/state/milestone frontier drift.

Promotion gate:

- both repo and lane validators accept;
- lane prose, state, and milestone registry identify the same active frontier;
- milestone 03 records the semantic repair as open without erasing historical
  V38 Phase 0-1 evidence;
- the three audited defects and Phase 1 next action are explicit;
- no implementation source changes occur in this phase.

### Phase 1: Evidence-Bound Frontier Transitions

Objective: make node closure and safe-frontier status depend on validated,
append-only transition evidence rather than mutable node status.

Required conceptual objects:

- `frontier_transition_ledger.jsonl`;
- canonical ordered frontier-definition and close-gate integrity anchor;
- typed `close_gate` on new frontier nodes;
- close-evidence manifest with node binding, run-relative evidence paths,
  computed hashes, validator IDs, and validator results;
- `audit-replicate frontier-close` command;
- compatibility delegation from `scheduler-run --mode close_selected_node`;
- effective frontier projection derived from definitions plus transitions;
- legacy migration classification `legacy_unverified_closed`.
- explicit idempotent pre-V39 migration command and record;
- caller-declared endpoint passage blocked pending validated endpoint evidence.

Promotion gate: all required negative tests block and the positive close,
tamper detection, stop-check integration, validation, and BGS compatibility
tests pass. Phase 1 cannot promote if legacy rows silently count as verified.

### Phase 2: Target-Neutral Run Substrate

Objective: introduce explicit `bgs_d447_replay_v1` and `generic_paper_v1`
profiles and a non-BGS initialization surface.

Required behavior:

- propagate actual `paper_id`;
- separate core, profile, and BGS replay files and validators;
- generic runs start at intake with no accepted BGS gates, blockers,
  reconstructions, or report;
- preserve the existing BGS invocation as a compatibility alias;
- initialize, validate, status, and resume a static non-BGS fixture.

Promotion gate: BGS regression tests pass and the generic fixture contains no
BGS-only scientific state. This is target-neutral schema evidence only.

### Phase 3A: Quarantined Worker Output

Objective: ingest a structured worker-output envelope into immutable receipts
and typed proposals without changing live authority state.

Required ledgers:

- `worker_output_receipts.jsonl`;
- `frontier_node_proposals.jsonl`.

Required proposal classes:

- `safe_task`;
- `evidence_gap`;
- `protected_action_request`;
- `review_pending`;
- `blocker_candidate`;
- `candidate_branch`.

This phase has no promotion command and cannot change the authoritative
frontier definition set. Plain prose is archived at most and returns
`blocked_untyped_worker_output`. A worker cannot declare `true_blocker`.

Promotion gate: immutable receipts and typed proposals are quarantined without
changing definitions, transitions, effective frontier state, stop authority,
or scheduler selection. Phase 3A must stop before proposal promotion.

### Phase 3B: Append-Only Definition Evolution And Proposal Promotion

Objective: add a separately reviewed authority protocol that can promote an
accepted proposal into a new frontier definition without rewriting or
silently re-anchoring the Phase 01 definition set.

Required behavior:

- proposal promotion maps the six proposal classes to the three scheduler node
  types only after source-pointer, typed close-gate, protected-action,
  duplicate, and nonclaim validation;
- a durable prepared operation binds the prior definition anchor, exact
  proposal receipt, proposed full definition/gate hashes, next ordered
  definition set, and resulting anchor before any live replacement;
- recovery is crash-atomic and caller-independent, uses the same per-run
  mutation lock, and cannot adopt an unjournaled definition or gate;
- definition history is append-only and preserves every prior anchor and
  definition-set commitment; mutation, deletion, reordering, replacement, and
  cross-profile replay fail closed;
- all authority consumers reject an incomplete definition-evolution operation
  and agree on the new frontier only after exact finalization;
- protected proposals remain pending human authority and `blocker_candidate`
  never becomes `true_blocker` without an independent certificate.

Promotion gate: interruption and forgery tests at every preparation,
replacement, fsync, and finalization boundary prove exactly-once definition
addition with no Phase 01 closure, scheduler-journal, or stop-authority bypass.

### Phase 4: Forced Final-Response Enforcement

Objective: ensure every authoritative phase close or final-response packet
internally validates transitions, proposals, blockers, boundaries, budget, and
nonclaims.

Promotion gate: open safe work, pending material proposals, missing blockers,
unsupported claims, or omitted limitations block the authoritative packet.

### Phase 5: Protected-Boundary Safe Continuation

Objective: prefer safe adjacent work over stopping at a protected boundary.

Promotion gate: fixtures prove that blocked runtime, retrieval, and publication
requests do not stop local source inspection, corpus triage, or readback when
those safe nodes exist. If none exist, emit the exact senior-PI decision packet.

### Phase 6: Local Non-BGS End-To-End Fixture

Objective: prove the local controller sequence on one static non-BGS,
no-network fixture:

```text
generic init
-> validate/resume
-> ingest structured worker output
-> quarantine proposals
-> promote one safe proposal
-> create and validate required evidence
-> evidence-bound close
-> encounter a protected proposal
-> continue adjacent local work
-> block premature final response
-> accept valid bounded close
```

Promotion gate: the trace passes and a failure-injection variant fails at each
authority boundary. This does not launch a fresh scientific paper pilot.

### Phase 7: Authorized Worker/Pilot Evaluation

Objective: after a new skeptical audit and evidence contract, run one bounded
worker smoke and then a fresh small-paper pilot or precise no-run route.

This phase requires separate authorization for the exact worker, model,
provider, retrieval, runtime, disclosure, target, budget, and allowed files.
It is not included in any Phase 0-1 launch.

## Review Protocol

Material plan, subplan, implementation, migration, and result reviews use:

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

Review statuses:

- `agreed`: advance only if local gates pass;
- `revise`: patch the same artifact and rerun focused checks;
- `bounded_fallback_agree`: require independent Codex read-only review;
- `probe_timeout` or `transport_down`: record unavailability and use one fresh
  Codex read-only fallback;
- `timeout` or `no_verdict` after a successful probe: inspect bounded logs,
  narrow the bundle once, and retry within the five-round limit;
- Opus unavailable: do not silently substitute another Claude model.

Claude is advisory and cannot authorize execution, scientific claims,
protected actions, or target-class promotion.

## Repair Loop

For every phase:

```text
PRECHECK
-> SKEPTICAL_AUDIT
-> EXECUTE_MINIMAL
-> RUN_LOCAL_CHECKS
-> ASSESS_EVIDENCE_GATE
-> READ_ONLY_REVIEW
-> REPAIR_AND_RERUN or ADVANCE_OR_STOP
```

For a fixable defect, patch the same implementation or subplan, rerun the
smallest exposing check, rerun required regressions, refresh the result, and
rerun material review. Stop after five review rounds for the same unresolved
blocker.

## Required Checks

At every material phase boundary:

```bash
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
PYTHONPATH=src python3 -m pytest tests/test_audit_replicate_cli.py -q
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py tests/test_audit_replicate_cli.py -q
```

Phase-specific focused negative tests run before the full regressions. A full
suite cannot override a failed focused veto test.

## Execution Tranches

### Tranche A: Planning and material review

Create and locally validate this program, both runbooks, Phase 0-1 subplans,
review bundle, and authorization packet. No implementation or live control-plane
mutation.

### Tranche B: Phase 0-1 visible execution

Preferred first execution. Explicit approval covers the bounded Claude review
loop and local Phase 0-1 edits only. Hard-stop after Phase 1 result and review.

### Tranche C: Optional detached Phase 0-1 execution

Alternative to Tranche B, not an additional parallel run. Runs in a copied
workspace. Only logs return automatically. It must emit a candidate diff and
artifact manifest, then stop. Reintegration is a separate reviewed action.

### Tranche D: Phase 2-6

Requires post-Phase-1 schema audit and refreshed authorization. Phase 7 remains
separately protected.

## Forbidden Actions And Claims

Without separate authorization, do not launch real research workers, public
retrieval, Dynare, pydsge, MCMC/posterior sampling, HBP/model baselines,
source model/data/YAML edits, publication, external disclosure beyond compact
review bundles, destructive git operations, commits, pushes, or reintegration
from a copied workspace.

Do not claim product readiness, funding readiness, benchmark victory,
scientific correctness, exact arbitrary-paper replication, publication
acceptance, or unsupervised autonomy.

## Program Stop Conditions

Stop with durable state only for:

- a required human or permission boundary;
- an evidence contract that cannot be made machine-testable;
- legacy migration that would require invented provenance;
- a destructive or unrelated dirty-work conflict;
- unavailable required environment with no independent safe work;
- five unresolved review rounds on the same blocker;
- an explicit user pause;
- declared budget exhaustion with the next frontier preserved.

A failed check, `REVISE`, incomplete first patch, or reviewer unavailability
with independent local work remaining is not by itself a valid stop.

## Completion Conditions

This program completes only after Phase 6 passes its local evidence gate and
the resulting limitation ledger names the exact authorization frontier for
Phase 7. Completion is not product readiness or universal paper replication.
