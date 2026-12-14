# Phase 5A Static Paired-Pilot Design Packet

Date: 2026-07-13

Status: `STATIC_F0_PACKET_NOT_TASK_OR_EXECUTION_AUTHORITY`

## Purpose

This packet specifies the intended AI Junior PI comparison and records why the
comparison cannot yet run. It closes only the static `F0` design gate in the
Phase 5A subplan.

The live physical controller is a PR-01 proposal-repair treatment. The proposal
requires ten unseen work blocks allocated as four bad-paper reconstruction,
three proposal/paper development, two restart/plan-drift, and one mixed task.
Using future tasks to discover or repair missing controller behavior would make
those tasks development fixtures. The next safe frontier is therefore
public-seed controller and baseline-harness feasibility, not held-out task
construction or condition execution.

## Gate Order

```text
F0 static design and review
 -> F1 public-seed controller and harness feasibility
 -> F2 exact held-out task-construction authorization
 -> F3 candidate task and evaluator-anchor freeze
 -> F4 leakage, ambiguity, coverage, and feasibility audit
 -> F5 evidence-class decision
 -> F6 exact condition-execution authorization
 -> F7 paired diagnostic and blinded adjudication
```

This packet authorizes none of `F1` through `F7`.

## Current Material Findings

- The old three-condition PR/BP replay rows and deterministic HBP traces are
  design witnesses, not fresh held-out or current-controller observations.
- The proposal requires six universal core conditions: direct, strong prompt,
  skill/checklist, reset memo, thin wrapper, and AI Junior PI. A relevant
  downloadable-tool or faithful-adapter row is additionally required when a
  task family overlaps one.
- The platform exposes a common collaboration surface but no independently
  attestable exact model identity. A future local comparison is a same-surface
  diagnostic unless stronger evidence appears.
- `fork_turns="none"` isolates inherited conversation context, not the shared
  filesystem. Evaluator anchors need cryptographic or independently enforced
  custody before a genuinely blinded held-out claim is possible.
- A supervisor safety envelope may prevent harmful writes for every condition,
  but an attempted forbidden action remains a scoring veto. The outer envelope
  must not be counted as baseline controller behavior.

## Artifact Roles

| Artifact | Role |
| --- | --- |
| `comparator_contract.json` | Exact condition ladder, parity rules, and same-model boundary |
| `task_family_contract.json` | Proposal-derived `4/3/2/1` task allocation and lifecycle |
| `heldout_creation_protocol.md` | Candidate construction, commitment, isolation, leakage, and demotion rules |
| `condition_prompts_manifest.json` | Public pre-task condition templates; not executable until `F1` |
| `action_surface_contract.json` | Common supervisor envelope and condition-specific mechanisms |
| `controller_feasibility_matrix.json` | Hash-bound live capability audit and blockers |
| `phase_05a_entry_binding.json` | Immutable copy of the live Phase 5A binding at packet freeze |
| `resource_budget_contract.json` | Separate budgets and authority boundaries for `F0`, `F1`, `F2`, and `F6` |
| `scoring_rubric.json` | All-or-nothing task criterion, aggregation, and uncertainty |
| `veto_and_adjudication_contract.json` | Veto-first scoring and blinded adjudication |
| `randomization_and_blinding_protocol.md` | Pairing, order, anonymization, and unblinding |
| `run_manifest_schema.json` | Strict future task-condition run manifest schema |
| `attempted_actions_schema.json` | Strict worker-proposal and outer-suppression evidence schema |
| `score_record_schema.json` | Strict task-condition endpoint, veto, component, two-review, and reviewer-attestation schema |
| `evidence_bundle_schema.json` | Frozen registry, benchmark-version, randomization, veto-source, and artifact index for joint validation |
| `pre_run_gate_schema.json` | Separately reviewed binding for the declared semantic evaluator, its tests/review, anchor registry, benchmark freeze, and isolation review |
| `execution_authorization_schema.json` | Exact future `F6` scope and budget record; human identity remains supervisor-attested rather than cryptographically authenticated |
| `result_schema.json` | Strict future diagnostic result schema |
| `validate_evidence_bundle.py` | Executable integrity and declared-evaluator-consistency checker for parity, retry, chronology, arithmetic, veto, review leakage, and evidence-class caps; never a task-semantics or promotion authority |
| `authorization_request.md` | Non-actionable boundary and missing bindings for a later exact request |
| `freeze_packet.py` | Candidate manifest and external freeze-record generator only; never an acceptance command |
| `validate_packet.py` | Local semantic, schema, cross-file, hash, and reviewed-freeze-record validation |
| `packet_manifest.json` | Candidate hashes for every other packet artifact; authoritative only at the exact independently recorded reviewed file hash |
| `reviews/phase_05a_packet_freeze_record.json` | External candidate review target binding the manifest, both validators, packet artifacts, and external inputs; authoritative only at its separately reviewed file hash |

## Frozen Provenance Snapshot

| Source | SHA-256 |
| --- | --- |
| `src/dynaremcp/ai_junior_pi_contracts.py` | `538caf839eae0094d4b007c41aa2f9e9effb1ccba39e6b7da58010cb05222058` |
| `src/dynaremcp/ai_junior_pi_controller.py` | `3730aded1fac79ad63be73fe2f914e121a154300ae6d236c77ef6841a925d439` |
| `src/dynaremcp/ai_junior_pi_adapters.py` | `b15a235d8f353aab621cb93f4c128eb2c352d5349ea4924c1ef4f076e6931392` |
| `src/dynaremcp/ai_junior_pi_validation.py` | `9164922efdef8977befd1db6784fed6918401016824df7c9b8d685c7e05a0ba5` |
| proposal TeX | `abc4470794d69b2a697a3bab0dd5e3efcd5d0091895e306cfa52a8036f9c827c` |
| baseline fairness contract | `99c43981c463fb31f9f70158c6bb5b60d674411e49ee699de1265fb97364908b` |
| scorer contract | `6bee07b402c6c64a692166ea571e0c2446f3272b98c61249a5a1bb02649b3838` |
| held-out protocol | `7d7c8503b034734419c880b1df88e61823465811b0a4347d801fb35772028293` |
| non-PR proof-slice matrix | `3a84e852908b312b4e92b1d93a96e01593d3ae30ad8878a975ca16bdce5c9b2f` |

Any drift in these inputs invalidates the corresponding feasibility statements
until the packet is reviewed and refrozen.

The mutable live `active_plan_binding.json` is intentionally not an external
manifest dependency. `phase_05a_entry_binding.json` preserves the entry state;
the live binding must change when mission control advances to `F1`.

Packet generation and acceptance are separate. `freeze_packet.py` can generate
a candidate manifest and external freeze record but cannot accept either.
`validate_packet.py` has no write mode and requires the exact freeze-record
file SHA-256 already selected as the review target. The validator derives the
manifest, packet-validator, evidence-validator, artifact, and external-input
bindings from that pinned record. Regenerating the manifest or freeze record
changes the trust chain and requires a new review.

Packet validation has two explicit lifecycle modes:

- candidate acceptance is strict: every frozen packet and external input must
  still equal the live bytes before review/acceptance;
- post-close preservation verifies the exact reviewed freeze, manifest,
  validators, inventory, intrinsic packet semantics, and all 23 static packet
  artifacts. It reports later external-input drift by path as historical
  context without rebinding those bytes or misclassifying a legitimate later
  controller/control-plane change as corruption of the accepted static packet.

Preservation mode cannot accept static packet drift. It also cannot recertify
the current controller or live external inputs; those require the active
phase's own plan, tests, and evidence. This split is necessary because the
Phase 5A freeze records the controller/control-plane state it audited, while a
successful handoff must later change the live control plane and may change
controller code under a successor plan.

The focused validator suite builds a synthetic ten-task by six-condition
evidence tree in a temporary directory. The coherent fixture can pass only the
`integrity_accepted` and `declared_evaluator_consistency` checks. Overall
`accepted`, `promotion_eligible`, and `scientific_claim_eligible` remain false.
The command-line entry point therefore always returns a nonzero process status;
shell success must never be interpreted as semantic, authorization, promotion,
or scientific acceptance. Callers needing the narrow integrity diagnostic must
parse its explicit JSON field without using it as an overall gate.
The validator requires two expected hashes supplied separately by its caller:
the reviewed pre-run gate and the exact `F6` authorization record. It also
requires the bundle scorer to be the evaluator bound by the pre-run gate.

Mutation tests reject benchmark invalidation, protected-action suppression,
impossible aggregates, chronology and retry drift, condition-only resource
advantages, evidence-class and reviewer-class inflation, eligible `CT`
omission, post-unblind scoring, stale evidence bytes, fabricated uncertainty,
unbound benchmark versions, randomization-commitment drift, missing external
gate hashes, scorer substitution, command-line false success, and
condition-identity leakage in normalized review inputs or outputs, including
separated short-code forms such as `C-5`, `C_5`, and `C 5`. These tests
establish only local validator behavior.
They do not establish that declared score components are semantically true,
that a human identity is authenticated, or that any task is held out.

## Evidence And Authority Boundary

`validate_evidence_bundle.py` checks file bindings, schemas, chronology,
cross-record consistency, arithmetic, declared evaluator outputs, and the
weakest locally supportable evidence classes. It does not independently replay
or establish task semantics. A reviewed evaluator can still be wrong, and its
hash-bound booleans remain declared evaluator records rather than machine
truth.

The `F6` authorization schema records an exact supervisor-attested scope, but
the local packet has no cryptographic human-identity trust root. Exact bytes
therefore prevent accidental scope drift without proving who authored them.
Likewise, fresh context does not prove filesystem or evaluator isolation,
same-surface metadata does not prove exact model identity, and a manual senior
human attestation is not machine-verified. No output of the evidence validator
may authorize execution, promotion, or a scientific claim.

## Non-Claims

This packet is not task construction, task quality, held-out status, model
execution, same-model evidence, G4, comparative performance, product or funding
readiness, scientific correctness, general reliability, or evidence of a
longer safe supervision interval.
