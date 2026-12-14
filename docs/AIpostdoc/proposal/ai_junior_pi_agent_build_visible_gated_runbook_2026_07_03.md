# AI Junior PI Agent Build Visible Gated Runbook

Date: 2026-07-03

## Status

```text
AI_JUNIOR_PI_AGENT_BUILD_VISIBLE_GATED_RUNBOOK_ACTIVE
```

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude may be used only as a read-only reviewer for material subplans, repair plans, or final decisions when the
review is useful and disclosure/tool policy allows it. Claude cannot authorize execution, product claims, scientific
claims, funding claims, model/API spend, package installs, runtime side effects, or crossing protected-action
boundaries.

This runbook must not launch a detached or nested supervisor. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

Automatic execution means visible continuation inside the current agent loop. If a phase passes and no real blocker is
present, the agent advances to the next phase and executes that subplan.

## Program

Canonical proposal anchor:

- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.pdf`
- `docs/AIpostdoc/proposal/proposal_manifest.json`

Master program:

- `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_master_program_2026_07_03.md`

Execution ledger:

- `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_execution_ledger_2026_07_03.md`

Stop handoff:

- `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_visible_handoff_2026_07_03.md`

Runbook validator:

- `docs/AIpostdoc/proposal/validate_agent_build_runbook.py`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Proposal Anchor And Drift Guard | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_00_proposal_anchor_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_phase_00_anchor_result_2026_07_03.md` |
| 01 | Product Kernel And Run Directory | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_01_product_kernel_run_directory_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_01_product_kernel_run_directory_result_2026_07_03.md` |
| 02 | Protected Action Gate | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_02_protected_action_gate_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_02_protected_action_gate_result_2026_07_03.md` |
| 03 | Proposal Development Lane | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_03_proposal_development_lane_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_03_proposal_development_lane_result_2026_07_03.md` |
| 04 | Bad-Paper Reconstruction Lane | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_04_bad_paper_reconstruction_lane_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_04_bad_paper_reconstruction_lane_result_2026_07_03.md` |
| 05 | Protected Wrappers And Tool Boundaries | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_05_tool_boundaries_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_05_tool_boundaries_result_2026_07_03.md` |
| 06 | Evaluation Harness And Baselines | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_06_evaluation_harness_baselines_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_06_evaluation_harness_baselines_result_2026_07_03.md` |
| 07 | Evidence Drawers And Trust Path | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_07_evidence_drawers_trust_path_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_07_evidence_drawers_trust_path_result_2026_07_03.md` |
| 08 | Six-Month Prototype Readiness Review | `docs/AIpostdoc/proposal/subplans/ai_junior_pi_phase_08_prototype_readiness_review_subplan_2026_07_03.md` | `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_08_prototype_readiness_review_result_2026_07_03.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the repository-local AI Junior PI prototype be built from the 159-page proposal without drifting into benchmark-only or governance-only work? |
| Baseline/comparator | Current proposal anchor, existing `dynaremcp.ai_junior_pi_cli` lifecycle surface, existing focused tests, and existing benchmark/fixture artifacts. |
| Primary pass criterion | Each phase produces the required artifact, passes its local checks, writes a close record, refreshes/reviews the next subplan, and advances unless a true blocker appears. |
| Veto diagnostics | Stale proposal anchor, prose-only state, hidden side effects, warning-only protected action gate, weak-baseline product claim, benchmark treated as product, missing close record, missing next-phase review, unsupported readiness/funding/scientific claim. |
| Explanatory diagnostics | CLI JSON payloads, pytest results, run-directory validation results, local review notes, and optional Claude read-only reviews. |
| Not concluded | `not_product_capability`, funding readiness, product readiness, scientific correctness, benchmark victory, external model performance, or safe unsupervised autonomy beyond the executed local evidence. |
| Artifacts | Runbook, subplans, execution ledger, phase results, local run trees under `docs/AIpostdoc/proposal/runs/`, validator outputs, and final handoff. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Proposal folder is canonical | User correction and Phase 00 validator | Prevents stale 96-page or packet-index drift | Work follows old review root instead of proposal | `validate_proposal_anchor.py` | reviewed |
| Existing CLI is first product surface | `src/dynaremcp/ai_junior_pi_cli.py` and focused tests | The repo already has lifecycle/run-directory commands | Parallel implementation creates drift | Phase 01 inspection and focused tests | reviewed |
| Deterministic stub execution first | Existing local surface | Gives cheap controller-state evidence before external calls | Stub evidence overclaimed as product capability | Non-claims and validator checks | baseline |
| Local review before Claude | User concern about over-outsourcing | Keeps Codex supervisor/executor and avoids elaborate governance theater | Misses a plan defect Claude would catch | Runbook validator plus skeptical audit | reviewed |
| Fresh external baselines are approval-gated | Cross-agent and cost boundary | Prevents hidden model/API spend | Benchmark ladder remains incomplete | Phase 06 blocker/approval packet if needed | boundary |

## Skeptical Plan Audit

Before executing any phase, Codex must record a skeptical audit in chat and, for material phases, in the execution
ledger. The audit checks:

- wrong baselines;
- proxy metrics being treated as promotion criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the phase question.

If the audit finds a material flaw, revise the subplan or write a blocker note before running the phase. If the flaw
is fixable, patch the same subplan visibly, rerun focused checks, and continue.

## Visible State Machine

For each phase:

1. `PRECHECK`
   - Read the phase subplan.
   - Confirm entry conditions.
   - Restate the phase evidence contract.
   - Append a ledger entry.
2. `EXECUTE_MINIMAL`
   - Run only visible commands in the current conversation.
   - Prefer the smallest implementation/check that answers the phase question.
   - Preserve unrelated dirty worktree changes.
3. `ASSESS_GATE`
   - Compare outputs against the primary criterion and veto diagnostics.
   - Write or update the required phase result artifact.
4. `NEXT_SUBPLAN_REFRESH`
   - Draft or refresh the next subplan before advancing.
   - Review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.
5. `REPAIR_LOOP`
   - For fixable blockers, patch the same subplan visibly.
   - Rerun focused checks.
   - Use Claude read-only review only for material issues where extra review is useful and allowed.
   - Stop after five review rounds for the same blocker.
6. `ADVANCE_OR_STOP`
   - If no real blocker exists, advance to the next phase and execute it.
   - Stop only for a true blocker, then write a blocker result and handoff.

## Quiet Visible Execution Pattern

For commands with large output, preserve full logs as artifacts and show only bounded summaries in chat. Required
result artifacts must preserve command, exit status, pass/fail fields, and output paths. Do not use quiet logs to hide
failure.

## Review Policy

Local review is mandatory for every next subplan. Claude read-only review is optional and should be used only for
material plan/result/repair decisions, not for routine local checks. Any Claude prompt must say:

```text
READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Check consistency, correctness, feasibility, artifact coverage, boundary safety, wrong baselines,
proxy-metric promotion, missing stop conditions, hidden assumptions, stale context, unsupported claims,
and artifact mismatch.

End with exactly:
VERDICT: AGREE
or
VERDICT: REVISE
```

## Human-Required Stop Conditions

Stop if continuing would require:

- fresh model/API/subagent execution not already authorized for this phase;
- network fetches, credentials, paid services, package installation, or environment setup;
- destructive filesystem or git action;
- changing pass/fail criteria after seeing outputs;
- changing product, funding, scientific, or default policy;
- modifying unrelated dirty user work;
- claiming product capability, funding readiness, benchmark victory, or scientific correctness beyond evidence;
- continuing after five review rounds fail to converge on the same blocker.

## Final Visible Handoff

When execution completes or stops, write:

- final phase reached;
- final status;
- result artifacts;
- tests/checks actually run;
- optional review trail;
- unresolved blockers;
- what was not concluded;
- safest next action.
