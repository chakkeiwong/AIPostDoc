# Audit-Replicate V39 Phase 03B Design Codex Fallback Review

Date: 2026-07-12

Reviewer class: fresh internal Codex read-only material reviewer

Authority: advisory design review only; no Phase 03B implementation,
synthetic execution, real-run promotion, worker/model/API, retrieval,
scientific runtime, model/data/YAML edit, publication, commit/push, product
claim, or scientific-claim authority.

Claude review remained unavailable because the external-disclosure route was
blocked before process creation. No repository content was sent. This record
is a lower evidence class and cannot substitute for human authorization.

## Round R1

Review target:

```text
f0c182a1e4ad56b5394e3c979579bd0896a7503435a3ab5ad8371bc312905a82  docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md
```

The reviewer independently recomputed and matched the exact target hash.

### Findings

1. `HIGH` - The real-run authorization binding was circular. The draft made
   the adapter bind the prepared-operation hash while the prepared operation
   bound the authorization commitment. It also exposed an
   authorization-bound candidate surface before the trusted origin, verifier,
   single-use consumption, and expiry protocol existed. Required repair:
   define an authorization-free immutable operation-core hash, let a future
   attestation bind that core, bind both only in a later prepared record, and
   keep the initial tranche strictly synthetic-only.
2. `HIGH` - The transaction inventory omitted authority state that the draft
   proposed changing or consuming. It required a new protected action while
   omitting `protected_actions.json` and authorization-consumption state from
   the target protocol. Required repair: either design a separately accepted
   registry migration plus atomic single-use consumption or leave registry and
   authorization bytes unchanged and defer the real-run adapter.
3. `HIGH` - The deterministic class mapping left authority-bearing fields
   unspecified: node ID, status, priority, target phase, claim class, artifact
   path, close-gate schema/validators, and protected-action binding. Required
   repair: freeze all six complete controller-derived templates and formulas
   before implementation authorization.
4. `HIGH` - The `true_blocker` exception created an undefined authority route.
   No exact certificate schema, origin, validator, replay protection, affected
   targets, or authorization class existed. Required repair: forbid Phase 03B
   `true_blocker` creation or separately design and review the complete
   certificate protocol.
5. `MEDIUM` - Append-only replay overclaimed rollback resistance. A coherent
   replacement or rollback of the complete local state could remain replayable
   without an external trusted head. Required repair: carry the Phase 03A
   coherent-history rollback nonclaim or add a trusted external head.

The reviewer found the synthetic comparator, proxy-metric boundaries,
environment scope, evidence contract, and stop conditions otherwise
appropriately fail-closed. The verdict did not authorize implementation or
real-run promotion.

```text
VERDICT: REVISE
```

### R1 Repair Disposition

The same subplan was patched visibly. The repair:

- removed every installed/public filesystem mutation or recovery surface from
  the initial tranche and confined byte application to a non-installed test
  harness over fresh temporary fixtures;
- separated a semantic operation intent, a cycle-free authorization-free
  operation core, and a last-written core-bound finalization row;
- deferred protected-action registration, trusted attestation, atomic
  single-use consumption, and real-run mutation to a separately reviewed
  adapter/subphase;
- made `protected_actions.json` and `authorization_records.jsonl` exact
  immutable witnesses;
- froze all six node templates, identifier/priority/path formulas,
  close-gate validators, profile-specific state-machine transforms, canonical
  schemas, scratch format, durability rules, and transaction order;
- categorically forbade Phase 03B `true_blocker` creation;
- added the exact coherent complete-local-history rollback nonclaim;
- distinguished pure staged validation from live post-finalization consumer
  agreement;
- capped the first tranche at one finalized evolution per fresh synthetic
  fixture and documented that mechanism-proof limit.

R2 target:

```text
cf73215d5282821bd106479da07a4cb823ea61a20ec825005d6d8c1485ef2f9f  docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md
```

## Round R2

The reviewer independently recomputed and matched the exact R2 target.

### Findings

1. `HIGH` - Copyable synthetic bytes could become installed scheduler
   authority. The draft let installed consumers accept a fully replayed
   synthetic history even though the synthetic provenance was explicitly not
   authenticated. Absence of an installed writer did not prevent an external
   caller from applying a pure byte map or copying a complete fixture.
2. `HIGH` - The two protected-boundary close-gate templates were not fully
   byte-exact. Their artifact role, validator inputs, fields, and ordered
   acceptance conditions were described by reference rather than completely
   enumerated.
3. `MEDIUM` - Scratch deletion was crash-unsafe. Deleting `prepared.json`
   before removing its directory could leave an invalid transaction directory
   that blocked consumers while making recovery impossible.
4. `MEDIUM` - The categorical no-`Path` rule contradicted required installed
   read-only consumers. The boundary needed to distinguish pure construction
   and recovery-decision functions from descriptor-confined read-only status
   and validation consumers.

```text
VERDICT: REVISE
```

## R2 Repair Disposition

The same design-only subplan was patched visibly. The repair:

- requires every installed validation, status, resume, frontier, scheduler,
  action, transition, and stop surface to block a complete synthetic evolution
  with `synthetic_definition_evolution_not_trusted` before and after
  finalization;
- requires copied complete fixtures and externally applied exact byte maps to
  remain blocked;
- reserves `hypothetical_synthetic_projection_not_installed_authority` for the
  non-installed test harness only;
- fully enumerates both protected-boundary close-gate templates;
- permanently retains committed canonical `prepared.json` for the one-
  evolution tranche and removes the cleanup boundary;
- limits the no-`Path`/no-open rule to pure construction and recovery-decision
  functions while permitting fail-closed descriptor-confined read-only
  consumers.

R3 target:

```text
dfd2c8ccd511965f0cb4ba6571ebddef342f3ad99ac85f554fa2f28b1ca25df8  docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md
```

R3 status: `PENDING_READ_ONLY_REVIEW`.

## Round R3

The reviewer independently recomputed and matched exact plan hash
`dfd2c8ccd511965f0cb4ba6571ebddef342f3ad99ac85f554fa2f28b1ca25df8`.

No material findings remained. The reviewer confirmed:

- every installed validation, status, resume, frontier, scheduler, action,
  transition, and stop consumer blocks complete synthetic evolution with
  `synthetic_definition_evolution_not_trusted`;
- copied complete fixtures and externally applied exact byte maps remain
  blocked;
- only the non-installed harness may compute
  `hypothetical_synthetic_projection_not_installed_authority`;
- both protected-boundary close-gate templates are exact;
- canonical `prepared.json` and its transaction directory are retained
  permanently for the tranche;
- the no-`Path`/no-open restriction is scoped to pure construction,
  structural-validation, and recovery-decision functions;
- the intent/core/finalization graph remains acyclic, protected policy and
  authorization bytes remain immutable witnesses, Phase 03B cannot create a
  `true_blocker`, coherent rollback resistance is not claimed, and the one-
  evolution and 16 MiB caps remain synthetic mechanism limits.

This verdict accepts the design only and does not authorize Phase 03B
implementation, synthetic execution, or any real-run action.

```text
VERDICT: AGREE
```
