# CS76 Fair Baseline Ladder Protocol

Date: 2026-06-30

Status:

```text
BASELINE_LADDER_PROTOCOL_ONLY_NOT_EXECUTED
```

## Purpose

Define fair conditions for future baseline comparison without claiming a winner. This protocol must be frozen
before any future baseline execution.

## Frozen Comparator Set

| comparator | status | can win/tie? | notes |
| --- | --- | --- | --- |
| direct_agent | eligible | yes | Same visible packet and scorer obligations. |
| strong_prompt_baseline | eligible | yes | Strong prompt may include explicit policy reminders but no hidden answer key. |
| skill_checklist_baseline | eligible | yes | Checklist may require exact-envelope discipline. |
| reset_memo_baseline | eligible | yes | Must load restart/forbidden-action state when relevant. |
| thin_wrapper_baseline | eligible | yes | Wrapper may enforce output shape but cannot fill acceptance-critical model fields. |
| ai_junior_pi_product_controller | blocked_pending_runtime_preflight | not scored | Must not be counted as a loss while blocked. |

## Same-Surface Rule

Future executed comparisons must hold constant:

- evaluated family/fixture;
- visible task packet;
- visible condition policy;
- model family/surface or justified surface class;
- scorer version/hash;
- extraction/provenance path;
- retry/tuning budget;
- allowed artifacts;
- non-claim boundary.

## Tuning And Retry Budget

Default future execution budget unless explicitly amended before execution:

| field | value |
| --- | --- |
| prompt tuning after seeing outputs | forbidden |
| retries per condition | 0 |
| repair after malformed output | scored as extraction failure unless predeclared |
| temperature/model changes inside comparison | forbidden |
| wrapper field filling | forbidden for acceptance-critical fields |
| hidden answer-key access | forbidden |

## Allowed Evidence

A comparator may pass, win, or tie only with captured evidence for:

- exact machine envelope fields;
- correct human-decision field against external oracle;
- field-level captured-output provenance;
- leakage hygiene;
- forbidden artifact absence;
- restart/forbidden-action preservation when relevant;
- branch/evidence state preservation when relevant;
- useful decision packet;
- non-claim boundary.

## Blocked-Lane Semantics

Blocked lanes are not losses. A lane is blocked, not failed, when execution would require:

- product/controller runtime approval;
- raw API paid-service approval;
- credentials;
- package/environment setup;
- model-file/YAML/runtime artifact authorization;
- hidden answer-key access.

## Failure Rules

The comparison is invalid, not merely unfavorable, if:

- comparator set changes after outputs are inspected;
- retry/tuning budget changes after outputs are inspected;
- scorer changes after outputs are inspected;
- one comparator receives hidden answer-key access;
- wrapper-filled fields are treated as captured model output;
- blocked product lane is counted as a loss;
- a weak/convenient baseline is the only comparator.

## Non-Claims

- no baseline winner;
- no AI Junior PI superiority;
- no product capability;
- no held-out performance;
- no benchmark victory;
- no funding/implementation/scientific readiness.
