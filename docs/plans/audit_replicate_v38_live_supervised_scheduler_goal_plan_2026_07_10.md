# Audit-Replicate V38 Live Supervised Scheduler Goal Plan

Date: 2026-07-10

## Goal

Close the post-V37 controller gaps by turning the local frontier ledger into a
live supervised scheduler loop that can keep a bounded Junior-PI research block
moving until a valid stop condition is reached.

The goal is not "make more artifacts." The goal is:

```text
Given a run directory with endpoint state, frontier nodes, protected actions,
worker outputs, and evidence gates, the controller can select the next safe
node, run or request the appropriate bounded action, update state, reject
premature final answers, preserve true blockers, and produce a close packet only
when the endpoint, blocker, senior-PI boundary, or declared budget frontier
justifies stopping.
```

This implements or protects the AI Junior PI proposal contract: extend the safe
senior-PI supervision interval by preserving contracts, evidence, branches,
protected actions, restart records, and decision packets across bounded research
work blocks.

## Current Baseline

V37 provides:

- `frontier_node_ledger.jsonl`;
- `audit-replicate frontier-node`;
- `audit-replicate frontier-status`;
- `audit-replicate scheduler-next`;
- stop-check cross-checks that reject optimistic safe-frontier closure when
  open safe nodes remain;
- focused regression tests for open safe nodes, closed safe nodes, protected
  nodes, malformed frontier rows, and inherited V36 objective-delta behavior.

## Remaining Gaps To Close

1. No live supervised scheduler loop.
2. No automatic node discovery from worker output.
3. Stop-check is not forced before every final answer or phase close.
4. Protected-boundary continuation is incomplete.
5. Real worker integration remains open.
6. End-to-end fresh small-paper pilot is missing.
7. Product-readiness and evaluation remain blocked.

## Skeptical Plan Audit

Wrong baseline risk: treating V37 ledger inspection as a scheduler. It is not.
The next plan must start from a local deterministic loop that mutates run state
and writes close packets, not from another prose explanation.

Proxy metric risk: adding more commands could look like autonomy while no loop
uses them. Each phase must include a behavioral fixture showing a previous false
stop or boundary error is impossible under the new state machine.

Hidden assumption risk: "automatic node discovery" could silently over-trust an
LLM summary. The first discovery pass must be rule-based and conservative, with
source fields, uncertainty labels, and human/protected boundaries preserved.

Environment risk: real Claude/Codex worker launches and external baselines need
authorization. Therefore the plan separates local deterministic productization
from authorized real-worker execution.

Overclaim risk: a fresh small-paper pilot is not universal replication. The
plan must preserve product-readiness and benchmark nonclaims until evaluation
passes.

Audit verdict: proceed phase by phase. Do not jump to real worker execution or
fresh paper pilot until the local loop, stop enforcement, and protected-boundary
continuation gates pass.

## Evidence Contract

- Question: can `audit-replicate` evolve from ledger inspection to a live
  supervised loop that prevents the known stop-go failures?
- Comparator: V37 local frontier ledger plus stop-check surface.
- Primary criterion: local fixtures prove the controller continues safe work,
  blocks premature final answers, handles protected boundaries by finding safe
  adjacent work, and writes valid close packets.
- Veto diagnostics:
  - loop stops while open safe nodes remain and budget is not exhausted;
  - final response can bypass stop-check;
  - protected boundary is treated as permission to stop while safe adjacent
    nodes exist;
  - worker output can create untyped or unvalidated frontier nodes;
  - real worker execution starts without explicit authorization;
  - benchmark/product/scientific readiness is claimed from local fixtures.
- Explanatory diagnostics: command logs, run manifests, frontier ledger diffs,
  stop packets, result notes, readback reviews, and benchmark scorecards.
- Not concluded: product readiness, funding readiness, universal paper
  replication, benchmark victory, scientific correctness, or unsupervised
  autonomy beyond evidence.
- Preservation artifact: phase result notes under `docs/AIpostdoc/results/`,
  reset memos for state changes, and focused tests.

## Phase 0: V37 Baseline Freeze And Gap Ledger

Objective: freeze the accepted V37 local baseline and create an executable gap
ledger that future phases update.

Required artifacts:

- `docs/AIpostdoc/results/audit_replicate_v38_goal_gap_ledger_2026_07_10.md`
- initial `audit_replicate_v38_gap_ledger.json`
- focused baseline test log.

Checks:

- mission-control validation;
- `python3 -m pytest tests/test_audit_replicate_cli.py -q`;
- verify V37 commands are present.

Handoff: proceed when the gap ledger lists each gap, owner phase, pass
criterion, and nonclaim boundary.

## Phase 1: Local Live Scheduler Loop

Objective: implement a deterministic local scheduler loop command that reads
the frontier ledger, selects the next node, records a bounded action attempt,
updates node status, emits heartbeat/progress rows, and refuses invalid stops.

Candidate command:

```text
audit-replicate scheduler-run RUN_DIR
```

Minimal local behavior:

- reads `frontier_node_ledger.jsonl`;
- selects next safe node by priority;
- checks action class;
- writes `scheduler_progress_ledger.jsonl`;
- writes `scheduler_heartbeat.jsonl`;
- updates or appends node-close records;
- writes a stop candidate and calls the stop-check logic before any close.

Required fixtures:

- open safe node plus budget remains: continue;
- safe node closes and next safe node exists: continue;
- no safe node, no protected boundary, endpoint open: block unless true blocker
  or budget frontier exists;
- budget exhausted with state preserved: valid phase close.

Handoff: local deterministic loop passes tests without launching real workers.

## Phase 2: Worker Output To Frontier Node Discovery

Objective: convert bounded worker output into typed frontier-node proposals
without trusting free prose as truth.

Candidate command:

```text
audit-replicate ingest-worker-output RUN_DIR --worker-output FILE
```

Required node proposal classes:

- `safe_local`;
- `protected_boundary`;
- `true_blocker`;
- `review_pending`;
- `evidence_gap`;
- `candidate_branch`.

Required fields:

- source quote or source pointer;
- inferred node type;
- confidence/uncertainty label;
- required artifact;
- close condition;
- protected action if any;
- nonclaim boundary;
- falsifier or unblocker.

Required fixtures:

- output says "done" but mentions an open safe task: creates safe node;
- output requests runtime: creates protected-boundary node;
- output reports missing source: creates true-blocker or evidence-gap node;
- output is vague: blocks as untyped, no automatic promotion.

Handoff: scheduler can consume discovered nodes only after validation.

## Phase 3: Forced Stop-Check Before Final Answer

Objective: prevent any final answer or phase close from bypassing stop-check.

Candidate command:

```text
audit-replicate final-response-packet RUN_DIR --draft FILE
```

Required behavior:

- reads endpoint status, frontier status, protected boundary status, budget
  status, and true blocker ledger;
- runs stop-check internally;
- blocks final response if stop verdict is blocked;
- writes a senior-PI-readable close packet only when stop is valid.

Required fixtures:

- final answer draft says "done" while safe node open: blocked;
- final answer draft reports valid budget frontier with next node preserved:
  accepted with limits;
- final answer draft claims product readiness: blocked;
- final answer draft omits remaining blockers: blocked.

Handoff: final response cannot be generated from controller state unless
stop-check passes.

## Phase 4: Protected Boundary With Safe Continuation

Objective: when a protected action is blocked, the controller searches for
safe adjacent work instead of stopping.

Required behavior:

- protected action request writes a boundary node;
- scheduler asks whether safe adjacent nodes exist;
- if safe adjacent nodes exist, scheduler continues them;
- if no safe nodes exist, scheduler emits a senior-PI decision packet;
- decision packet names exact authorization needed and nonclaims.

Required fixtures:

- runtime forbidden but source inspection safe: continue source inspection;
- publication forbidden but report readback safe: continue readback;
- external retrieval forbidden but local corpus triage safe: continue local
  triage;
- no safe adjacent node: stop for senior-PI boundary.

Handoff: protected boundary no longer acts as a cheap stop.

## Phase 5: Real Worker Integration Behind Authorization

Objective: integrate the local scheduler with the existing real-worker wrapper
without crossing runtime/model/API boundaries silently.

Entry condition:

- Phases 1-4 pass local deterministic tests.

Required behavior:

- scheduler can call a bounded worker wrapper only when explicitly authorized;
- worker output is ingested through Phase 2 node discovery;
- stop is mediated through Phase 3 final-response packet;
- restart state preserves active node, last worker output, pending protected
  action, and next safe node.

Authorization needed before execution:

- exact worker wrapper command;
- model/provider choice if Claude/Codex external execution is used;
- runtime budget;
- disclosure boundary;
- allowed files/actions.

Handoff: one authorized real-worker smoke block completes with durable state
and no protected-boundary leakage.

## Phase 6: Fresh Small-Paper Pilot

Objective: run a small fresh pilot that proves the workflow on a new target
without claiming universal replication.

Entry condition:

- local scheduler and real-worker smoke pass;
- target screening chooses a small public paper or valid no-run target.

Required stages:

- intake and scope;
- durable source corpus or no-run source certificate;
- foundation choice;
- candidate/evidence ledger;
- bounded diagnostics or no-run certificate;
- report draft;
- final-response packet.

Handoff: pilot report and code/no-run package show end-to-end controller
behavior with nonclaims.

## Phase 7: Evaluation And Product-Readiness Review

Objective: convert prototype behavior into evaluation evidence.

Required work:

- resolve or formally defer HBP provider/model availability blocker;
- run same-surface baseline comparison if authorized;
- update benchmark scorecards;
- produce product-readiness gap ledger;
- prepare reviewer evidence drawer.

Handoff: either product-readiness remains blocked with exact blockers, or a
bounded readiness claim is supported by benchmark and pilot evidence.

## Suggested Execution Order

1. Phase 0 and Phase 1 are the next concrete implementation block.
2. Phase 2 and Phase 3 should follow immediately; otherwise the scheduler can
   run but cannot understand worker output or police final answers.
3. Phase 4 closes the "protected boundary became stop excuse" failure.
4. Phase 5 requires explicit authorization before any real worker launch.
5. Phase 6 and Phase 7 are downstream evaluation phases, not prerequisites for
   local controller mechanics.

## First Goal Execution Prompt

Use this prompt to launch the next implementation run:

```text
Pursue Audit-Replicate V38 Phases 0-1 as a bounded local implementation goal.
Do not launch real workers, web retrieval, Dynare, pydsge, MCMC, or external
disclosure. Implement the local deterministic scheduler loop around the V37
frontier ledger, write the V38 gap ledger, add focused tests for continue/close/
budget-stop behavior, run the audit-replicate tests, and write a phase result.
Do not stop after creating the plan; stop only when Phases 0-1 pass tests or a
true local implementation blocker appears.
```

## Nonclaims

This plan is not product readiness, benchmark victory, universal paper
replication, scientific correctness, funding readiness, live unsupervised
autonomy, or authorization for real worker/API/runtime execution.
