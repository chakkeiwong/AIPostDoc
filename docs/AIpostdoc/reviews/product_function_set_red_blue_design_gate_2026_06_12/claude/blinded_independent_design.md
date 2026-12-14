Below is a minimal-but-serious Workbench function design artifact.

## Proposed functions

### 1) Objective-Output Contract Capture
- Plain-language job: Force the human and agent to agree on what counts as real progress before work starts.
- Input from human/agent: Human task brief; agent restatement; intended reader; desired output kind; forbidden shortcuts/fake-progress modes.
- Output artifact/state: A structured contract record: objective, output class, audience, comparator/baseline, pass condition, non-claims, fake-progress warnings.
- Failure mode it prevents: A polished artifact that is high quality in form but wrong in purpose.
- Why prompt/skill/checklist alone is insufficient: Prompts remind; they do not create a durable, queryable contract that later steps can check against.
- Minimal acceptance gate: No work item can proceed unless it has explicit objective, expected output type, reader, pass condition, and non-claim boundary.
- Tier: Core MVP

### 2) Boundary and Authority Register
- Plain-language job: Encode where the agent must stop, escalate, or ask for a human decision.
- Input from human/agent: Human policies; task context; action classes; environment/runtime boundaries; scientific-claim boundaries; irreversible-action boundaries.
- Output artifact/state: A boundary map with predicates such as autonomous, repairable, human_decision_required, runtime_blocked, forbidden.
- Failure mode it prevents: The agent taking a step that looks responsible but actually crosses a human, runtime, or scientific authority boundary.
- Why prompt/skill/checklist alone is insufficient: Static instructions are not enough; the system needs typed stop rules that can be checked at each next-action proposal.
- Minimal acceptance gate: Every proposed next action is classified into one authority class with a reason.
- Tier: Core MVP

### 3) Durable State and Handoff Ledger
- Plain-language job: Preserve the real state of work across long sessions and restarts.
- Input from human/agent: Current branch/option, open blockers, last accepted state, pending decisions, evidence status, abandoned paths, rationale.
- Output artifact/state: A restart packet / handoff state with where we are, why, what is blocked, what is next.
- Failure mode it prevents: Session amnesia, repeated rediscovery, and false closure after context loss.
- Why prompt/skill/checklist alone is insufficient: Checklists do not preserve evolving state transitions or explain why the current path was chosen.
- Minimal acceptance gate: A fresh agent can recover the current situation and next admissible action without replaying the whole history.
- Tier: Core MVP

### 4) Claim-Evidence-Inference Ledger
- Plain-language job: Track what is merely drafted, what is evidenced, what is diagnostic, and what is approved.
- Input from human/agent: Claims, diagnostics, citations, artifacts, notes, approvals, failed checks.
- Output artifact/state: A typed ledger linking each meaningful claim/recommendation to support level and allowed inference scope.
- Failure mode it prevents: Overclaiming from artifact existence, compiled output, diagnostics, or plausible prose.
- Why prompt/skill/checklist alone is insufficient: Be careful is not enough; the system needs persistent provenance and inference limits.
- Minimal acceptance gate: Any progress-bearing recommendation must declare support level and what cannot be concluded from current evidence.
- Tier: Core MVP

### 5) Drift and Blocker Analyzer
- Plain-language job: Continuously compare current work against the contract, boundary map, and evidence state.
- Input from human/agent: Current artifact status; last plan; contract; boundary register; evidence ledger.
- Output artifact/state: A typed diagnosis: on_track, fixable_drift, missing_evidence, wrong_output_kind, real_blocker, human_choice_point.
- Failure mode it prevents: The wrong next action looking prudent because the artifact is polished.
- Why prompt/skill/checklist alone is insufficient: They are static. This function is comparative and stateful.
- Minimal acceptance gate: The system must be able to say why the current path is acceptable, repairable, or blocked.
- Tier: Core MVP

### 6) Human Decision Inbox
- Plain-language job: When a real boundary is reached, package the decision for the human cleanly instead of dumping raw confusion.
- Input from human/agent: Boundary triggers; blocker report; remaining options; consequences; unresolved uncertainties.
- Output artifact/state: A decision card: question owner, options, consequences, recommendation, what was ruled out, what stays paused.
- Failure mode it prevents: Either unauthorized continuation or low-quality please advise interruptions.
- Why prompt/skill/checklist alone is insufficient: Asking a question is not the same as preparing a decision.
- Minimal acceptance gate: Every escalation names the decision, why it is a human decision, viable options, and pause semantics.
- Tier: Core MVP

### 7) Safe Repair Loop
- Plain-language job: Allow bounded repair when the problem is local drift rather than a true human boundary.
- Input from human/agent: Drift diagnosis; current plan; allowed authority class; claim/evidence status.
- Output artifact/state: Revised plan, downgraded claim, narrowed scope, or missing-evidence request with audit trail.
- Failure mode it prevents: Either silent drift or constant unnecessary escalations.
- Why prompt/skill/checklist alone is insufficient: Naive systems lack a principled distinction between repair locally and stop now.
- Minimal acceptance gate: Repair may not silently change objective, authority class, or claim level without human approval.
- Tier: Near-MVP

### 8) Negative-Control / Prior-Failure Memory
- Plain-language job: Remember known bad patterns that previously looked acceptable.
- Input from human/agent: Rejected artifacts, postmortems, examples of fake progress, anti-pattern signatures.
- Output artifact/state: A small rejection memory used during drift review.
- Failure mode it prevents: Repeating the same polished failure in a new session or project.
- Why prompt/skill/checklist alone is insufficient: Generic checklists do not retain project-specific anti-patterns.
- Minimal acceptance gate: New candidate progress is checked against named prior failure modes.
- Tier: Near-MVP

### 9) Multi-Agent Dissent Capture
- Plain-language job: Record when independent reviewers disagree and stop the system from silently collapsing disagreement.
- Input from human/agent: Multiple agent verdicts, conflicts, confidence, unresolved assumptions.
- Output artifact/state: A disagreement docket with the exact contested point and required human arbitration if needed.
- Failure mode it prevents: Consensus theater and laundering uncertainty into confident next steps.
- Why prompt/skill/checklist alone is insufficient: A checklist can say get a second opinion, but not preserve structured dissent.
- Minimal acceptance gate: Material disagreements cannot disappear without explicit resolution or human override.
- Tier: Later

## Function grouping / architecture

### A. Governance kernel
- Objective-Output Contract Capture
- Boundary and Authority Register
- Claim-Evidence-Inference Ledger

### B. Session control plane
- Durable State and Handoff Ledger
- Drift and Blocker Analyzer
- Human Decision Inbox

### C. Adaptation / robustness layer
- Safe Repair Loop
- Negative-Control / Prior-Failure Memory
- Multi-Agent Dissent Capture

## Which functions could be merged

1. Boundary and Authority Register + Claim-Evidence-Inference Ledger into Decision Boundary and Claim Gate.
2. Drift and Blocker Analyzer + Safe Repair Loop into Drift/Repair Engine.
3. Negative-Control Memory can begin as a subsection inside Durable State and Handoff Ledger.
4. Human Decision Inbox should remain separate as the human-facing endpoint.

## Which functions are often missing in naive designs

- Objective-output contract capture.
- Boundary/authority typing.
- Claim/evidence separation.
- Durable handoff state.
- Fixable-drift vs real-boundary distinction.
- Negative-control memory.

## Red-team critique

Risks: bureaucracy, false precision, latency cost, garbage-in/garbage-out, hidden scientific judgment, overreliance on structured artifacts, MVP scope creep.

## Final recommended minimal set

1. Contract Register.
2. Decision Boundary and Claim Gate.
3. Durable State and Handoff Ledger.
4. Drift/Repair Engine.
5. Human Decision Inbox.

That is the smallest set that meaningfully answers the skeptical critique. Anything smaller collapses back into better prompting plus checklists.

BLINDED_FUNCTION_DESIGN_COMPLETE
