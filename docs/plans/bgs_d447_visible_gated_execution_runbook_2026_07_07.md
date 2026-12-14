# BGS D447 Visible Gated Execution Runbook

Date: 2026-07-07

## Status

`REVISED_AFTER_CODEX_FALLBACK_REVIEW`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude review was attempted and blocked by external-disclosure policy before
execution. For D447, Claude is unavailable. Local Codex fallback review is the
only review gate.

This runbook must not launch a detached or nested agent. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

## Quiet Visible Execution Pattern

Full output is an artifact, not chat content. For long commands, write logs
under `docs/AIpostdoc/finalBGS/d447_logs/` and print only exit status,
artifact paths, pass/fail fields, and bounded failure tails.

## Program

Master program:

- `docs/plans/bgs_d447_mathdevmcp_final_document_audit_master_program_2026_07_07.md`

Reviewed plan artifacts:

- `docs/reviews/bgs_d447_mathdevmcp_plan_review_bundle_2026_07_07.md`
- `docs/reviews/bgs_d447_codex_fallback_plan_review_2026_07_07.md`

Execution ledger:

- `docs/plans/bgs_d447_visible_execution_ledger_2026_07_07.md`

Stop handoff:

- `docs/plans/bgs_d447_visible_stop_handoff_2026_07_07.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 0 | Readiness, scope, and plan review | `docs/plans/bgs_d447_phase_00_readiness_and_scope_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_00_readiness_and_scope_result_2026_07_07.md` |
| 1 | Label and high-stakes claim inventory | `docs/plans/bgs_d447_phase_01_label_claim_inventory_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_01_label_claim_inventory_result_2026_07_07.md` |
| 2 | Derivation and assumption audit | `docs/plans/bgs_d447_phase_02_derivation_assumption_audit_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_02_derivation_assumption_audit_result_2026_07_07.md` |
| 3 | Math-code alignment audit | `docs/plans/bgs_d447_phase_03_math_code_alignment_audit_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_03_math_code_alignment_audit_result_2026_07_07.md` |
| 4 | TeX repair and enhancement | `docs/plans/bgs_d447_phase_04_tex_repair_enhancement_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_04_tex_repair_enhancement_result_2026_07_07.md` |
| 5 | PDF readback and final close | `docs/plans/bgs_d447_phase_05_pdf_readback_final_close_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_05_pdf_readback_final_close_result_2026_07_07.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can MathDevMCP diagnose and help repair final-report weaknesses in D446, yielding a materially improved D447 committee report? |
| Baseline/comparator | D446 final report package in `docs/AIpostdoc/finalBGS/`. |
| Primary pass criterion | D447 PDF/text extract exists and materially improves reader-facing scientific explanation without overclaiming. |
| Veto diagnostics | Missing baseline, failed MathDevMCP inspection, audit-as-proof promotion, unsupported final claims, TeX build failure, stale text extract, unrelated dirty work changed. |
| Explanatory diagnostics | Label counts, search hits, audit row counts, local fallback review status, build warnings. |
| Not concluded | Final BGS truth, exact replication, exact OBC validation, same-object Appendix I-L replication, upstream pydsge patch, or committee acceptance. |
| Artifacts | Plans/results, ledger, review bundles, D447 audit files, D447 TeX/PDF/text extract. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| D446 as baseline | User and committed finalBGS package | It is the report to enhance | Wrong baseline | File existence and label check | Reviewed |
| MathDevMCP diagnostics | User request and MCP surface | Tools map to derivation, claim, and code-audit needs | Diagnostics overpromoted | Nonclaim boundary in every phase | Reviewed |
| Local Codex fallback review | Claude blocked by external-disclosure policy | Helps catch plan flaws without disclosure | Weaker than external review | Fallback review record | Reviewed |
| TeX/PDF material delta | Project AGENTS rule | Artifact files alone do not count | Fake progress | Diff and readback checks | Reviewed |

## Skeptical Plan Audit

Before each phase, Codex must check:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the phase question.

If material flaws appear, patch the current subplan and rerun focused review
before execution.

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, append ledger entry.
2. `EXECUTE_MINIMAL`: run visible commands only in this conversation.
3. `ASSESS_GATE`: compare outputs to phase criterion and write result artifact.
4. `PASS_REVIEW`: use local Codex fallback review for material plan/result
   gates. Do not retry Claude for D447 private workspace content.
5. `REPAIR_LOOP`: patch fixable blockers and rerun focused checks.
6. `ADVANCE_OR_STOP`: advance after gate pass or write blocker handoff.

## Blocked Claude Review Command

```bash
bash /home/chakwong/python/claudecodex/scripts/claude_review_gate.sh \
  --cwd /home/chakwong/python/DynareMCP \
  --review-name bgs-d447-mathdevmcp-plan-review \
  --bundle /home/chakwong/python/DynareMCP/docs/reviews/bgs_d447_mathdevmcp_plan_review_bundle_2026_07_07.md \
  --probe-timeout 90 \
  --timeout-seconds 180 \
  --max-retries 1 \
  --allow-bounded-fallback
```

The command was rejected by external-disclosure policy. This runbook records
the rejection and replaces all D447 material review gates with local Codex
fallback review. It does not authorize prompt redesign or retry against Claude.

## Human-Required Stop Conditions

Stop if continuing would require:

- a project-direction decision not already in the reviewed plan;
- package installation, network fetch, credentials, or
  environment setup;
- destructive git or filesystem action;
- changing pass/fail criteria after seeing results;
- modifying unrelated dirty work;
- continuing after local fallback review and Codex supervisor review do not
  converge after five repair rounds.

## Final Visible Handoff

When execution completes or stops, write:

- final phase reached;
- final status;
- result artifacts;
- external-disclosure blocker record and local fallback review trail;
- checks actually run;
- unresolved blockers;
- what was not concluded;
- safest next human decision, if any.
