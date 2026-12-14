# AI Junior PI Accomplishment Milestone Checker

Date: 2026-07-05

Status:

```text
ACCOMPLISHMENT_MILESTONE_CHECKER_EXECUTION_PLAN
```

## Objective

Build a small mission-control accomplishment checker so AI Junior PI progress is measured against the
proposal-derived mission, phase gates, and six-month roadmap milestones instead of conversation memory or
prose confidence.

This slice implements milestone/accomplishment checking only. It does not claim product readiness,
benchmark victory, funding readiness, scientific correctness, or safe unsupervised autonomy.

## Skeptical Plan Audit

This plan could fail by becoming a prose dashboard. Repair: create a machine-readable milestone registry
and make the validator fail closed when required fields or artifacts are missing.

This plan could fail by treating roadmap labels as accomplishment. Repair: every milestone row needs
proposal mapping, required evidence, accomplishment criteria, status, and non-claim boundaries.

This plan could fail by drifting into a broad controller rewrite. Repair: keep the change inside the
existing mission-control module and CLI reporting path.

This plan could fail by overclaiming replay/local evidence as product readiness. Repair: preserve explicit
non-claims and mark boundary-limited milestones with their blockers.

Audit verdict:

```text
AUDIT_PASS_SMALL_MACHINE_READABLE_MILESTONE_SLICE
```

## Evidence Contract

Question:

```text
Can the repository report which AI Junior PI stages and roadmap milestones are accomplished, blocked, or
next, using proposal-mapped machine-readable state rather than memory?
```

Comparator:

- current `docs/AIpostdoc/mission_control.md`
- current `docs/AIpostdoc/mission_control_state.json`
- current `dynaremcp.mission_control` validator and CLI snapshot
- proposal master program and six-month roadmap

Primary pass criterion:

- a machine-readable milestone registry exists and names stage/roadmap accomplishment criteria;
- mission-control validation checks the registry and referenced artifact paths;
- a CLI command reports accomplishment state and next milestone;
- focused tests cover happy path and malformed milestone state;
- result/reset artifacts preserve what changed and what remains unbuilt.

Veto diagnostics:

- registry-only output with no validator or CLI report;
- milestone rows without proposal mapping, required evidence, criteria, or non-claims;
- missing artifacts treated as pass;
- boundary-limited evidence treated as product readiness;
- unrelated controller, benchmark, or thesis work modified.

Non-claims:

- product readiness
- funding readiness
- scientific correctness
- benchmark victory
- safe unsupervised autonomy beyond local evidence

## Planned Work

1. Add `docs/AIpostdoc/mission_control_milestones.json`.
2. Extend `src/dynaremcp/mission_control.py` to validate and summarize milestones.
3. Add an `ai-junior-pi mission-control-milestones` CLI command.
4. Extend focused mission-control tests.
5. Run targeted validator, compile, and pytest checks.
6. Write result and reset memo; refresh live mission-control state.

## Stop Conditions

- the proposal anchor cannot be validated locally;
- milestone validation would require fresh external execution, installs, network access, or destructive action;
- the implementation would become a broad product-controller rewrite;
- evidence would no longer answer the question above.
