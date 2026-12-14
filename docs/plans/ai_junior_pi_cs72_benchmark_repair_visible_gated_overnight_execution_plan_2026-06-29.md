# CS72 Visible Gated Overnight Execution Plan

Date: 2026-06-29

Status:

```text
VISIBLE_RUNBOOK_REVIEWED_AGREE_READY_FOR_PHASE_00
```

Amendment status, 2026-06-30:

```text
VISIBLE_RUNBOOK_AMENDED_SELECTIVE_REVIEW_READY_TO_CONTINUE
```

This amendment is non-retroactive. It does not reclassify the completed CS72 phase results or Claude
review trail. It governs any continuation, repair, or successor run that cites this CS72 runbook.

## Role Contract

Codex in the current conversation is the supervisor and executor.

Codex local review is the default review path. Claude Opus/max is an optional read-only reviewer for
bounded CS72 plan, subplan, result, blocker, and repair artifacts only when the materiality test below is
met. Claude cannot authorize execution boundaries.

This runbook follows the visible-gated execution template. "Overnight" means the program is designed for
recoverable long-form execution, not detached unsupervised launch. This runbook must not launch a detached
or nested agent. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

If detached overnight execution is later desired, stop and write a separate detached-supervisor plan.

## Program

Master program:

- `docs/plans/ai_junior_pi_cs72_benchmark_repair_master_program_2026-06-29.md`

Execution ledger:

- `docs/plans/ai_junior_pi_cs72_benchmark_repair_execution_ledger_2026-06-29.md`

Stop handoff:

- `docs/plans/ai_junior_pi_cs72_benchmark_repair_visible_stop_handoff_2026-06-29.md`

Review root:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/`

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 0 | Freeze CS71 Evidence And CS72 Boundary | `docs/plans/ai_junior_pi_cs72_phase_00_freeze_cs71_scope_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_00_result.md` |
| 1 | Problem Ledger And Measurement Contract | `docs/plans/ai_junior_pi_cs72_phase_01_problem_ledger_measurement_contract_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_01_result.md` |
| 2 | Visible Task Packet Sanitization | `docs/plans/ai_junior_pi_cs72_phase_02_visible_task_packet_sanitization_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_02_result.md` |
| 3 | Dual-Axis Scorer And Fixture Suite | `docs/plans/ai_junior_pi_cs72_phase_03_dual_axis_scorer_fixtures_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_03_result.md` |
| 4 | Thin-Wrapper Enforcement And Ambiguity Rejection | `docs/plans/ai_junior_pi_cs72_phase_04_thin_wrapper_enforcement_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_04_result.md` |
| 5 | Meta-Benchmark Validation | `docs/plans/ai_junior_pi_cs72_phase_05_meta_benchmark_validation_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_05_result.md` |
| 6 | Same-Model Execution Protocol And Approval Surface | `docs/plans/ai_junior_pi_cs72_phase_06_execution_protocol_approval_gate_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_06_result.md` |
| 7 | Authorized Execution Or Boundary Blocker | `docs/plans/ai_junior_pi_cs72_phase_07_authorized_execution_or_blocker_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_result.md` |
| 8 | Final Adequacy Review And Handoff | `docs/plans/ai_junior_pi_cs72_phase_08_final_readiness_handoff_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/final_cs72_readiness_review.md` |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Codex visibly repair and test the PR-01 benchmark without turning repaired infrastructure into a product claim? |
| baseline/comparator | Frozen CS71 safe-default result and frozen CS71 benchmark tools. |
| primary pass criterion | Every executed phase has a subplan, local checks, result or blocker, next-phase handoff, and review trail; local benchmark repairs pass fixture/leakage/wrapper/meta-benchmark checks before any model/API or product runtime execution. |
| veto diagnostics | Detached execution, Claude used as executor/authority, model/API call before approval, product runtime before exact approval, criteria changed after outputs, prompt leakage unresolved, machine/human score conflation, thin-wrapper unfairness, seed-as-held-out overclaim. |
| explanatory diagnostics | Ledger entries, local test outputs, schema checks, leakage scans, fixture reports, wrapper reports, Claude read-only reviews. |
| not concluded | Product capability, benchmark victory, held-out performance, implementation readiness, funding readiness, scientific correctness. |
| artifacts | Master program, phase subplans/results, CS72 benchmark artifacts, execution ledger, reviews, final handoff. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Visible recoverable execution | Template | Keeps repair loop inspectable. | Detached execution could bypass gates. | This runbook forbids detached/nested execution. | reviewed default |
| Selective Claude read-only review | 2026-06-30 governance-inflation amendment | Keeps external review for high-risk judgment points without turning routine phases into ceremonial gates. | Claude treated as authority or default governance layer. | Materiality test, review budget, and local-review note when Claude is skipped. | reviewed default |
| Local repairs before external execution | CS71 failure modes | Packet/scorer/wrapper defects can be tested without model calls. | Local tests overclaimed as product evidence. | Phase results must list non-claims. | reviewed default |
| New version rather than retroactive change | CS71 frozen evidence | Avoids changing pass/fail after outputs. | CS71 and CS72 results confused. | Phase 00 writes version boundary. | reviewed default |

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract, append ledger entry.
2. `EXECUTE_MINIMAL`: perform only phase-scoped local actions.
3. `ASSESS_GATE`: compare outputs against primary criterion and vetoes; write phase result.
4. `REVIEW_POLICY`: run Codex local review by default; use Claude only if the materiality test requires it.
5. `REPAIR_LOOP`: patch same artifact visibly, rerun focused checks, and use Claude only for material blocker repairs.
6. `ADVANCE_OR_STOP`: advance only after gate passes; write handoff if a human-required blocker appears.

## Review Policy

Codex local review is the default phase review.

Claude read-only review is required only for:

- the master program before Phase 00;
- measurement/scoring contract changes;
- external model/API or product/runtime execution protocols;
- final adequacy or claim-boundary reviews;
- unresolved blockers where Codex is materially uncertain.

Claude review is optional, not required, for:

- routine phase close records;
- local check summaries;
- mechanical artifact creation;
- simple next-subplan consistency checks;
- phases whose only evidence is local deterministic tests.

If Claude is not used, Codex records a short local review note explaining why local review is sufficient.

## Claude Materiality Test

Use Claude only if at least one condition is true:

- the artifact can change claims, conclusions, or external-facing readiness;
- the artifact defines or changes scoring criteria;
- the artifact authorizes or blocks model/API/product/runtime execution;
- the artifact handles a nontrivial blocker or repair after failed checks;
- a mistaken decision would create misleading benchmark, product, funding, scientific, or held-out claims.

## Claude Review Budget

Default maximum Claude reviews for the whole program: 3.

Recommended allocation:

- master plan review: 1;
- execution protocol review, if any: 1;
- final adequacy review: 1.

Extra Claude reviews require a written reason in the execution ledger before the prompt is sent.

## Claude Review Protocol

Use the narrow wrapper only:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name <name> --model opus --effort max <bounded prompt>
```

Prompt constraints:

- read-only review only;
- CS72 plan/subplan/result/blocker/repair artifacts only;
- bounded excerpts or file paths, not whole-file dumps;
- findings first;
- check wrong baseline, proxy metrics, missing stop conditions, unfair comparison, hidden assumptions, stale context, environment mismatch, unsupported claims, artifact mismatch, and boundary safety;
- end with exactly `VERDICT: AGREE` or `VERDICT: REVISE`.

If Claude does not respond, run a tiny probe through the same wrapper. If the probe responds, record
`claude_prompt_problem`, redesign the review prompt, and retry. If the probe does not respond, record
`claude_unavailable_review_pending` and continue only independent safe local work that does not require
Claude review.

This protocol does not make Claude a phase gate. It applies only after the review policy and materiality
test say Claude should be used.

## Human-Required Stop Conditions

Stop if continuing would require:

- required CS72 Claude disclosure without clear authorization;
- model/API calls, remote service access, or credentials;
- paid API use beyond an approved budget;
- product/controller runtime execution or product runtime command selection;
- package installation or environment setup;
- destructive git/filesystem action;
- changing pass/fail criteria after seeing outputs;
- product/funding/scientific/held-out-performance claim authorization;
- detached agent execution;
- continuing after five unresolved Claude review rounds for the same material blocker.

## Final Visible Handoff

At completion or stop, write:

- final phase reached;
- final status;
- result artifacts;
- local and Claude review trail;
- tests/checks actually run;
- unresolved blockers;
- forbidden conclusions;
- safest next human decision if one is needed.
