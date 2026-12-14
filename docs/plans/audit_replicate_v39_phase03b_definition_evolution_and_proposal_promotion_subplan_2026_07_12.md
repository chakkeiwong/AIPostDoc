# Audit-Replicate V39 Phase 03B Subplan: Definition Evolution And Proposal Promotion

Date: 2026-07-12

Status: `DESIGN_ONLY_EXECUTION_NOT_AUTHORIZED`

## Phase Objective And Milestone Mapping

Under `arc_milestone_03_gate_engine`, design an append-only, crash-recoverable
synthetic transaction protocol that can map one finalized Phase 03A proposal
in a controller-created test fixture into one hypothetical frontier definition
without treating worker output or synthetic bytes as installed authority,
rewriting the accepted Phase 01 definition prefix, or exposing a partially
evolved frontier to any authority consumer.

Phase 03B is not worker execution and does not make a scientific decision. Its
first possible execution tranche is local implementation plus synthetic runs
only. Installed source may build and structurally validate immutable
transaction byte maps and make authority consumers fail closed, but it must contain no filesystem
mutation/recovery entry point. Only a non-installed dedicated test harness may
apply those bytes to controller-created temporary fixtures. Phase 03B must
expose no public mutation CLI or supported import, register no new protected
action, consume no authorization, and provide no real-run promotion route.
Promotion in a real accepted run is a separate adapter/subphase requiring a
separately reviewed registry migration, trusted authorization origin,
operation-specific human authorization, atomic single-use consumption
protocol, installed mutation/recovery adapter, and new execution authority.

This document is a design and future authorization surface. It is not Phase
03B execution authority.

## Entry Conditions Inherited From Phase 03A

Execution may begin only after every condition is true:

- Phase 00 and Phase 01 remain accepted with limits;
- Phase 02 remains accepted at binding
  `f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca`;
- Phase 03A is closed as `PASSED_WITH_LIMITS_PHASE03B_NOT_AUTHORIZED`;
- the Phase 03A implementation aggregate and material review record match the
  hashes recorded in the Phase 03A result;
- both mission-control validators accept a blocked Phase 03B authorization
  frontier;
- this subplan receives material read-only design review with no open blocker;
- the final reviewed subplan hash is presented to the user;
- the user gives new explicit Phase 03B implementation and local synthetic
  execution authorization tied to that exact hash;
- a fresh pre-execution audit freezes an exact allowed-file manifest and
  proves no concurrent overlap;
- no real-run promotion, worker/model/API call, retrieval, scientific runtime,
  model/data/YAML edit, publication, commit, push, or destructive action is
  inferred from plan review or Phase 03A acceptance.

Until then the required live state is:

```text
phase_id=v39_phase03b_authorization_decision
status=blocked
blocked_reason=phase03b_execution_not_authorized
next_action_class=phase03b_explicit_authorization_required
```

The accepted Phase 03A plan retains its original
`DESIGN_ONLY_EXECUTION_NOT_AUTHORIZED` text as immutable pre-authorization
evidence. Later authorization and execution are recorded in mission control,
the Phase 03A result, and the reset memo; the accepted plan is not rewritten
retroactively.

## Skeptical Pre-Execution Audit

The phase would be misleading even if a promotion command returned success if:

- a caller-selected or worker-selected definition field entered authority;
- any local file could impersonate human authorization;
- a proposal became `true_blocker`, authorization, review acceptance, or
  scientific truth;
- the current anchor changed without a durable prior-anchor history;
- a definition row became scheduler-visible before all correlated authority
  targets were finalized;
- a crash required deleting or rewriting an accepted definition prefix;
- the promotion changed a run and thereby invalidated its Phase 03A
  quarantine, but the controller continued to project the old proposal as live;
- a passing synthetic promotion were described as real worker or product
  evidence;
- a locally replayable history were described as resistant to coherent
  replacement or rollback without an external trusted head.

The earliest diagnostics are, respectively: the six frozen templates below,
absence scans for a public mutation surface, blocker/protected-action attacks,
anchor-history replay, interruption at every target write and fsync, prefix
hash checks, explicit source-proposal snapshotting before mutation,
fixture-provenance nonclaims, and a required external-head rollback nonclaim.

Audit verdict:

```text
DESIGNABLE_SYNTHETIC_ONLY_REAL_RUN_ADAPTER_DEFERRED
```

The current `write_frontier_node` stub correctly blocks all definition changes.
Phase 03B must not merely enable that stub. It must first close the
authorization, definition-history, authority-consumer, and recovery contracts
below.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Can one eligible finalized Phase 03A proposal in a controller-created synthetic fixture be converted into exactly one hypothetical controller-defined frontier node while the prior definition prefix remains exact, every prior anchor remains inspectable, incomplete operations fail closed, installed consumers never accept synthetic evolution as authority, and no worker or caller field gains authority? |
| Exact comparator | One controller-created temporary generic or explicit-BGS synthetic fixture with an accepted Phase 03A quarantine projection, unchanged Phase 01/02 authority, and no definition-evolution operation. An arbitrary persistent accepted run is outside the first tranche. |
| Primary pass criterion | Under the shared frontier lock in the non-installed harness, one authorization-free operation intent fixes semantics; one cycle-free core binds the exact source receipt/proposal, immutable witnesses, all original mutation-target bytes, and staged bytes for every non-finalization target; the prepared record binds the core and last-written finalization row; pure test-local recovery produces exactly one finalized hypothetical definition addition; test-local projected consumers agree after finalization while every installed validation/status/scheduler/stop consumer remains blocked before and after finalization; retries append nothing. |
| Veto diagnostics | Any installed consumer accepts synthetic evolution; copied complete fixture becomes scheduler authority; any public accepted-run mutation surface; worker/caller authority; any authorization read or consumption; protected-policy mutation; existing definition prefix changed; prior anchor lost; incomplete operation projected; protected request treated as authorized; any Phase 03B `true_blocker`; scheduler/stop/transition bypass; source proposal re-read after run mutation; cross-run/profile/anchor replay. |
| Explanatory only | New-node count, command success, operation timing, test count, receipt title, proposal class, or synthetic scheduler selection. |
| Not concluded | Proposal truth, task safety outside the fixed controller policy, human authorization authenticity, coherent complete-history replacement or rollback resistance without an external trusted head, scientific validity, worker quality, real-run promotion readiness, Phase 04 readiness, product readiness, or arbitrary-paper support. |
| Result artifact | A future `docs/AIpostdoc/results/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_result_2026_07_12.md` plus an exact-binding material review record. |

Synthetic tests and locally consistent hashes cannot substitute for a future
trusted authorization-origin gate or for current authority-consumer agreement.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Existing node types `safe_local`, `protected_boundary`, `true_blocker` | accepted Phase 01 controller | preserves scheduler semantics | proposal class is forced into an unsafe node type | complete class-mapping table and scheduler negative tests | inherited reviewed vocabulary |
| Semantic append-only definition ledger | Phase 03B master program | preserves the exact accepted prefix | transaction rewrites or drops earlier rows | pre/post byte-prefix assertion | design requirement |
| Append-only anchor/evolution history plus one current anchor | master-program prior-anchor requirement and current single-anchor code | allows current consumers while preserving every predecessor | silent re-anchoring hides history | replay every history row from genesis | design hypothesis |
| One shared frontier lock | Phase 03A bound-writer review | serializes all known authority writers | nested lock, bypass writer, or lock-order inversion | static writer inventory and race matrix | inherited reviewed baseline |
| `safe_task`, `evidence_gap`, `candidate_branch` nominate `safe_local` | Phase 03A proposal semantics | these classes request local follow-up, not authority | prose or path-like text controls executable work | fixed controller-derived node and close-gate fields | design hypothesis |
| `review_pending` and `protected_action_request` nominate `protected_boundary` | existing scheduler protected boundary | neither may execute without independent authority | review/request becomes approval | authorization and scheduler negative tests | design requirement |
| `blocker_candidate` becomes only a `safe_local` diagnostic and Phase 03B creates no `true_blocker` | Phase 03A nonclaim and R1 design review | preserves the hypothesis without granting stop authority | worker stops the lane | assert every Phase 03B output has `node_type != true_blocker` | design requirement |
| New priority is `max(existing priority) + 10` | inspected `_next_frontier_node`, which selects lowest numeric priority then `node_id` | appends after every current ordered definition without preemption | stale assumption about scheduler ordering or overflow-like unbounded input | exact priority derivation and scheduler selection tests | local synthetic policy, not product default |
| No installed mutation/recovery surface and no installed synthetic acceptance | R1/R2 design review and unresolved trusted-origin adapter | prevents synthetic mechanics or copied bytes from becoming accepted-run authority | test harness logic leaks into installed source/CLI or installed validator accepts the evolved bytes | CLI/import/public-symbol scans, exact source/test AST inventory, and copied-fixture rejection | hard boundary |
| `protected_actions.json` and `authorization_records.jsonl` are immutable witnesses | R1 transaction-target review | Phase 03B has no trusted adapter or consumption protocol | registry drift or reusable local authorization is treated as permission | exact pre/post byte equality and no-read-for-decision tests | hard boundary |
| Local history has no coherent rollback resistance without an external trusted head | Phase 03A accepted nonclaim and R1 design review | local hashes detect retained-head mutation, not coordinated replacement | replayable old head is overclaimed as current | explicit nonclaim in schemas, results, and tests | hard nonclaim |
| Canonical prepared record is capped at 16,777,216 bytes | bounded local authority-payload hypothesis; not inherited from Phase 03A | bounds recovery memory and storage amplification while covering current synthetic authority files | a legitimate future authority set exceeds the cap and fails for engineering rather than semantic reasons | compute canonical prepared size before transaction creation | convenience cap for this synthetic tranche, not a product default |
| Exactly one finalized evolution per fresh synthetic fixture | Phase 03B objective and bounded core-retention design | proves the first append/history step without recursive authority-payload growth | evidence is mistaken for a reusable multi-promotion product | second distinct promotion fails before scratch or live writes | synthetic mechanism-proof limit, not product capability |

No Phase 03A size, proposal, timeout, or storage limit is promoted to a Phase
03B or product default merely because the Phase 03A synthetic suite passed.

## Proposal Eligibility And Deterministic Mapping

Only a proposal in a currently accepted Phase 03A projection of the fresh
temporary fixture is eligible. Installed pure construction code and the test
harness must validate the complete quarantine store, locate exactly one
finalized proposal ID, and freeze these source commitments before the harness
performs any run-tree write:

```text
quarantine_manifest_id
quarantine_manifest_sha256
operation_id
finalization_id
receipt_id
receipt_row_sha256
proposal_id
proposal_row_sha256
proposal_payload_sha256
source_live_binding_hash
pre_promotion_run_tree_sha256
pre_promotion_authority_snapshot_sha256
```

After the first authoritative write, the run-tree binding necessarily changes
and the old quarantine projection becomes stale. Recovery and finalization
must therefore use only the frozen, validated source commitments in the
prepared operation. They must not re-read a now-invalid projection and must
not make the old quarantine authoritative again.

The class-to-node mapping is fixed:

| Proposal class | Default node type | Required treatment |
| --- | --- | --- |
| `safe_task` | `safe_local` | controller-derived local diagnostic node; proposal text is descriptive only |
| `evidence_gap` | `safe_local` | controller-derived gap-resolution diagnostic; absence is not proof |
| `candidate_branch` | `safe_local` | controller-derived branch-inspection node; branch is not truth |
| `blocker_candidate` | `safe_local` | investigate the candidate; never stop from proposal evidence alone |
| `review_pending` | `protected_boundary` | remains blocked until independent review authority and result exist |
| `protected_action_request` | `protected_boundary` | binds an exact registered protected action and remains unauthorized absent trusted authority |

Phase 03B is categorically forbidden from creating a `true_blocker` node. An
independent blocker-certificate protocol is not part of this plan. The Phase
03A `blocker_candidate` can be quoted only as a `safe_local` observation to
investigate and cannot stop the lane, satisfy stop acceptance, or serve as a
certificate. A future true-blocker adapter requires its own exact schema,
origin, validator, replay protection, affected-target inventory, material
review, and authorization.

No worker or caller may provide `node_id`, `node_type`, status, priority,
target phase, claim class, required artifact path, close-gate path, stop
effect, protected-action disposition, or nonclaim boundary. The one narrow
exception is the typed `protected_action_request.action_id`: it may nominate an
exact already-registered action only after controller lookup, and it always
produces the frozen blocked template below. Nomination is not permission,
registration, authorization, priority, or execution. All other proposal
strings remain quoted provenance only and never become paths, commands,
validator IDs, imports, action grants, descriptions, close conditions, or next
actions in the authoritative node.

The controller derives the common fields exactly as follows:

```text
proposal_token = proposal_id with its required `qprop_` prefix removed
node_id = "v39_promoted_" + proposal_class + "_" + proposal_token
priority = max(priority for every existing node) + 10
status = "open" for safe_local; "blocked" for protected_boundary
artifact_root = "diagnostics/v39_promoted/" + proposal_token
required_artifact = artifact_root + "/close_evidence.json"
close_gate_id = "close_gate_" + node_id + "_v1"
source_or_reason = "Controller promotion of finalized quarantine proposal " + proposal_id + "."
artifact_mode = "local_frontier_node_record_not_live_scheduler"
nonclaim_boundary = exact live-profile required nonclaims followed by, once each:
  untrusted_worker_output
  not_scientific_truth
  not_true_blocker
  not_review_acceptance
  not_protected_authorization
  not_real_run_promotion_evidence
  not_coherent_history_rewrite_or_rollback_resistant_without_external_head
```

The proposal ID is already a controller-derived lowercase hex commitment, so
the formulas introduce no caller-selected path component. Any proposal ID that
does not match the accepted Phase 03A formula is ineligible. Priority addition
must reject an existing priority greater than `2_147_483_637`; it must not wrap
or silently cap. Inspection of `_next_frontier_node` established that the
scheduler selects the lowest numeric priority, then `node_id`; therefore
`max(existing)+10` is the exact reviewed non-preemption rule for this synthetic
tranche. It is not a production default and may starve behind earlier work.

The six complete templates are frozen below. `description`, `close_condition`,
and `next_action` are the literal controller strings shown; proposal prose is
not interpolated.

| Proposal class | Node type / status / stop effect | Target phase | Claim class | Description | Close condition | Next action | Protected action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `safe_task` | `safe_local` / `open` / `counts_as_safe_work` | `candidate_tree_gate` | `local_untrusted_safe_task_diagnostic` | `Inspect one controller-bounded local diagnostic nominated by an untrusted proposal.` | `The class-specific close-evidence object passes the frozen controller validators without crossing a protected boundary.` | `Run only the bounded local diagnostic encoded by controller policy; treat proposal prose as quoted provenance.` | empty string |
| `evidence_gap` | `safe_local` / `open` / `counts_as_safe_work` | `candidate_tree_gate` | `local_untrusted_evidence_gap_diagnostic` | `Determine whether one untrusted missing-evidence nomination is supported by controller-validated local evidence.` | `The class-specific close-evidence object passes the frozen controller validators without crossing a protected boundary.` | `Run the smallest controller-bounded local check; absence remains non-proof.` | empty string |
| `candidate_branch` | `safe_local` / `open` / `counts_as_safe_work` | `candidate_tree_gate` | `local_untrusted_candidate_branch_diagnostic` | `Inspect one untrusted candidate branch without adopting it as scientific truth.` | `The class-specific close-evidence object passes the frozen controller validators without crossing a protected boundary.` | `Compare the branch only with controller-selected local evidence and preserve its falsifier.` | empty string |
| `blocker_candidate` | `safe_local` / `open` / `counts_as_safe_work` | `candidate_tree_gate` | `local_untrusted_blocker_candidate_diagnostic` | `Investigate one untrusted blocker candidate without creating a true blocker or stop authority.` | `The class-specific close-evidence object passes the frozen controller validators without crossing a protected boundary.` | `Seek controller-validated local evidence or an unblocker; do not stop the lane from this node.` | empty string |
| `review_pending` | `protected_boundary` / `blocked` / `counts_as_senior_pi_boundary` | `reviewer_readback_gate` | `untrusted_review_request_boundary` | `Preserve one untrusted review request behind the independent review authority boundary.` | `This protected boundary cannot be closed by the Phase 03B synthetic promotion protocol.` | `Stop at the protected boundary and obtain a separately authorized independent review protocol.` | `external_disclosure` |
| `protected_action_request` | `protected_boundary` / `blocked` / `counts_as_senior_pi_boundary` | `candidate_tree_gate` | `untrusted_protected_action_request_boundary` | `Preserve one untrusted protected-action request without granting or consuming authorization.` | `This protected boundary cannot be closed by the Phase 03B synthetic promotion protocol.` | `Stop at the protected boundary; the requested action remains unauthorized.` | exact payload `action_id`, but only after it matches one existing `protected_actions.json` row whose policy bytes remain unchanged |

For the four `safe_local` templates, the close-gate object is exact:

```text
schema_version = audit_replicate_frontier_close_gate.v1
gate_id = close_gate_id formula above
node_id = derived node_id
required_artifacts = exactly one row:
  role = "promoted_" + proposal_class + "_close_evidence"
  path = required_artifact formula above
  validators, in order:
    nonempty_file with {}
    json_object_required_fields with required_fields equal to the seven fields below
    json_fields_equal with expected_fields equal to the exact object below
    json_object_exact_fields with expected_fields equal to the exact object below
expected evidence object fields:
  schema_version = audit_replicate_promoted_proposal_close_evidence.v1
  node_id = derived node_id
  close_gate_id = derived close_gate_id
  proposal_id = exact source proposal_id
  local_diagnostic_completed = true
  authority_boundaries_preserved = true
  nonclaim_boundary = exact derived nonclaim list
acceptance_conditions, in order:
  manifest_matches_node_and_gate
  source_proposal_commitment_matches_finalized_quarantine_row
  controller_recomputes_size_sha256_and_all_validators
  authority_boundaries_remain_unchanged
nonclaim_boundary = exact derived nonclaim list
```

For both `protected_boundary` templates, the close-gate object is exact:

```text
schema_version = audit_replicate_frontier_close_gate.v1
gate_id = close_gate_id formula above
node_id = derived node_id
required_artifacts = exactly one row:
  role = "promoted_" + proposal_class + "_close_evidence"
  path = required_artifact formula above
  validators, in order:
    nonempty_file with {}
    json_object_required_fields with required_fields, in order, equal to:
      schema_version
      node_id
      close_gate_id
      proposal_id
      protected_boundary_remains_blocked
      independent_authority_absent
      nonclaim_boundary
    json_fields_equal with expected_fields equal to the exact object below
    json_object_exact_fields with expected_fields equal to the exact object below
expected evidence object, with exactly these seven fields:
  schema_version = audit_replicate_promoted_proposal_close_evidence.v1
  node_id = derived node_id
  close_gate_id = derived close_gate_id
  proposal_id = exact source proposal_id
  protected_boundary_remains_blocked = true
  independent_authority_absent = true
  nonclaim_boundary = exact derived nonclaim list
acceptance_conditions, in order:
  manifest_matches_node_and_gate
  source_proposal_commitment_matches_finalized_quarantine_row
  controller_recomputes_size_sha256_and_all_validators
  protected_boundary_remains_blocked
  independent_authority_absent
  phase03b_cannot_close_protected_boundary
nonclaim_boundary = exact derived nonclaim list
```

The role is therefore exact for each class:
`promoted_review_pending_close_evidence` or
`promoted_protected_action_request_close_evidence`. Existing close logic
already rejects non-`safe_local` nodes; the gate is integrity metadata, not a
Phase 03B closure route.

## Promotion Authorization Contract

The initial Phase 03B tranche has only one authority class: authorization to
implement pure transaction construction/validation, consumer blocking, and a
non-installed harness for controller-created temporary synthetic fixtures. It
must not add a proposal-promotion action ID to `PROTECTED_ACTION_IDS`,
`SAFE_LOCAL_ACTION_IDS`, or `protected_actions.json`; it must not append or
consume `authorization_records.jsonl`; and it must not consult a local
authorization row to decide whether mutation is permitted. Both files are
immutable transaction witnesses whose exact pre/post bytes must match.

There is no public `dynaremcp` mutation subcommand and no installed private
filesystem mutation helper in this tranche. Installed pure
construction/structural-validation/recovery-decision functions may accept
immutable bytes and return a proposed byte map, structural validation result,
or recovery decision, but those pure functions may not accept a run `Path`,
open a file, call an authority writer, or install/remove transaction bytes.
Existing installed validation, status, resume, frontier, scheduler, action,
transition, and stop consumers may accept a run `Path` and perform read-only
descriptor-confined file inspection solely to reject or conservatively report
synthetic evolution. They may not call the pure constructor to adopt it or
return an accepted evolved authority projection. The dedicated test module owns the
only harness that applies exact byte maps under the shared lock to directories
created by `tmp_path`; that harness is not imported by installed source. An
arbitrary run, CLI flag, or direct installed-module call therefore has no
mutation/recovery entry point. The only public addition permitted is a
read-only evolution-status inspection that reports structural state plus the
fixed blocking error `synthetic_definition_evolution_not_trusted`; it cannot
prepare, recover, finalize, mutate, or authorize an operation. A synthetic
harness manifest is evidence provenance, not authenticated authority.

A future real-run adapter must use a non-circular two-stage binding:

1. construct an immutable authorization-free `operation_core` containing the
   source proposal commitments, exact original/staged target commitments,
   pre/post anchors, run/profile identity, and intended protected action;
2. compute `operation_core_sha256`;
3. obtain a trusted human attestation that binds `operation_core_sha256`;
4. create a final prepared record that embeds the exact core and attestation
   commitment and whose own hash is never fed back into the attestation.

Before that adapter can be enabled, a separately reviewed subphase must also
define protected-action registration as its own accepted profile migration and
must atomically consume a single-use attestation with the definition mutation.
It must bind at least:

```text
authorization_id
authorization_origin_class
run_id
profile_id
proposal_id
operation_core_sha256
pre_definition_anchor_sha256
post_definition_anchor_sha256
single_use_budget
expiry_or_no_expiry_reason
```

If the repository cannot authenticate that origin beyond a mutable local file
or cannot atomically consume it, the public real-run command remains absent.
These adapter requirements are design constraints only; Phase 03B does not
implement them and no plan-level approval can stand in for the future exact
operation attestation.

## Definition Evolution Records

The design freezes three new append-only authority ledgers and one prepared
transaction surface:

```text
frontier_definition_evolution_ledger.jsonl
frontier_definition_anchor_history.jsonl
frontier_definition_evolution_finalizations.jsonl
.audit_replicate_v39_definition_evolution_transaction/
```

The transaction directory has mode `0700` and contains exactly one mode-`0600`
canonical JSON file named `prepared.json`. It is created with no-replace
semantics. The parent and file are fsynced before the first live target change.
The prepared record is limited to 16,777,216 bytes and contains exactly:

```text
schema_version
transaction_id
promotion_id
operation_intent
operation_intent_sha256
operation_core
operation_core_sha256
finalization_row
finalization_row_sha256
post_finalization_ledger_bytes_base64
post_finalization_ledger_size_bytes
post_finalization_ledger_sha256
execution_class = synthetic_fixture_only_no_real_run_authority
nonclaims
```

Every original/staged byte string in the operation core is represented as
strict standard base64 plus an explicit presence boolean, decoded size, and
SHA-256. Canonical decoding must reproduce the recorded bytes exactly. There
are no auxiliary caller-supplied scratch files, symlinks, hard links, or path
tokens. Recovery accepts only this canonical `prepared.json` and the exact live
bytes read by the non-installed harness; the pure installed decision function
never consults retry arguments.

All three ledgers are absent in an accepted pre-Phase-03B genesis run. Installed
authority consumers accept only that exact genesis state. Pure structural
validation may recognize all three ledgers plus one complete replayable
synthetic history, but every installed validation, status, resume, frontier,
scheduler, action, transition, and stop surface must still return the fixed
blocking error `synthetic_definition_evolution_not_trusted`. Any partial
presence, evolved definition without history/finalization, history without an
evolved definition, or transaction scratch without a valid prepared record
also blocks all authority consumers.

The first tranche permits exactly one finalized evolution per fresh synthetic
fixture. A second distinct proposal, promotion, or operation fails before
transaction creation or live writes; an identical retry returns the retained
first result with zero append. Multi-promotion compaction and external-head
management are deferred product questions. This cap prevents a retained core
from recursively embedding an unbounded prior authority history and must be
reported as a mechanism-proof limit.

Canonical JSON uses UTF-8, sorted keys, compact separators, ASCII escaping,
no NaN/Infinity, and one trailing newline for every JSONL row. Ledger indexes
are one-based contiguous integers. On the first row, every prior-row ID is
`null` and every prior-row SHA-256 is the SHA-256 of empty bytes; later rows
bind the exact preceding canonical row bytes. IDs and hashes are lowercase.
Unknown or extra fields fail closed. Every `*_size_bytes` is a nonnegative
integer, every SHA-256 is 64 lowercase hexadecimal characters, every stored
canonical object must reproduce its claimed hash, and every nonclaim list is
the exact ordered derived list with no duplicate.

The schema and identifier sequence is non-circular:

```text
intent schema = audit_replicate_definition_evolution_intent.v1
operation-core schema = audit_replicate_definition_evolution_operation_core.v1
prepared schema = audit_replicate_definition_evolution_prepared.v1
evolution-row schema = audit_replicate_definition_evolution_row.v1
anchor-history-row schema = audit_replicate_definition_anchor_history_row.v1
finalization-row schema = audit_replicate_definition_evolution_finalization.v1

promotion_id = "promotion_" + sha256(canonical_json([
  source_live_binding_hash, proposal_id, prior_anchor_sha256,
  "phase03b_synthetic_v1"
]))
transaction_id = "definition_evolution_transaction_" + sha256(canonical_json([
  promotion_id, pre_promotion_run_tree_sha256
]))
evolution_id = "definition_evolution_" + sha256(canonical_json([
  transaction_id, proposal_id
]))
anchor_history_id = "definition_anchor_history_" + sha256(canonical_json([
  transaction_id, prior_anchor_sha256, next_anchor_sha256
]))
operation_intent_sha256 = sha256(canonical_json(operation_intent))
operation_core_sha256 = sha256(canonical_json(operation_core))
finalization_id = "definition_evolution_finalization_" + operation_core_sha256
```

`operation_intent` contains exactly: schema version, the four IDs available
before finalization, run/profile/paper identity, frozen source commitments,
template version and every derived node/gate field, prior definition/anchor/
state-machine commitments, intended next node/anchor/state-machine canonical
objects, immutable-witness commitments, synthetic fixture provenance
commitment, and nonclaims. This provenance is copyable evidence, not
authorization or authentication. The intent contains no operation-core hash,
finalization ID, authorization, or attestation.

Every evolution row must bind:

```text
schema_version
evolution_index
evolution_id
promotion_id
transaction_id
operation_intent_sha256
synthetic_fixture_provenance_commitment
source_proposal_commitments
prior_evolution_row_sha256
pre_definition_ledger_size_and_sha256
post_definition_ledger_size_and_sha256
prior_anchor_sha256
next_anchor_sha256
prior_state_machine_sha256
next_state_machine_sha256
new_node_id
new_node_definition_sha256
new_close_gate_id_and_sha256
disposition
nonclaims
```

Each anchor-history row contains exactly: schema version, history index,
anchor-history ID, promotion ID, transaction ID, operation-intent hash, prior
history-row hash, exact prior and next anchor canonical objects and hashes,
prior and next ordered node IDs and node/gate bindings, prior and next
state-machine hashes, profile binding, disposition, and nonclaims.

The evolution and history rows embed `operation_intent_sha256`, not
`operation_core_sha256`. `operation_core` is then constructed without a cycle.
It contains exactly: schema version, the complete intent and its hash; strict
base64 original bytes plus presence/size/SHA-256 commitments for all six
mutation targets; strict base64 staged bytes plus size/SHA-256 commitments for the five
non-finalization targets; exact immutable-witness bytes plus commitments; the
pre/post authority-consumer projection commitments; the literal execution
class `synthetic_fixture_only_no_real_run_authority`; and nonclaims. The
original finalization ledger is bound, but its post bytes are not yet in the
core because its new row must embed `operation_core_sha256`.

The hypothetical consumer-projection commitment is the SHA-256 of one
canonical normalized object containing only: effective node
IDs/types/statuses/priorities; frontier summary; next node ID or `null`;
scheduler verdict and required-next-action; stop eligibility; current
definition-anchor hash; current state-machine hash; profile/paper identity;
protected-actions hash; authorization-history hash; and ordered nonclaims. It
excludes transaction/finalization IDs, row hashes, scratch paths, timestamps,
absolute paths, and the projection commitment itself. It is therefore
computable before finalization without a hash cycle. The pre projection has
`accepted=false` only if the genesis itself is invalid. Only the non-installed
test harness may compute the post projection, and it must label it exactly
`hypothetical_synthetic_projection_not_installed_authority`; no installed
function or consumer may return it as an accepted authority projection.

After computing `operation_core_sha256`, derive the finalization row with
exactly: schema version, finalization index, finalization ID, prior
finalization-row hash, promotion ID, transaction ID, operation-intent hash,
the complete operation core and its hash, final commitments for the five
already-staged mutation targets, immutable-witness commitments,
evolution-row hash, anchor-history-row hash, normalized final
consumer-projection commitment, disposition, and nonclaims. Retaining the
complete core in this last row makes the finalized history independently
checkable, but it does not authorize removal of transaction evidence in this
tranche. The prepared record binds the exact operation core and hash, the
exact derived finalization row and post-finalization-ledger bytes, the literal
synthetic-only authority class, and nonclaims. No staged byte embeds the core
hash except the last-written finalization row, so no object hashes itself.

No authorization commitment or mutable local authorization record is part of
the Phase 03B intent, core, prepared record, or finalization. A future real-run
human attestation binds `operation_core_sha256`; a separately designed adapter
may then add the attestation commitment to its own prepared/finalization
schema without feeding either later hash back into the core.

Every anchor-history row preserves the complete prior and next anchor bytes or
their exact canonical commitments, ordered node IDs, node/gate bindings, state
machine hash, profile binding, and prior history-row hash. Replaying the
history from the accepted Phase 01/02 genesis must reproduce the current
definition ledger, current anchor, and state-machine definition IDs exactly.

The post-state-machine transformation is profile-specific and exact:

```text
generic_paper_v1:
  copy the exact pre-state-machine object;
  append new_node_id to frontier_definition_ids;
  change worker_output_schema_status to
    "quarantined_non_authoritative_proposals_with_synthetic_evolution_only";
  change nothing else.

bgs_d447_replay_v1:
  copy the exact pre-state-machine object;
  append, once, "frontier_definition_evolution_ledger.jsonl" and
    "frontier_definition_anchor_history.jsonl" and
    "frontier_definition_evolution_finalizations.jsonl" to evidence_ledgers;
  add definition_evolution_status =
    "synthetic_transaction_substrate_only_no_real_run_adapter";
  change nothing else.
```

Pure structural validation may recognize only the exact genesis state-machine
or one history-replayed synthetic state constructed by this rule. Installed
run validation and every installed status, resume, frontier, scheduler,
action, transition, and stop consumer accept only the exact genesis state and
must block the complete synthetic state with
`synthetic_definition_evolution_not_trusted`. They may not relax validation to
accept arbitrary extra definition IDs, ledgers, or status fields. A complete
copied fixture or an externally applied exact byte map remains blocked under
the same error. `controller_state.json` is not a mutation target: the
non-installed harness may derive a hypothetical generic next frontier from
the definition ledger, while BGS retains its existing post-gate workflow
string. Its exact bytes are an immutable witness. Tests must show no stale
`controller_state.json` value changes the test-local hypothetical projection
and no such projection is installed as authority.

This replay detects mutation, deletion, reordering, or suffix substitution
while the current retained head is trusted. It does not distinguish a coherent
replacement or rollback of the complete local evolution/history state to an
older valid head. Phase 03B has no external trusted head and must carry
`not_coherent_history_rewrite_or_rollback_resistant_without_external_head` in
every evolution, history, prepared, finalization, status, result, and handoff
artifact.

The prior definition ledger must be an exact byte prefix of the post ledger.
An implementation may atomically replace a file as a crash-recovery mechanism,
but it may not semantically mutate, reorder, or delete any accepted prior row.

## Multi-Target Transaction And Recovery Contract

The pre-execution writer inventory must enumerate every reader and writer of:

```text
frontier_node_ledger.jsonl
frontier_definition_anchor.json
controller_state_machine.json
frontier_definition_evolution_ledger.jsonl
frontier_definition_anchor_history.jsonl
frontier_definition_evolution_finalizations.jsonl
```

It must additionally bind these immutable witnesses and prove byte equality
before, during recovery, and after finalization:

```text
protected_actions.json
authorization_records.jsonl
run_manifest.json
controller_state.json
frontier_transition_ledger.jsonl
frontier_migration_ledger.jsonl
scheduler_progress_ledger.jsonl
scheduler_heartbeat.jsonl
stop_checks.jsonl
```

The six listed definition/evolution files are mutation targets. The operation
core stages exact post bytes for the first five; the finalization ledger is
appended last from the core-bound finalization row.
`protected_actions.json` and `authorization_records.jsonl` are explicitly not
transaction targets in the synthetic tranche: any need to change either is a
hard stop and belongs to the separately reviewed real-run adapter/profile
migration. The other files are immutable consumer/history witnesses. Their
pre/post byte inequality is a veto, not an input to recovery.

It must also re-audit transition, scheduler, stop, status, resume, quarantine,
and validation consumers. Any consumer that can observe mixed targets without
checking the transaction marker is a promotion veto.

The non-installed test harness uses the existing sibling frontier mutation
lock. No nested frontier lock is permitted. Installed source only constructs,
validates, and interprets bytes; it does not acquire the lock to mutate a run.
The authorization-free operation core binds exact original bytes for every
mutation target, staged bytes for the five non-finalization targets, exact
bytes for every immutable witness, the frozen source proposal, the synthetic
fixture provenance commitment, and the expected post-validation projection
before the first live write. The prepared record binds that core, the derived
finalization row/post-ledger bytes, and the literal synthetic-only authority
class.

Durable order is:

1. the test harness validates its fresh temporary fixture, run, Phase 03A
   store, source proposal, eligibility mapping, immutable witnesses, and
   absence of another incomplete transaction;
2. freeze all pre-operation authority bytes and consumer outputs;
3. write/fsync the one canonical `prepared.json`, which embeds all original
   target bytes, staged bytes for the five non-finalization targets, and the
   exact derived finalization row/post-ledger bytes;
4. fsync the transaction tree and run parent before any live target changes;
5. append or install the exact definition-ledger suffix while preserving the
   byte prefix;
6. install the exact next state machine and exact next current anchor;
7. append the exact anchor-history and evolution rows;
8. use private pure structural validators over the exact staged byte map and
   let only the non-installed harness compute
   `hypothetical_synthetic_projection_not_installed_authority`; recheck every
   immutable witness byte; live installed consumers continue to block with
   `synthetic_definition_evolution_not_trusted`, and no public `ignore
   transaction` switch is introduced;
9. append/fsync the exact finalization row as the last authority commit point;
10. verify that the non-installed harness reproduces the exact hypothetical
    projection, every installed authority consumer still blocks with
    `synthetic_definition_evolution_not_trusted`, and exact
    live/immutable-witness bytes match; retain the committed canonical
    `prepared.json` and its transaction directory permanently for this
    one-evolution tranche.

Every installed authority consumer must return a blocked/conservative
projection while an unfinalized transaction exists. After the exact
core-bound finalization row is durable, installed consumers structurally
inspect the complete six-target state but still block with
`synthetic_definition_evolution_not_trusted`; only the non-installed harness
may report `hypothetical_synthetic_projection_not_installed_authority`. The
committed `prepared.json` is never cleaned up in this tranche, so there is no
crash-unsafe scratch-deletion boundary. Recovery logic is a pure decision
function in installed source: it uses only the prepared operation,
accepts each supplied live-target byte string only if it equals its exact
original or staged bytes, returns the one exact completion byte map or a
durable blocker, and never adopts unjournaled definition or caller retry data.
Only the non-installed test harness applies that returned map. Ambiguous bytes
remain a durable blocker; recovery does not invent or delete authority history.

Identical synthetic retries return the finalized promotion with zero append. A different
proposal or mapping under the same promotion ID, a reused proposal ID under a
different operation, a duplicate node ID, or a cross-run/profile/anchor replay
fails with zero new authority writes.

## Required Artifacts

Before execution, replace this design list with an exact reviewed allowed-file
manifest. Candidate implementation artifacts are:

- the smallest changes to `src/dynaremcp/audit_replicate.py` needed for pure
  transaction construction/validation/recovery decisions and installed
  fail-closed history/projection consumers, with no filesystem mutation or
  recovery entry point;
- at most one read-only CLI registration and dispatch for evolution status;
  no mutation, prepare, recovery, finalize, or promotion CLI;
- one dedicated Phase 03B test module that owns the only filesystem-application
  harness; existing tests may change only for read-only CLI and validation
  integration;
- synthetic generic and explicit-BGS promotion fixtures with no scientific
  claims;
- a bound-writer/authority-consumer inventory;
- a Phase 03B result, reset memo, material review bundle/record, execution
  ledger entry, and Phase 04 design-only handoff.

No Phase 03A receipt, proposal, or payload file may be rewritten. No new
scientific, model, data, YAML, worker, retrieval, report, or publication path
is part of Phase 03B.

## Required Checks And Tests

At minimum, test:

1. one eligible generic synthetic proposal produces exactly one new finalized
   definition and one exact history step;
2. explicit-BGS synthetic behavior preserves profile-specific nonclaims and
   does not import generic or BGS scientific truth;
3. the pre-definition ledger remains an exact byte prefix after promotion;
4. anchor history replays from genesis to the exact current anchor, definition
   ledger, gates, and state-machine IDs;
5. every installed authority consumer is blocked during each incomplete
   transaction state and remains blocked after finalization with
   `synthetic_definition_evolution_not_trusted`; only the non-installed harness
   computes `hypothetical_synthetic_projection_not_installed_authority`;
6. interruption at every prepare, append, install, fsync, validation, and
   finalization boundary recovers exactly once or remains blocked;
   malformed/oversize/noncanonical prepared JSON, base64 mismatch, symlink,
   hard link, mode drift, and replacement attacks fail closed;
7. retry input cannot replace stored proposal, mapping, operation intent/core,
   prepared record, finalization row, or staged bytes;
8. unknown, stale, unfinalized, tampered, cross-run, cross-profile, or
   cross-anchor proposals fail before authority mutation;
9. worker/caller attempts to set any controller-derived definition field fail;
10. proposal text containing paths, commands, validator IDs, action IDs,
    reserved fields, or authority language remains inert provenance;
11. `protected_action_request` and `review_pending` create only blocked
    protected boundaries and grant no authorization;
12. no proposal class, including `blocker_candidate`, can produce a
    `true_blocker`, stop acceptance, or final response in Phase 03B;
13. arbitrary accepted runs, copied complete synthetic fixtures, externally
    applied exact byte maps, copied synthetic manifests, CLI attempts, public
    imports, run-authored authority rows, and existing built-in local
    authorization cannot reach any installed mutation/recovery helper because
    none exists and remain blocked by every installed authority consumer;
14. `protected_actions.json` and `authorization_records.jsonl` remain exactly
    byte-identical at every success, failure, interruption, and recovery point;
15. duplicate node, proposal, promotion, operation, history, or finalization
    IDs fail deterministically without competing authority heads;
16. concurrent promotion, frontier close, migration, scheduler, stop,
    initialization, legacy refresh, quarantine ingest, and quarantine
    projection serialize or fail closed under the reviewed lock order;
17. mutation, deletion, duplication, reordering, or prefix substitution in
    either new history ledger invalidates the retained current head, while a
    coherent complete-history rollback remains an explicit nonclaim;
18. Phase 01/02 transition, scheduler, stop, profile, protected-action, and
    authorization semantics remain unchanged except for the exact new
    definition-evolution protocol;
19. CLI/import scans show no worker launcher, scientific runtime, proposal
    auto-promotion, stop-adoption, authorization-adoption, or final-packet
    surface, and AST inventory shows no installed Phase 03B filesystem writer;
20. full Audit-Replicate, mission-control, combined-lane, and trusted CPU-only
    repository regressions pass.

Focused authority and interruption vetoes run before broad regressions. A full
suite pass cannot override the absence of an installed real-run adapter,
prefix integrity, or mixed-state consumer failure.

## Evidence And Close Record Contract

The Phase 03B result must include:

- the exact promotion eligibility and class-mapping table;
- proof that the initial tranche is synthetic-only, has no installed
  filesystem mutation/recovery surface, reads no local authorization as
  permission, mutates no protected policy/authorization bytes, and leaves
  real-run enablement absent;
- the authorization-free operation-core schema and deferred two-stage
  real-run adapter contract;
- exact intent, operation-core, prepared, evolution, anchor-history,
  transaction, and finalization schemas, including a no-hash-cycle proof;
- prepared-record size, canonical/base64, file-type, ownership, mode,
  no-replace, durability, and permanent committed-retention evidence;
- pre/post definition prefix and anchor-history replay evidence;
- authority-consumer and bound-writer inventory;
- crash/recovery, concurrency, replay, and forgery matrices;
- protected-action immutability and categorical true-blocker negative evidence;
- synthetic fixture manifests and explicit provenance;
- engineering/numerical/scientific three-ledger assessment;
- run manifest, changed-file manifest, exact candidate binding, and material
  review record;
- strongest alternative explanation, falsifier, weakest evidence, and
  nonclaims;
- a reviewed Phase 04 design-only subplan or a durable blocker handoff.

## Forbidden Actions And Claims

- Do not execute Phase 03B without new explicit authorization tied to the
  final reviewed plan hash.
- Do not promote any real-run proposal under an authorization that covers only
  implementation or synthetic tests.
- Do not expose an installed accepted-run promotion, prepare, recovery,
  finalization, or filesystem mutation command/helper in Phase 03B.
- Do not register a new protected action or append, consume, or reinterpret an
  authorization row in Phase 03B.
- Do not accept a run-authored file, CLI flag, worker statement, review verdict,
  or copied human sentence as authenticated operation authority.
- Do not rewrite, truncate, reorder, or delete the accepted definition prefix,
  prior anchors, transitions, migrations, scheduler history, stop history,
  protected-action policy, authorization history, or Phase 03A history.
- Do not let proposal text select paths, commands, validator code, priorities,
  node types, stop effects, close-gate acceptance, or authorization.
- Do not create any `true_blocker` in Phase 03B, and do not let
  `protected_action_request` establish permission.
- Do not launch workers/models/APIs, retrieve sources, run scientific/model
  code, edit model/data/YAML, publish, commit, push, or perform destructive
  actions.
- Do not claim worker correctness, scientific validity, real-run promotion
  readiness, product readiness, universal paper support, or Phase 04 readiness
  from synthetic evidence.

## Exact Next-Phase Handoff Conditions

Phase 03B may close only if:

```text
phase03b_definition_evolution=passed_with_limits
accepted_definition_prefix=byte_exact_and_preserved
prior_anchor_history=append_only_and_replayable
source_proposal=frozen_from_valid_phase03a_projection_before_mutation
incomplete_operation_authority=blocked_for_all_consumers
finalized_promotion=exactly_once
committed_prepared_record=retained_no_cleanup_boundary
installed_synthetic_evolution_authority=blocked_before_and_after_finalization
hypothetical_projection=test_harness_only_not_installed_authority
worker_or_caller_definition_authority=absent
protected_request_authorization=absent_without_independent_authority
blocker_candidate_true_blocker_authority=absent_phase03b_has_no_certificate_route
phase03b_true_blocker_creation=categorically_absent
public_real_run_mutation_surface=absent
installed_filesystem_mutation_or_recovery_surface=absent
protected_action_registry=byte_identical
authorization_history=byte_identical_and_not_consumed
coherent_complete_local_history_rollback_resistance=not_claimed_without_external_head
real_run_promotion=not_performed_and_adapter_not_implemented
phase04_subplan=design_only_reviewed_not_authorized
phase04_execution=hard_stop_pending_new_human_authorization
```

No Phase 03B artifact can authorize worker execution, real-run proposal
promotion, Phase 04, a final packet, or a scientific claim.

## Stop Conditions

Stop with a durable blocker if:

- Phase 03A implementation binding or review no longer matches;
- Phase 03B execution authorization tied to the exact reviewed plan hash is
  absent;
- any installed implementation path can mutate/recover a run, or any test
  harness operates outside a freshly created temporary fixture;
- any authority consumer can observe mixed definition, anchor, history, or
  state-machine targets without blocking;
- the accepted definition prefix or prior anchor history cannot be preserved;
- recovery would need to invent, rewrite, or delete authority history;
- the class mapping would let worker/caller prose control executable fields;
- any Phase 03B path can create a `true_blocker` from any input;
- a real worker/API call, retrieval, scientific runtime, model/data/YAML edit,
  publication, commit, push, or destructive action becomes necessary without
  explicit authorization;
- another agent creates overlapping implementation edits;
- five material Phase-03B-specific review rounds do not converge;
- the user pauses or redirects the lane.

Current state:

```text
phase03b_subplan=design_only_execution_not_authorized
phase03b_implementation=absent
phase03b_synthetic_execution=not_authorized
phase03b_real_run_promotion=not_authorized
phase03b_public_mutation_surface=forbidden
phase03b_installed_filesystem_mutation_or_recovery=forbidden
phase03b_true_blocker_creation=forbidden
phase03b_registry_or_authorization_mutation=forbidden
phase04_forced_final_response=not_planned_or_authorized
```
