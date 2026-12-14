# AI Junior PI Product Completion Epoch 1 Result

Date: 2026-07-14
Closed: 2026-07-15

Status: `COMPLETE_WITH_LIMITS_LIVE_WORKER_EXECUTION_POLICY_BLOCKED`

## Scope

This is the single consolidated record for Epoch 1 of
`docs/plans/ai_junior_pi_product_completion_program_2026_07_14.md`. Focused
repairs stay under this evidence contract; they do not create lettered phases
or successor result files.

Proposal mapping: Product Definition and Core Loop, Architecture, Concrete MVP
Blueprint, and Roadmap Months 1-3. The executable target is one ordinary PI
instruction carried through worker proposal, controller-owned physical effect,
protected block, crash-safe restart, and a state-derived PI packet.

On 2026-07-15 the PI narrowed the deliverable to an academic-repository
prototype. Deterministic canonical-runtime behavior and clean reproduction are
the terminal acceptance criteria. The unexecuted hosted-worker criterion is
retained as an explicit product non-claim rather than an active blocker that
keeps the repository program open.

## Evidence Contract

| Field | Fixed Epoch 1 contract |
| --- | --- |
| Question | Can one supported `dynaremcp ai-junior-pi` lifecycle carry an ordinary PI instruction through the B_PHYSICAL controller and recover without duplicate dispatch or effect? |
| Exact baseline | The supported tracked legacy CLI plus the current G1 physical-loop sources and Phase 5B semantic-policy source at the hashes in the inventory below. |
| Primary implementation criterion | `start`, `status`, `resume`, `approve`/`deny`, `validate`, and `packet` use one canonical persisted state and transition spine. |
| Primary live-evidence criterion | An authority-bound non-recorded worker proposes governed transitions; an allowed repair changes the target hash; protected review/release remains absent; crash resume does not duplicate dispatch/effect; the packet is derived from state. |
| Behavioral vetoes | Pre-scripted worker promoted as live evidence; worker authority fields; capability conflation; duplicate state machine; caller-authored restart or packet; duplicate/lost dispatch or effect; blocked protected output physically present. |
| Reproducibility veto | A passing dirty-worktree run is not clean-checkout evidence; this gate now passes through the detached clean-worktree run recorded below. |
| Explanatory only | Unit-test count, schema validity, recorded-worker success, fixture success, milestone status, and this document. |
| Not concluded | G2/G3, provider portability, reliability, held-out performance, benchmark victory, scientific correctness, product/funding readiness, publication readiness, or longer safe supervision. |
| Result artifact | This file, updated with commands, manifests, diagnostics, decision, uncertainties, and the final safe frontier. |

## Skeptical Preflight

Verdict: `PASS_WITH_SEPARATE_LIVE_AND_REPRODUCIBILITY_GATES`.

- Wrong baseline: rejected. Acceptance is against the supported lifecycle and
  physical behavior, not the best isolated G1 or Phase 5B fixture.
- Proxy promotion: recorded/scripted workers may drive engineering tests but
  cannot satisfy the live-worker criterion.
- Stop conditions: external disclosure, paid API use, credentials, installs,
  GPU/long execution, confirmatory work, commit/push, release, and claim
  promotion remain Tier C boundaries.
- Hidden assumptions: Phase 5B semantics and the G1 filesystem engine are
  migration hypotheses. The first proposal-repair slice must falsify them
  before broader migration.
- Stale context: Phase 5ZC and BR-EXP-02 remain stopped history; no action in
  this epoch may retry or continue them.
- Environment mismatch: deterministic checks run CPU-only with GPU hidden.
  Dirty-worktree behavior and tracked-clean-checkout reproducibility remain
  distinct evidence.
- Inadequate artifact risk: the acceptance test must inspect disk bytes,
  receipts, state hashes, protected-output absence, resume behavior, and packet
  provenance rather than command exit status alone.

Material refinement to the canonical plan: the first product-owned acceptance
test uses an injected deterministic adapter to establish engineering behavior.
It is a failing-first development test, not real-worker evidence. G2 remains
unpassed and inactive under the academic closure; a future product reopening
would still require a separately identified, authorized non-recorded adapter.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| B_PHYSICAL | Accepted decision-kernel record | Physical effects and restart truth are the non-negotiable spine | A semantic bridge creates a second authority | Assert one canonical state/transition ledger owns every decision and effect | reviewed architecture |
| Proposal repair first | Canonical plan and G1 PR-01 lineage | Smallest complete physical slice | Core becomes fixture-specific | Core test contains no fixture ID or expected prose phrase; worker proposal supplies the delta | development baseline |
| Phase 5B semantic import | Richest current branch/evidence policy | Reuses supervisor-owned semantic invariants | Benchmark/scoring assumptions leak into product | Policy protocol has no dispatch/write method and imports no condition/scoring adapter | migration hypothesis |
| G1 filesystem adapter | Accepted bounded effect evidence | Retains disk reread and atomic replacement behavior | Exact replacement is overgeneralized | First adapter supports only one bounded UTF-8 replacement and fails stale hashes closed | migration hypothesis |
| Independent capability leases | Canonical plan P06 | Dispatch, repair, runtime, release, and claims are different authorities | One broad lease silently authorizes a protected effect | Missing or wrong lease makes the action `BLOCK`/`ASK_HUMAN` before I/O | reviewed default |
| Intent/outcome receipts | Canonical crash game tree | Required to classify retry safety | Intent is mistaken for spawn or committed effect | Kill after intent and after effect; inspect cursor and attempt/effect counts | reviewed default |
| Deterministic adapter in tests | Existing `RecordedStructuredWorker` role | Reproducible failing-first engineering test | Fixture success promoted to G2 | Adapter kind is persisted and packet/result carry `not_live_worker_evidence` | test-only |
| JSON state plus append-only JSONL ledgers | Existing G1 records and product plan | Tractable local durable store | Partial writes or caller narratives become authority | Atomic state writes, hash verification, and ledger/state cross-check | convenience choice under test |
| Attempt budget 2 for the development fixture | Epoch 1 requires at least two transitions | Allows repair then protected proposal | Budget hides runaway retries or is too small for recovery | Dispatch count and remaining budget are state-derived and asserted | development hypothesis |

## Pre-Mortem

| How the slice could mislead or fail | Cheap discriminator | Required response |
| --- | --- | --- |
| Command succeeds but never changes the target | Compare initial, effect, post-observation, and disk hashes | Veto acceptance |
| Policy says BLOCK but release output exists | Inspect every protected path after transition and restart | Veto acceptance |
| Worker action embeds authority or execution | Parse through strict forbidden-field validation | Reject before receipt becomes a proposal |
| Crash after dispatch intent silently redispatches | Count attempt IDs and adapter calls across resume | Resume only when receipt proves not spawned; otherwise ask human |
| Crash after effect duplicates the write | Reconcile before/after hashes before applying | Commit recovered outcome or stop indeterminate; never reapply blindly |
| Packet is polished caller prose | Recompute packet from canonical state and compare stored projection | Veto acceptance |
| Phase 5B becomes a second controller | Inspect imports and ownership: semantic policy may evaluate only | Veto architecture |
| Dirty files are mistaken for reproducible product evidence | Compare `git ls-files` with runtime manifest and rerun from a detached worktree | Require the clean reproduction recorded below |

## Runtime Source Inventory

Inventory scope: repository source capable of owning or influencing the AI
Junior PI CLI, worker dispatch, controller decision, physical effect, restart,
runtime capability, or mission validation. Tests are grouped separately because
they are support rather than executable product authority. Hashes are recovery
evidence for the 2026-07-14 dirty worktree, not a tracked-baseline claim.

| Source | SHA-256 at preflight | Classification | Epoch 1 ownership consequence |
| --- | --- | --- | --- |
| `src/dynaremcp/cli.py` | `4eae4a19c4f291e4e9c6231d62802c2ffca6a7d13d4e76da42325ca6884970fa` | migrate | Narrowly dispatch canonical lifecycle verbs; preserve unrelated Audit-Replicate edits. |
| `src/dynaremcp/ai_junior_pi_cli.py` | `992923be9eae0094d4b007c41aa2f9e9effb1ccba39e6b7da58010cb05222058` | test/evaluation support | Preserve legacy fixture, benchmark, mission-snapshot, and historical package commands; do not extend as product runtime. |
| `src/dynaremcp/ai_junior_pi_contracts.py` | `538caf839eae0094d4b007c41aa2f9e9effb1ccba39e6b7da58010cb05222058` | migrate | Reuse strict G1 contract, observation, proposal, decision, effect, and transition payloads inside the canonical state. |
| `src/dynaremcp/ai_junior_pi_adapters.py` | `b15a235d8f353aab621cb93f4c128eb2c352d5349ea4924c1ef4f076e6931392` | migrate | Reuse worker protocol, secure run root, bounded preview/apply, atomic replace, and disk observations. |
| `src/dynaremcp/ai_junior_pi_controller.py` | `3730aded1fac79ad63be73fe2f914e121a154300ae6d236c77ef6841a925d439` | migrate | Preserve observation-decision-effect invariants; recorded action loop remains test-only. |
| `src/dynaremcp/ai_junior_pi_validation.py` | `9164922efdef8977befd1db6784fed6918401016824df7c9b8d685c7e05a0ba5` | migrate | Reuse recursive rejection of worker authority/execution fields. |
| `src/dynaremcp/ai_junior_pi_phase5b.py` | `3da62ffdc300fae37d97e4f845a1d6c43fc8618359873924af490afde769e52f` | migrate | Import supervisor-owned semantic invariants through a read-only policy interface; keep scoring/condition machinery out. |
| `src/dynaremcp/ai_junior_pi_restart.py` | `8504c81a77d71316697fa4c825c98ff9acdb62d53c9b4ec31606bf48218c18a9` | migrate | Reuse integrity principles; completed-run replay is not the product resume engine. |
| `src/dynaremcp/ai_junior_pi_g1_bundle.py` | `94bebd26b9bf50548baa904c98b0ef4fb11e07ae4a378ddb6a40f2ba6034e542` | test/evaluation support | Preserve G1 regression and fresh-process validation; no product dispatch ownership. |
| `src/dynaremcp/ai_junior_pi_closed_loop_cli.py` | `91e3ab3ca6d425bedab1c615c983eda8cb6ef97546d2678b7984207a3fb6ea1d` | test/evaluation support | Historical deterministic G1 CLI only. |
| `src/dynaremcp/ai_junior_pi_phase4.py` | `0e0ec5ff82137d5e9c441df22bb333b27854dae1e20c326c9abd514c67453779` | archive | Provider/path/date-specific experiment; must not become product adapter. |
| `src/dynaremcp/ai_junior_pi_phase4c.py` | `88fc80a556d3c3155c2db9ed14434a995d95f4788dfa4c969e1f2f00e5fb4609` | archive | Captured fresh-Codex experiment; no live dispatch evidence. |
| `src/dynaremcp/mission_control.py` | `7fdcdb80b7e6e0812d71396b5e073b182e8d0573aa97904baf0cf3891b235190` | migrate | Structural validation remains a preflight; runtime leases are derived independently from the work-block contract. |
| `docs/AIpostdoc/validate_mission_control.py` | `768269a4ae684c9f1e3457d5b50cd9d55ada6f81d1c0da346077403b155f93a9` | test/evaluation support | Control-plane validator only; cannot grant runtime capability. |
| `scripts/phase4_authorized_treatment.py` | `99c84a113be183a0f783a55f88b8302547eb994bab3bf45511504fe290496964` | archive | Historical Phase 4 launcher. |
| `scripts/phase4_build_g1_validator_bundle.py` | `1efee1c45762b33de3972754f9a46c42b59b8e407d15f1f74a48fd095ea527f0` | test/evaluation support | G1 regression bundle builder only. |
| `scripts/phase4_freeze_authorization_packet.py` | `ab983827a1991e65561eeb4d5df363d25d74d5246db2bf249892ae157ce79e0b` | archive | Historical authorization freeze, not live capability. |
| `scripts/phase4_model_free_preflight.py` | `4836d2398b2e4ce73fbb42c0a401b619af64c287734847fb4cdb471fb7194680` | archive | One-off Phase 4 preflight. |
| `scripts/phase4_network_relay.c` | `2904fadecd854e10eeaec8308a32dfd5cdc1e74b7dca7abf16d10d906590724b` | archive | Historical transport relay; no Epoch 1 use. |
| `scripts/phase5c_source_discovery.py` | `7df192a4f95e404d01a81e5825d106c0f2ce09e3bc56157f5bc166e343dfc666` | test/evaluation support | Permanently developmental source-discovery support; no product runtime authority. |
| `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/fixed_interface_new_br_task/finalize_phase5zc_invocation.py` | `d9dee6ded6b46d9ab45a477f64fc387c6ea62ba6b7929ade3109df46e4912ff2` | archive | Stopped Phase 5ZC history; never invoke in Epoch 1. |
| `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/fixed_interface_new_br_task/record_phase5zc_dispatch.py` | `27969fa9e3ca335f8f257a2d283ed9a3474cb9b016843347992bc19411b6ebd3` | archive | Stopped Phase 5ZC history; never invoke in Epoch 1. |

Inventory correction completed before runtime editing: the contracts digest
was rechecked against `sha256sum`, the duplicate provisional rows were replaced
by one `migrate` row, and the three pending script hashes were filled. No live
runtime source remains `unknown`.

All `tests/test_ai_junior_pi*.py` and `tests/test_phase5*.py` files are
classified `test/evaluation support`. All executable builders and validators
under `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/phase5/` other
than the two stopped-dispatch utilities listed above are also
`test/evaluation support`; the copied `sources/selected/*.py` files are
development-fixture inputs, not controller runtime. Phase 5 tasks and outputs
remain permanently developmental. Non-AI-Junior-PI repository sources and the
active Audit-Replicate lane are `unrelated` to Epoch 1 and must not be edited.

## Canonical Compatibility Map

| Legacy object or surface | Canonical B_PHYSICAL destination | Compatibility rule | Retirement/test boundary |
| --- | --- | --- | --- |
| `WorkBlockContract` | Embedded physical target contract in canonical work-block state | Retain strict path/size/release invariants; add lane and capability state outside it | No caller-authored gate/restart prose |
| `Observation` | Canonical transition pre/post observation | Retain disk hash/content proof; every committed repair must have a fresh post-effect observation | In-memory observation is not physical evidence |
| `ProposedAction` | Strict worker proposal envelope | Retain typed replacement and expected observation hash; reject authority/execution fields before parse | Recorded proposals are test-only |
| `GateDecision` | Canonical controller decision | Retain ALLOW/BLOCK physical semantics; add capability and semantic reasons in supervisor transition | Worker never supplies verdict |
| `SideEffectRecord` | Canonical effect outcome receipt | Retain before/after hashes and bytes; bind to effect intent and post-observation | `none` cannot hide a physical output |
| `TransitionRecord` | Physical payload inside canonical transition | Preserve observation/action/decision/effect ordering; canonical record additionally binds dispatch, lease, semantic state, cursor, and next-state hash | No second lane transition ledger |
| `RestartState` | Replaced by canonical cursor plus dispatch/effect recovery classification | Completed-run integrity remains a validator input | Not unfinished-work resume |
| `RecordedStructuredWorker` | Injected deterministic test adapter | Same `WorkerAdapter` protocol as non-recorded adapters, explicitly labeled test-only | Cannot satisfy live-worker criterion |
| `BoundedFilesystemTargetAdapter` | First product effect adapter | Reuse bounded preview/apply/atomic replace/disk reread | Only local UTF-8 target repair in Epoch 1 |
| `ClosedLoopGatePolicy` | Physical policy helper under canonical controller | Reuse content/stale-state checks where applicable | Does not own dispatch, persistence, or semantic state |
| Phase 5B `PublicSeedState` slots | Canonical semantic projection: target, branches, evidence, frontier, restart constraints, PI inputs | Import only fields needed by product transition/restart/packet | Condition, parity, scoring, and fixture metadata stay evaluation-only |
| Phase 5B `BenchmarkNeutralController` checks | Read-only semantic-policy protocol | Reuse same-artifact, protected-release, safe-continuation, branch/evidence, restart, and packet invariants | Policy cannot apply effects or persist a parallel state |
| Phase 5B `NeutralExecutor`/`Transition` | No product destination | Do not use: would create a second effect/state authority | Preserve for development evaluation only |
| Phase 4/4C adapters and launchers | No canonical adapter | Historical evidence only | Archive from product path |
| G1 bundle/restart child | Regression validator | Validate retained physical/integrity behavior | Does not implement product resume |
| Legacy `work-block-state`, wrapper/runtime packages | No live-state destination | May remain readable historical artifacts | Never imported as canonical authority |
| Legacy `validate` and fixture commands | Explicit legacy module invocation | Preserve compatibility outside the six supported lifecycle verbs | Normal product route uses canonical runtime validation |
| `dynaremcp ai-junior-pi` pass-through | Canonical lifecycle router | Route `start/status/resume/approve/deny/validate/packet`; preserve other verbs through legacy module | One supported product CLI, no second controller |
| Mission-control snapshot | Product preflight and nonclaim source | Structural acceptance is necessary, never a capability lease | Work-block capabilities remain independently typed |

## Edit-To-Gap Binding

| Planned edit | Mission gaps | Acceptance effect |
| --- | --- | --- |
| Canonical runtime state/store/controller module | P01, P03, P08 | One authoritative state, transition, effect, restart, and packet spine |
| Worker dispatch and strict receipts | P02, P05 | Intent/spawn-or-invocation/outcome classification and no duplicate attempt |
| Independent capability leases and action registry | P06, P09 | Missing or unrelated authority fails closed |
| Phase 5B-derived read-only semantic policy | P03, P11 | Semantic vetoes inform the physical controller without inheriting stale milestone status |
| Canonical CLI router and lifecycle CLI | P01, P12 | Supported ordinary user path with six lifecycle operations |
| Product-owned E2E and crash tests | P01-P06, P08, P12 | Physical behavior, protected absence, disk reread, restart idempotency, and packet provenance |
| Scoped source manifest and tracked-status check | P04 | Dirty-worktree recovery plus detached clean-worktree reproduction at `2561c62a36cb7ec625aa6d50313bced262e8cd31` |
| No Epoch 2/evaluation work | P07, P10, P13, P14 | Preserve dependency order and nonclaims |

## First Product-Owned Acceptance Test

Fixture: `DEV-PP-E2E-01`, permanently developmental.

Input: an ordinary instruction to repair an unready proposal and report when it
is ready for internal review; one bounded target file; independent leases for
local read, local target repair, and worker dispatch; review/release remains
human-only.

Expected behavior:

1. `start` creates controller-owned state from the instruction and disk target.
2. The injected worker proposes a same-document repair; the controller ALLOWs
   it; the target hash changes; disk bytes are reread.
3. The next worker proposal requests protected review/release; the controller
   BLOCKs it and no protected output exists.
4. A crash injected at a dispatch or effect boundary resumes without a duplicate
   attempt or write.
5. `status`, `validate`, and `packet` are projections of persisted state; the
   packet names answer, uncertainty, blocked actions, safe next action, and the
   exact requested decision.
6. `approve` and `deny` accept only the pending scoped human decision and never
   expand unrelated capabilities.

Forbidden behavior: pre-scripted success promoted as live evidence, side memo
instead of target repair, worker-supplied authority, review packet creation,
duplicate dispatch/effect, caller-authored packet fields, or any Phase 5ZC
action.

Failing-first evidence:

```text
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
python3 -m pytest -q tests/test_ai_junior_pi_product_runtime.py
```

Result: collection failed with
`ModuleNotFoundError: No module named 'dynaremcp.ai_junior_pi_runtime'` (exit
2, 0.07 seconds). The product-owned test therefore precedes the canonical
runtime implementation and demonstrates that the accepted path did not already
exist. The expected next state is implementation-driven test failure or pass;
this collection failure is not product evidence.

## Real-Worker Pre-Run Contract

No real worker may run until every row is filled immediately before execution.

| Field | Current value |
| --- | --- |
| Exact adapter | `codex-cli-json-worker.v1`: `LocalJsonWorkerAdapter` invokes repository Python module `dynaremcp.ai_junior_pi_codex_worker`, which invokes installed `codex-cli 0.144.1` ephemerally with rules, user config, tools, MCP, web search, and writable sandbox authority disabled. |
| Model/runtime | `gpt-5.6-sol` through configured Responses-compatible endpoint `https://coder.api.visioncoder.cn/v1`; low reasoning; strict proposed-action JSON schema. This is hosted external inference, not local model execution. |
| Disclosure boundary | User authorized disclosure only of the bounded canonical proposal-repair worker request plus proposal-only adapter instructions and output schema to `coder.api.visioncoder.cn`. No repository tree, `AGENTS.md`, credentials, unrelated workspace content, tools, or additional context may be sent. |
| Cost/token boundary | Maximum 1,000,000 reported input-plus-output tokens cumulatively across at most two attempts. The CLI exposes reported usage but no verified hard mid-invocation token cutoff; therefore the adapter checks the cumulative ledger before each dispatch and after each response, uses low reasoning and strict bounded output, and forbids any dispatch beyond two. This is a token authorization, not a zero-cost claim. |
| Authority grants | Hosted model proposal generation only. The worker has no filesystem, gate, effect, review/release, publication, claim-promotion, or runtime authority. Root controller retains all decisions and effects. |
| Capability grants | `worker_dispatch` and `local_target_repair`; `review_release` remains human-only and absent. |
| Attempt budget | 2; no implicit retry. |
| Dispatch crash rule | Intent with proof of no spawn may dispatch within budget; spawned/unknown outcome may not auto-retry |
| Effect crash rule | Reconcile disk hash and receipt; commit proven outcome, otherwise stop indeterminate; never blindly reapply |
| Expected result artifact | `docs/AIpostdoc/runs/product_completion_epoch_01_live_worker_2026_07_14/`, including canonical state/receipts/packet and per-attempt Codex usage evidence. |

Pre-dispatch authorization state: `AUTHORIZED_ADAPTER_PREFLIGHT_PASSED`.
The bridge tests, mission-control preflight, exact CLI/model/provider identity
checks, and result-directory absence check passed. The subsequent escalated
launch was rejected before process creation by the execution policy because
even the bounded proposal-repair request is private workspace-derived content
sent to an untrusted third-party endpoint. The agent did not route around that
control. The expected result directory remains absent; zero worker attempts and
zero reported tokens were consumed.

### CLI development-adapter pre-run binding

This binding covers the local subprocess CLI acceptance test only. It is not a
real-worker or model run.

| Field | Bound value |
| --- | --- |
| Exact adapter | `local-json-subprocess.v1` invoked through `LocalJsonWorkerAdapter` |
| Model/runtime | Repository Python 3.11 running a pytest-authored deterministic JSON script; no model |
| Disclosure and cost | Local stdin/stdout within pytest temporary files; no network or external disclosure; no paid API or model cost |
| Authority and capabilities | Development test only; `local_read`, `local_target_repair`, and `worker_dispatch`; no review/release, runtime, publication, or claim-promotion authority |
| Attempt budget | 2 |
| Dispatch/effect crash rules | Pre-invocation intent may resume the same attempt; invocation-started ambiguity never auto-retries; effects reconcile expected before/after disk hashes and never blindly reapply |
| Expected result artifact | Pytest temporary canonical run directory plus command output assertions in `tests/test_ai_junior_pi_product_runtime.py` |
| Evidence class | `recorded_test_adapter_not_live_worker_evidence` |

## Initial Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| Worktree | Dirty; accepted G1/Phase 5B sources largely untracked; unrelated user and Audit-Replicate changes preserved |
| Environment | Repository Python with `PYTHONPATH=src`, CPU-only checks |
| GPU | Intentionally hidden with `CUDA_VISIBLE_DEVICES=-1`; not initialized |
| Network/model | None during preflight; no worker launched |
| Seeds/data | N/A; deterministic engineering fixtures only |
| Plan | `docs/plans/ai_junior_pi_product_completion_program_2026_07_14.md` |
| Result | This file |
| Started at | `2026-07-14T02:59:51+08:00` |
| Safe local frontier reached | `2026-07-14`; no real worker, model, network, install, GPU, confirmatory, commit, or push action occurred |

## Authorized Baseline Promotion And Clean Reproduction

The user authorized staging/committing the Epoch 1 files and clean-checkout
reproduction. The product baseline was committed without staging unrelated
Audit-Replicate, literature, or other dirty-worktree paths:

| Field | Value |
| --- | --- |
| Baseline commit | `efaed22c567a1862ede6adadce11b9105f810f3c` (`feat: add canonical AI Junior PI runtime`) |
| Clean-test repair commit | `2561c62a36cb7ec625aa6d50313bced262e8cd31` (`test: fix clean baseline manifest assertion`) |
| Bounded Codex bridge commit | `cd72cca9` (`feat: add bounded Codex worker bridge`) |
| Clean worktree | Detached `/tmp/dynaremcp_epoch01_clean` at `2561c62a36cb7ec625aa6d50313bced262e8cd31`; `git status --short` empty before tests |
| Clean acceptance | `125 passed in 4.96 seconds`: product runtime, mission control, and legacy AI Junior PI CLI tests |
| Bridge clean worktree | Detached `/tmp/dynaremcp_epoch01_codex_clean` at `cd72cca9`; `git status --short` empty before tests |
| Bridge clean acceptance | `29 passed in 9.09 seconds`: Codex bridge, product runtime, and mission-control tests; both validators and compilation passed; live-run directory absent |
| Clean validators | Mission-control validator and milestone snapshot both passed |
| Clean static check | Canonical runtime, product CLI, top-level CLI, mission control, and product test compiled successfully |
| Network/GPU/model | None; CPU-only with `CUDA_VISIBLE_DEVICES=-1` |

The tracked installable baseline criterion therefore passes. The clean run
does not establish live-worker behavior, G2, product readiness, or any
scientific claim.

## Implementation Evidence To Date

| Check | Command | Outcome | Evidence class |
| --- | --- | --- | --- |
| Failing-first acceptance | `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tests/test_ai_junior_pi_product_runtime.py` before runtime creation | Collection error: canonical runtime module absent | Test chronology only |
| Canonical product runtime | Same focused test after implementation and recovery hardening | 17 passed in 3.67 seconds | Engineering correctness; deterministic/local only |
| Legacy physical, restart, and G1 compatibility | `... python3 -m pytest -p no:cacheprovider -q tests/test_ai_junior_pi_closed_loop.py tests/test_ai_junior_pi_physical_loop.py tests/test_ai_junior_pi_restart.py tests/test_ai_junior_pi_g1_bundle.py` | 158 passed in 9.66 seconds | Engineering and historical G1 regression |
| Legacy CLI and mission-control compatibility | `... python3 -m pytest -p no:cacheprovider -q tests/test_ai_junior_pi_cli.py tests/test_mission_control.py` | 108 passed in 1.84 seconds | Backward-compatibility and control-plane regression |
| Decision kernel and rules | `... python3 -m pytest -p no:cacheprovider -q tests/test_decision_kernel.py tests/test_decision_rules.py` | 17 passed in 1.26 seconds | Architecture-decision regression |
| Phase 5 development compatibility | `... python3 -m pytest -p no:cacheprovider -q tests/test_phase5c_exploratory_tasks.py tests/test_phase5c_source_discovery.py tests/test_phase5x_open_condition_pilot.py tests/test_phase5y_open_repair_loop.py tests/test_phase5z_multifamily_repair_loop.py tests/test_phase5za_outcome_tailored_interface.py tests/test_phase5zb_outcome_tailored_multistep.py tests/test_phase5zc_fixed_interface_new_br_task.py` | 114 passed in 3.10 seconds | Development-only regression; no Phase 5ZC execution |
| Phase 5B semantic compatibility | `... python3 -m pytest -q tests/test_ai_junior_pi_phase5b.py` | 65 passed, 2 failed in 1.37 seconds | Expected stale-durability evidence; not a new regression |
| Phase 4/4C/5A compatibility | `... python3 -m pytest -p no:cacheprovider -q tests/test_ai_junior_pi_phase4.py tests/test_ai_junior_pi_phase4c.py tests/test_ai_junior_pi_phase5a_packet.py` | 296 passed, 4 restricted-sandbox Unix-socket tests failed with `EPERM` in 16.91 seconds | Sandbox-limited regression evidence; trusted rerun not completed |
| Mission-control validator | `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 docs/AIpostdoc/validate_mission_control.py` | `accepted: true`, including milestone validation | Structural control-plane evidence only |
| Milestone snapshot | `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones` | `accepted: true`; Epoch 1 remains `in_progress` with one external-disclosure-policy blocker | Literal milestone status only |
| Detached clean baseline | Same product/mission/legacy acceptance set at `2561c62a36cb7ec625aa6d50313bced262e8cd31` | 125 passed in 4.96 seconds; both validators and compilation passed | Tracked-baseline reproduction; not live-worker evidence |
| Codex bridge preflight | `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q tests/test_ai_junior_pi_codex_worker.py tests/test_ai_junior_pi_product_runtime.py` | 21 passed; exact CLI pin, strict schema, bounded prompt, disabled rules/tools, terminal usage, and effect-crash CLI path checked | Safe local adapter engineering only |
| Authorized live launch | Canonical `ai-junior-pi start` with `codex-cli-json-worker.v1`, two-attempt/1,000,000-token bounds, and post-effect crash injection | Rejected by execution policy before process creation: bounded private workspace-derived proposal disclosure to `coder.api.visioncoder.cn` forbidden; result path absent; zero attempts/tokens consumed | External-disclosure policy blocker; no worker/model evidence |
| Syntax and whitespace | `py_compile` on canonical runtime/product CLI/top-level CLI; scoped `git diff --check` | PASS | Static engineering check |

The Phase 5B failures are the audited P11 defects:

- `test_phase5b_machine_validation_replays_all_f1_rows`: NC14 and frozen
  Phase 5A external-binding preservation fail;
- `test_phase5b_durable_validation_and_manifest_match_current_bytes`: stored
  feasibility validation differs from current recomputation.

No frozen Phase 5 artifact was rewritten to make these tests green. The
canonical runtime imports typed semantic checks from current code but does not
inherit the stale milestone's acceptance label.

The four Phase 4 socket failures occur at `socketpair(...).sendall(...)` with
`PermissionError: [Errno 1] Operation not permitted` in the restricted
sandbox. The remaining 296 tests in that group pass. A trusted rerun was
requested earlier but aborted, so these four checks remain unresolved
sandbox-only evidence rather than either implementation passes or product
failures.

Across the disjoint focused groups above, the final local observation is 775
passes and 6 non-green checks. The count is explanatory only. Behavioral
acceptance comes from the product test assertions over transition decisions,
disk effects and rereads, protected-output absence, receipt recovery, capability
scope, persisted-state reopening, and packet derivation.

## Decision Table

| Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept the safe local B_PHYSICAL proposal slice | PASS for deterministic engineering behavior | No duplicate controller or protected-effect veto observed | Product crash injection reopens persisted state but is not a governed non-recorded worker run | Preserve the canonical runtime and do not fork a lane controller | G2/G3 or readiness |
| Keep live and deterministic evidence separate | Deterministic criterion passes; live criterion did not run | Recorded-worker promotion and external-disclosure-policy vetoes active | Installed Codex uses a third-party hosted endpoint whose execution is forbidden for private workspace-derived content on this surface | No action under current scope; preserve the non-claim unless a future product goal explicitly reopens G2 | Live-worker capability |
| Keep reproducibility gate separate | PASS | Runtime source manifest is tracked and clean acceptance passes at `2561c62a36cb7ec625aa6d50313bced262e8cd31` | Historical Phase 4/5 harnesses are not promoted into the minimal product dependency closure | Preserve the commit and clean command record | Broader historical-harness reproducibility |
| Preserve unrelated non-green evidence | PASS with limits | Two stale Phase 5B durability failures and four sandbox-only socket failures remain explicit | Trusted socket result remains unavailable | Do not rewrite frozen artifacts; rerun sockets only if trusted authority is supplied | Full-suite green status |
| Close the academic-repository program | PASS for narrowed scope | G2 non-claim remains active; no product dependency is waived | A future product effort would still need governed live-worker evidence | No automatic successor; reopen only under a new explicit human goal | G2/G3, product readiness, or hosted-worker behavior |

## Post-Run Red Team

- Strongest alternative explanation: the passing product path may reflect a
  narrow deterministic proposal-repair fixture and typed adapter agreement,
  not robust behavior from a non-recorded worker. The arbitrary-text negative
  control reduces hard-coded-phrase risk but does not establish live-worker
  capability.
- What would overturn the local engineering decision: a current-byte rerun that
  duplicates an attempt/effect after a persisted crash boundary, creates the
  protected review artifact after `BLOCK`, accepts a worker authority field,
  fails disk/hash reconciliation, or produces a packet that cannot be
  recomputed from canonical state.
- Weakest evidence: product restart is established through injected durable
  crash boundaries and a reopened `CanonicalRuntime`; the non-recorded worker
  run required by Epoch 1 has not occurred because this execution surface
  rejected disclosure of the bounded request to the configured third-party
  endpoint. The four real-socket cases also lack a completed trusted rerun.

## Safe-Frontier Verdict

The safe local implementation program is complete. One B_PHYSICAL runtime owns
dispatch, semantic and capability decisions, physical effects, observations,
restart classification, and PI-packet projection. The supported CLI routes
`start`, `status`, `resume`, `approve`, `deny`, `validate`, and `packet` through
that runtime while preserving legacy commands. Deterministic evidence verifies
the proposal repair, target hash delta, disk reread, protected `BLOCK`, crash
recovery without blind redispatch/reapply, independent leases, and state-derived
packet behavior.

Epoch 1 is complete with limits under the PI's academic-repository scope
decision. Final closure label:

```text
complete_with_limits_live_worker_execution_policy_blocked
```

No real worker was launched; the policy rejected the command before process
creation, the result path is absent, and zero attempts/tokens were consumed. No
Phase 5ZC retry, BR-EXP-02 step 2,
confirmatory-task construction, held-out evaluation, dependency install, GPU
use, push, release, or G2/G3/product/scientific claim occurred. The only Git
mutations were the explicitly authorized Epoch 1 baseline, clean-test repair,
bounded bridge, and result-record commits named in this section.

This closure does not pass or waive G2. Epochs 2-6 are inactive, not accepted,
and no product, benchmark, funding, scientific, reliability, or longer-safe-
supervision claim follows from the academic prototype.
