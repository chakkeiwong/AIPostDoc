# Conversation Governing Rules

Date: 2026-05-30

Scope: these rules govern our conversation and handoffs. They are not AI-PostDoc product claims,
master-program acceptance, thesis progress, implementation readiness, production readiness, or BGS
correctness.

For AI Junior PI work, the live mission-control reference is
`docs/AIpostdoc/mission_control.md`, with live state in
`docs/AIpostdoc/mission_control_state.json`. This file is a conversation note,
not the canonical operating contract.

## Main Mission

Our standing mission is to build and understand the reusable AI-PostDoc capability.

Local artifacts, BGS repairs, industrial-design PDFs, humorous retrospectives, Claude reviews,
plans, gates, and snapshots are useful only insofar as they teach us how to design AI-PostDoc or
test its controller. They are not the main mission by themselves.

## Suggestions Versus Action

Suggestions do not authorize action.

Suggestions are brainstorming inputs for better plans, sharper objectives, failure diagnoses, and
controller improvements.

Actions should follow an explicit plan or an explicitly named safe local step. If the best next
action is not in the plan, the next action is to modify or create the plan.

## Conversation Modes

Brainstorming mode:

- allowed: questions, diagnoses, hypotheses, candidate plan patches, risk lists, alternative
  framings, and reader/common-sense reactions;
- not allowed: treating the discussion as authorization to generate major artifacts, run review
  loops, claim progress, or change the main objective.

Execution mode:

- allowed: actions that cite a controlling plan, objective contract, or explicitly agreed safe local
  step;
- not allowed: opportunistic artifact production, review rerouting, PDF generation, or progress
  claims merely because an idea sounded good in conversation.

## Required Pause

Before a material action, ask:

```text
Does this advance reusable AI-PostDoc capability, or am I optimizing a local artifact?
Is this a suggestion that needs a plan patch first?
What exact plan step or safe local contract authorizes the action?
What would count as fake progress here?
What must not be claimed afterward?
```

If the answer is unclear, stay in brainstorming mode and improve the plan.

## Lesson-To-Controller Installation Interrupt

After any failed review, close record, learning note, or user correction that reveals a reusable
AI-PostDoc controller lesson, do not recommend or execute the tempting local artifact repair until
the installation question has been answered.

Required question:

```text
Is this reusable lesson already installed in the master program, relevant subplans, templates,
skill/controller spec, review prompts, and regression fixtures?
```

If the answer is `no` or unknown, local artifact action is forbidden. The next frontier is:

```text
Lesson-to-Controller Installation Decision
```

Allowed outcomes:

```text
install_or_patch_process_code
validated_no_change_or_local_only_verdict_with_evidence
precise_blocker_to_installation
```

After an installation gate is accepted, do not recommend running the same installation decision
again unless new evidence reopens installation. The next frontier is:

```text
installed_lesson_consumption_verdict
```

That verdict may authorize only a next Decision Kernel frontier. It does not execute the local
artifact action.

Failure label:

```text
local_repair_recommended_before_controller_lesson_installed
accepted_installation_gate_recursed_to_installation_again
```

This interrupt applies even when a close record names a plausible local next action. A close-record
frontier is not executable if the lesson behind it has not yet been installed or explicitly
declined as reusable process code.

## Default Response Discipline

When the user asks "what should we do next?", answer in this order:

1. Restate the AI-PostDoc mission.
2. Separate reusable-capability learning from local document production.
3. Name the plan/subplan status if known.
4. If the next action is not already planned, propose a plan patch before execution.
5. If the last failure taught a reusable lesson, answer whether it is installed in the master
   program before recommending local repair.
6. State what should not be claimed.

## Common Failure To Watch

The recurring failure is:

```text
interesting local artifact
-> satisfying governance activity
-> mistaken sense of mission progress
```

The correction is:

```text
experience or failure
-> lesson about agent behavior
-> plan/controller improvement
-> small test artifact
-> fresh common-sense review
-> reusable AI-PostDoc learning
```
