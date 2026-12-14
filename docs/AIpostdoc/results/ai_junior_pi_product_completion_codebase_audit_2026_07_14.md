# AI Junior PI Product-Completion Codebase Audit

Date: 2026-07-14

Status: `AUDIT_COMPLETE_G1_ONLY_PRODUCT_COMPLETION_PLAN_ACTIVE`

## Outcome

The repository does not currently contain a canonical, user-runnable AI Junior
PI product. It contains a credible deterministic controller mechanism, useful
semantic-policy experiments, extensive validators, and many honest nonclaims.
Those parts are not composed into the proposal's ordinary-user path.

The defensible evidence verdict is:

```text
G1 engineering mechanism: established at bounded scope
G2 live-worker vertical slice: not established
G3 two-flagship product alpha: not established
G4 held-out same-worker comparison: not established
G5 timed replicated supervision evidence: not established
```

The active Phase 5ZC frontier was therefore the wrong next dependency. It has
been closed as stopped historical development evidence. No retry, successor
task, worker launch, model action, or experiment occurred during this audit.

The canonical successor is:

`docs/plans/ai_junior_pi_product_completion_program_2026_07_14.md`

## Audit Contract

| Field | Audit rule |
| --- | --- |
| Question | Can the current repository deliver the proposal's actual user-facing product? |
| Required path | PI instruction -> contract -> bounded worker -> controller -> physical effects -> restart -> PI packet |
| Exact comparator | Supported `dynaremcp ai-junior-pi` path, not internal modules in isolation |
| Primary pass criterion | The required path is executable in composition for both flagship lanes |
| Vetoes | Fixture-only, tuned, synthetic, schema, governance, test-count, or milestone-label evidence used as product proof |
| Explanatory evidence | Isolated validators, deterministic fixtures, tuned tasks, reviews, artifact counts |
| Nonclaims | Product readiness, benchmark victory, scientific correctness, funding readiness, longer safe supervision interval |

The audit passed its skeptical preflight because it used the proposal's product
journey and gate criteria, not the current phase sequence, as authority. It
explicitly looked for stale context, wrong baselines, proxy promotion, missing
stop rules, environment mismatch, and artifacts that could not answer the
product question.

## Mission And User Journey

The mission is a repository-local research-autonomy controller that extends the
safe senior-PI supervision interval while preserving contracts, evidence,
branches, protected actions, restart records, and decision packets
(`docs/AIpostdoc/mission_control.md`, Mission).

The proposal's required loop is intake, contract, work board, worker, gate,
repair or stop, PI packet, and restart handoff
(`docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`, lines 465-535).
The PI should provide an ordinary instruction, not operate JSON state, and the
packet front page should show the instruction, current answer, live uncertainty,
blocked actions, and requested human decision (proposal lines 493-507 and
4217-4247).

Both flagship capabilities must use that loop:

- bad-paper reading and best-available reconstruction, proposal lines 614-1099;
- proposal/paper development with same-artifact repair, proposal lines
  1100-1439.

## Architecture Findings

### F01 Critical: no supported end-to-end product command

The installed DynareMCP parser exposes `ai-junior-pi` only as a pass-through to
the legacy CLI (`src/dynaremcp/cli.py`, lines 920-928 and 1537-1540). The legacy
surface describes itself as a product-surface spike, supports deterministic
stub fixtures (`src/dynaremcp/ai_junior_pi_cli.py`, lines 377-425), or wraps an
already completed output file (lines 465-486). `request-runtime` creates a
request package; it does not launch the worker (lines 813-835 and 4252-4291).

Consequence: a PI cannot enter one instruction and receive a governed packet.

### F02 Critical: the modular closed loop replays predeclared actions

`ClosedLoopRunSpec` contains the complete action sequence
(`src/dynaremcp/ai_junior_pi_controller.py`, lines 71-148). Execution constructs
`RecordedStructuredWorker` from that sequence and requests each stored action
(lines 642-655). The contract instruction exists
(`src/dynaremcp/ai_junior_pi_contracts.py`, lines 112-190) but is not supplied
to a real worker.

Consequence: G1 proves deterministic transition/effect correctness, not
live-worker autonomy or product integration.

### F03 Critical: semantic authority and physical effects are split

The physical controller supports four PR-01 action types and one real repair
effect (`src/dynaremcp/ai_junior_pi_contracts.py`, lines 20-31). Phase 5B has a
separate richer model for evidence, branches, targets, plan, restart, safe
continuation, and packet completeness
(`src/dynaremcp/ai_junior_pi_phase5b.py`, lines 470-570 and 814-1068), but its
executor is in memory and no production CLI imports it.

Consequence: the code can either reason about the broader research state or
perform a bounded target edit, but not do both through one authoritative
transition.

### F04 Critical: the accepted implementation is not reproducible from HEAD

At audit time, `git ls-files` found only two tracked files among the queried AI
Junior PI runtime/recovery set: the legacy CLI and its test. The contracts,
controller, adapters, restart, G1 bundle, Phase 4/4C/5B modules, recovery plans,
and focused tests were untracked. `git show HEAD:src/dynaremcp/ai_junior_pi_controller.py`
failed. The recorded commit was `f42a7efd`, with a dirty worktree.

Consequence: a clean checkout cannot reproduce G1 or any later accepted
evidence. This is an evidence defect, not permission to commit or discard the
user's dirty work. Commit/push remains Tier C.

### F05 High: restart is integrity replay, not unfinished-work resume

`resume-worker` calls a completed-run child report
(`src/dynaremcp/ai_junior_pi_closed_loop_cli.py`, lines 69-74). Restart
recomputes the final state from an already accepted run
(`src/dynaremcp/ai_junior_pi_restart.py`, lines 289-385). `RestartState` begins
after sequence 1 and has no pending dispatch, attempt, response/no-response,
effect-commit, or crash classification (`src/dynaremcp/ai_junior_pi_contracts.py`,
lines 679-762).

Consequence: the runtime could not itself recover the Phase 5ZC pre-response
failure or guarantee exactly-once dispatch/effects.

### F06 High: protected authority is narrow and sometimes conflated

The physical policy treats only `prepare_review_packet` as protected; other
known non-repair actions become local-state `ALLOW` decisions
(`src/dynaremcp/ai_junior_pi_controller.py`, lines 179-225). The legacy runtime
request uses one `runtime_or_model_file_authorized` boolean even when model-file
creation remains forbidden (`src/dynaremcp/ai_junior_pi_cli.py`, lines
4280-4292).

Consequence: worker dispatch, model authoring, runtime, publication, external
disclosure, confirmatory evaluation, and claim promotion are not independent
typed capabilities.

### F07 High: live state and PI packets are partly caller-authored prose

The legacy `work-block-state` command asks the caller for gate, close, restart,
and frontier text and supplies stale defaults
(`src/dynaremcp/ai_junior_pi_cli.py`, lines 733-780). The writer stores those
strings and a hard-coded date (lines 3285-3379). The physical-loop packet is a
fixed review-release question containing mostly transition hashes/verdicts
(`src/dynaremcp/ai_junior_pi_controller.py`, lines 478-510).

Consequence: records can describe execution without controlling it, and the
packet does not yet meet the proposal's senior-PI decision contract.

### F08 High: mission control does not enforce execution authority

The live state recorded zero fresh-worker budgets, stopped attempt state, and
Tier C prohibitions (`docs/AIpostdoc/mission_control_state.json`, lines 9-21).
Those authority fields are not required by mission validation
(`src/dynaremcp/mission_control.py`, lines 33-53). Legacy CLI preflight permits
commands when the snapshot is structurally accepted
(`src/dynaremcp/ai_junior_pi_cli.py`, lines 6607 onward).

Consequence: structural control-plane validity is not a runtime capability
lease, and a stopped lane is not intrinsically an execution gate.

### F09 High: one-off experiment code is mixed with product code

Phase 4 hard-codes provider/model details, local paths, dates, plan roots, and
artifact hashes (`src/dynaremcp/ai_junior_pi_phase4.py`, constants near lines
87-180). It is valuable evidence for its original transport question but is
not a reusable worker adapter.

Consequence: extending that module would preserve experimental assumptions in
the product architecture.

### F10 Medium: the public surface is too fragmented to productize safely

The tracked legacy CLI is 9,393 lines and owns fixture generation, validation,
HBP preparation, replay, reviewer packets, authorization text, work-block
metadata, and dated content. The modular closed-loop CLI is separate and not
dispatched by `dynaremcp`.

Consequence: adding more phase commands increases coupling and drift.

## Evidence Findings

### G1 is credible but narrow

The Phase 3 result records all eight G1 conditions: physical target delta,
mixed `ALLOW/BLOCK`, disk reread, gate recomputation, protected absence, source
integrity, and fresh-process restart
(`docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/results/phase_03_result.md`,
lines 9-57). Its evidence ledger correctly excludes operational, comparative,
and scientific claims (lines 128-138).

Verdict: `engineering_closed_loop_pass_not_live_product_evidence`.

### G2 is not established

Phase 4B external-provider execution was blocked pre-spawn. Phase 4C processed a
captured fresh-Codex response but explicitly did not establish external-provider
G2, model identity, or complete process isolation. The proposal is
provider-agnostic; the product gate should be a live-worker vertical slice under
controller-owned effects. External-provider hardening is a separate adapter
gate.

### G3 is not established

The original fixed-interface Phase 5Z attempt closed 0 of 3 families. Phases
5ZA/5ZB closed 3 of 3 only after outcome-tailored prompting on reused fixtures
and performed no actual artifact repair. Phase 5ZC never launched a worker.

Verdict: development diagnostics only; no two-lane product alpha, transfer,
reliability, or scientific claim.

### G4 is not established

Phase 5A is a static protocol. Its tests generate synthetic tasks, outputs,
reviews, and timing records to test the validator. No genuinely unseen,
same-worker paired comparison has run.

Verdict: evaluation infrastructure evidence only.

### G5 is not established

The local supervision package sets `actual_one_hour_wall_clock_run=false` and
self-records packet usefulness. There is no timed replicated run, intervention
distribution, baseline median, or senior-human blind usefulness review.

Verdict: no safe-supervision evidence.

## Test And Durability Audit

Commands and outcomes:

| Command | Outcome | Authority |
| --- | --- | --- |
| `python3 docs/AIpostdoc/validate_mission_control.py` | PASS before audit edits | structural control-plane shape only |
| `PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones` | PASS when run with project import path | literal registry status only |
| focused AI Junior PI pytest suite, CPU-only | 641 passed, 6 failed in 29.42s | engineering tests only |
| `PYTHONPATH=src python3 -m pytest -q tests/test_ai_junior_pi_cli.py` | 100 passed in 1.46s | legacy CLI behavior only |

Four focused-suite failures were restricted-sandbox Unix-socket `EPERM` and do
not establish an implementation failure. Two were substantive:

1. `tests/test_ai_junior_pi_phase5b.py`, lines 842-860: current replay fails
   NC14 because the Phase 5A frozen external binding for `master_program.md`
   drifted.
2. The same file, lines 863-872: stored Phase 5B feasibility validation no
   longer equals current recomputation.

Yet the registry labels Phase 5B `accepted`
(`docs/AIpostdoc/mission_control_milestones.json`, lines 250-280). This is
possible because the milestone validator explicitly reports literal status
counts, not substantive accomplishment
(`src/dynaremcp/mission_control.py`, lines 470-508).

Verdict: Phase 5B must be treated as stale pending recomputation or demotion.
The audit does not rewrite frozen evidence to make the test green.

## Roadmap Drift

The recovery master dependency graph placed the Phase 5 evaluation sequence and
G4 before adding the second flagship lane and G3
(`docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/master_program.md`,
lines 78-95). This reverses the proposal, which builds the bad-paper and proposal
workflows in Months 2-3 before Month 5 evaluation (proposal lines 4063-4132).

The active Phase 5ZC frontier then proposed another single-task interface
diagnostic despite its own nonclaim that it supplied no interface verdict,
G4/G5, product readiness, or longer supervision.

Verdict: dependency inversion was a primary cause of piecemeal drift.

## Root-Cause Synthesis

| Root cause | Symptoms it explains |
| --- | --- |
| No canonical product spine | Multiple CLIs, completed-output wrapper, no normal user journey, phase-specific scripts |
| Semantic authority separated from physical effects | Rich Phase 5 decisions without real changes; G1 changes without research semantics |
| Reports substituted for resumable execution state | Caller-authored work state, completed-run restart, session-loss recovery by manual forensics |
| Administrative progress outran executable composition | Accepted labels with blockers, stale durability, micro-phase suffix ladder, evaluation before G3 |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Stop Phase 5 suffix execution | Current frontier does not advance complete product path | No old artifact may be retried/relabelled | Whether fixed interface can generalize | Preserve as development evidence | Interface failure or success |
| Accept G1 only | Eight physical/restart conditions have bounded evidence | No operational promotion | Clean-checkout reproducibility is absent | Track and reproduce canonical baseline | Product evidence |
| Redefine G2 provider-agnostically | Proposal assigns authority to local controller, not provider | Paid/external actions still require authority | Which live adapter is locally available | Build adapter-independent runtime; select adapter at execution gate | External-provider portability |
| Put G3 before G4 | Both flagship workflows define the product under test | No confirmatory task exposure before alpha | How much Phase 5B policy transfers | Build one complete block per lane | Held-out superiority |
| Start Epoch 1 | P01-P12 block product completion | No worker launch in audit | Migration design and dirty-worktree baseline | Compatibility map and vertical-slice implementation plan | Readiness, benchmark, science |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `f42a7efd` at audit start |
| Worktree | dirty; AI Junior PI recovery implementation largely untracked; unrelated Audit-Replicate changes preserved |
| Environment | repository Python, CPU-only/read-only audit commands |
| GPU | not used; no GPU initialization command run |
| Network/model | not used; no worker or provider launched |
| Seeds/data | N/A; no experiment |
| Plan | `docs/plans/ai_junior_pi_product_completion_program_2026_07_14.md` |
| Result | this file |
| Decision kernel | `docs/AIpostdoc/decision_kernel/validation_records/ai_junior_pi_product_completion_architecture_2026-07-14.json`; accepted, selected `B_PHYSICAL` |
| Prior recovery | `docs/AIpostdoc/reset_memos/ai_junior_pi_phase5zc_no_response_session_loss_recovery_reset_memo_2026_07_14.md` |

## Post-Audit Red Team

Strongest alternative explanation: the repository may already contain enough
parts that a thin orchestration patch could create the product without a larger
runtime migration. This remains plausible. Epoch 1 therefore requires a
compatibility map and the smallest vertical slice before broader refactoring.

What would overturn the audit: a clean-checkout command that accepts an
ordinary instruction, launches a governed real worker, binds controller
decisions to real effects, survives an injected crash without duplicate work,
and produces a state-derived PI packet. No such path or test was found.

Weakest evidence: sandbox socket failures were not rerun in a trusted context
during this audit because they do not affect the central composition finding.
They remain environment-classified, not implementation-classified.

## Next Frontier

Begin Epoch 1 with a scoped tracked-source inventory and compatibility map, then
write the first product-owned end-to-end acceptance test. Do not launch a worker
until the adapter, authority, disclosure/cost boundary, attempt budget, crash
rules, and artifact path are explicit.

## Final Control-Plane Verification

After installing the canonical program and repointing live state:

- mission-control validation: accepted with no errors;
- active stage: `product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice`;
- next milestone: `mc_milestone_2026_07_14_product_completion_epoch_01`;
- decision kernel: accepted, three candidates, two pruned, selected
  `B_PHYSICAL`;
- `tests/test_mission_control.py`, `tests/test_ai_junior_pi_cli.py`, and
  `tests/test_decision_kernel.py`: 120 passed in 1.44 seconds;
- JSON validation and scoped diff checks: passed;
- Phase 5B durability pair: two failures remain intentionally visible and are
  represented by blocked stage/milestone rows.

These checks validate the audit and control-plane transition. They do not earn
G2, G3, product readiness, or any comparative/scientific claim.
