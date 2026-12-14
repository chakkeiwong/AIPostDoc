# CS74 Subagent Envelope Operationalization Master Program

Date: 2026-06-30

Status:

```text
DRAFT_R1_REVISED_AFTER_CLAUDE_REVIEW
```

## Objective

Turn the CS73 one-off subagent-envelope repair into durable benchmark infrastructure. CS74 standardizes the
surface-agent controller envelope, adds regression gates that compare old failing CS72 outputs against new
passing CS73 outputs, and optionally checks the Claude Code worker surface under the same envelope.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the CS73 subagent envelope become a durable benchmark surface contract rather than a one-off prompt? |
| baseline/comparator | CS72 Codex/Claude surface smoke failed machine-contract scoring; CS73 Codex subagent envelope smoke passed 5/5 machine/human/leakage on PR-01. |
| primary criterion | Repository has a documented reusable surface-agent contract, immutable old/new regression fixtures, explicit field-provenance records, and automated tests proving old paraphrase outputs fail while CS73 exact-envelope outputs pass under the exact same scorer. |
| veto diagnostics | Scorer loosened; historical CS72 outputs relabeled; wrapper-filled fields treated as raw model output; product/runtime condition simulated; Claude treated as execution authority; benchmark victory claimed from PR-01 only. |
| explanatory diagnostics | Optional Claude worker smoke, exact-token field summary, old/new report comparison. |
| not concluded | Product capability, benchmark victory, held-out performance, raw API performance, implementation readiness, funding readiness, scientific correctness, or AI Junior PI runtime readiness. |

## Skeptical Plan Audit

- Wrong baseline: compare against frozen CS72 surface-smoke failures and CS73 Codex-subagent pass, not the blocked API lane.
- Proxy promotion: local regression tests certify infrastructure behavior only; they do not prove broad model performance.
- Fixture drift: Phase 01 must preserve CS72 and CS73 captured outputs/reports as immutable regression fixtures.
- Hidden assumption: PR-01 exact IDs may not generalize; CS74 must keep the claim PR-01/surface-contract scoped.
- Stale context: CS73 already passed Codex subagents; CS74 should not rerun that by default.
- Environment mismatch: Claude worker smoke is a surface check, not a product/controller runtime.
- Artifact mismatch: the required proof is tests and reports, not narrative acceptance.

Audit status:

```text
PASSED_FOR_CLAUDE_READ_ONLY_PLAN_REVIEW
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Preserve CS72 scorer | CS72/CS73 evidence | Keeps machine-contract bar fixed | Loosening scorer would hide failure | Old CS72 paraphrase outputs must still fail | reviewed default |
| Standardize existing `surface_agent_prompt_contract.py` | CS73 pass artifact | It is the working repair | One-off PR-01 hardcoding may be misused as general result | Add docs and PR-01 scope labels | reviewed default |
| Add old/new regression tests | CS72 failure plus CS73 pass | Prevents retroactive reclassification | Tests may only check synthetic fixtures | Include real captured-output reports | reviewed default |
| Claude worker smoke optional but included if plan passes review | User asked to review with Claude and execute; Claude worker is a relevant surface | Tests the second common worker surface | Disclosure block or nonresponse may be a surface limitation | Record blocked result rather than retrying around policy | hypothesis |
| Treat spawned subagents as near-term benchmark scope | User identified BGS-like subagent work as the practical target | Matches current operating mode | Could be overread as raw API/product coverage | Repeat non-claim boundary in result/handoff | reviewed scope |

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Plan Review And Boundary Freeze | `docs/plans/ai_junior_pi_cs74_phase_00_plan_review_boundary_subplan_2026-06-30.md` | Claude review result and updated ledger |
| 01 | Contract Standardization And Regression Gates | `docs/plans/ai_junior_pi_cs74_phase_01_contract_regression_subplan_2026-06-30.md` | contract spec, immutable fixture manifest, field-provenance report, tests, local check result |
| 02 | Claude Worker Same-Envelope Smoke | `docs/plans/ai_junior_pi_cs74_phase_02_claude_worker_surface_smoke_subplan_2026-06-30.md` | captured outputs or blocked result, packaged report |
| 03 | Final Handoff | to be drafted after Phase 02 | final CS74 result and visible stop handoff |

## Claude Policy

Claude is read-only reviewer only. Claude may review this plan and the final claim boundary. Claude must not
authorize product/runtime execution, edit files, change scorer criteria, or treat its own smoke output as
truth. If Claude review blocks on external disclosure or nonresponse, record the blocker and continue only
safe local work.

## Forbidden Claims

Do not claim product capability, benchmark victory, held-out performance, raw API performance, implementation
readiness, funding readiness, scientific correctness, or AI Junior PI product/runtime readiness.

## R1 Claude Review Repairs

Claude Round 01 returned `VERDICT: REVISE`. CS74 was patched to require:

- immutable CS72/CS73 old/new regression fixtures;
- exact same scorer for old-fail/new-pass comparisons;
- explicit handoff artifact classes: contract spec, fixture manifest, field-provenance report, tests, result;
- Phase 02 as optional surface smoke whose disclosure/runtime blocker does not invalidate Phase 01;
- near-term benchmark scope limited to spawned subagent/worker surfaces, not raw API or product runtime.
