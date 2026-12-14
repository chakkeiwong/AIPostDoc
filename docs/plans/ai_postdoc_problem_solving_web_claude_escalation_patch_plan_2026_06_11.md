# AI Postdoc Problem-Solving Web + Claude Escalation Patch Plan

Date: 2026-06-11

Status:

```text
READY_TO_PATCH_AFTER_LOCAL_SKEPTICAL_AUDIT
```

## Objective

Install a junior-PI autonomy routine for material problems encountered during AI-Postdoc scholarly,
technical, implementation, replication, foundation, or proposal work. When the agent hits ambiguity,
a blocker, a failed check, a stale plan, an unknown error, or a source/code mismatch, the default
must be to solve the problem using:

```text
local evidence inspection
-> bounded public web/source search when material
-> Claude/colleague review or co-reasoning when trusted/approved/available
-> repair/rerun/branch update
-> true blocker only if no safe independent work remains
```

This routine should prevent ten-minute micro-stops without authorizing private disclosure,
runtime/debugging sprawl, unsupported web claims, or Claude-as-oracle behavior.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the master program and local instructions make web search plus Claude/colleague review a default problem-solving escalation for material blockers? |
| baseline/comparator | current rules separately authorize Claude review, fixable-plan-blocker repair, execution persistence, and public scholarly search, but do not combine them into one problem-solving loop |
| primary criterion | install a rule with triggers, pipeline, durable artifacts, permission boundaries, stop conditions, and failure labels in `AGENTS.md`, `CLAUDE.md`, and the master program |
| pass criterion | future agents do not stop after naming a solvable problem; they gather local/public evidence, consult Claude when allowed, repair/rerun, and record true blockers only after safe alternatives are exhausted |
| veto diagnostics | web search treated as truth; Claude treated as human approval or oracle; external disclosure bypassed; private/paywalled/large downloads or installs authorized silently; runtime debugging starts without a plan; more governance substitutes for repair |
| explanatory diagnostics | targeted `rg` finds installed rule and labels; closeout records changed files and non-claims |
| artifact preserving result | this plan, patched governance surfaces, closeout |
| not concluded | product capability, thesis progress, BGS correctness, implementation readiness, runtime readiness, or permission to disclose private workspace content externally |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: builds on existing Claude/search/blocker/persistence rules instead of replacing them |
| proxy metrics | pass: number of searches, Claude rounds, or downloaded files cannot certify correctness |
| missing stop condition | pass: stop only after repair/rerun, true blocker, safety/permission blocker, or budget frontier record |
| unfair comparison | pass: local evidence, public evidence, and Claude/colleague review have separate authority |
| hidden assumptions | pass: Claude may be unavailable or disclosure-blocked; rule preserves review-pending path |
| stale context | pass: motivated by repeated micro-step stopping and current 2026-06-11 web-search rule |
| environment mismatch | pass: actual web/network/Claude calls remain subject to tool and sandbox approval |
| artifact mismatch | pass: output is governance/routine text, not a paper-specific result |

Audit verdict:

```text
PASS_TO_PATCH
```

## Patch Targets

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/templates/fixable_plan_blocker_repair_plan_template.md
```

## Non-Claims

```text
NO_CLAUDE_OR_WEB_AS_ORACLE
NO_PRIVATE_DISCLOSURE_AUTHORIZATION
NO_RUNTIME_OR_INSTALL_AUTHORIZATION
NO_PRODUCT_CAPABILITY_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```
