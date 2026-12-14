# BGS D429 Visible Gated Overnight Execution Runbook

Date: 2026-07-05 HKT

Status: `VISIBLE_EXECUTION_RUNBOOK_LAUNCHABLE_WITH_CODEX_FALLBACK_REVIEW`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude Opus max effort is a read-only reviewer only.

This runbook is for visible, recoverable execution inside the current
conversation. It must not launch detached or nested agents. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

If detached overnight execution is later desired, write a separate detached
supervisor plan and ask for explicit approval.

## Program

Master program:

- `docs/plans/bgs_d429_final_replication_gap_closure_master_program_2026_07_05.md`

Execution ledger:

- `docs/plans/bgs_d429_visible_execution_ledger_2026_07_05.md`

Stop handoff:

- `docs/plans/bgs_d429_visible_stop_handoff_2026_07_05.md`

Review bundle:

- `docs/reviews/bgs_d429_master_program_review_bundle_2026_07_05.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 0 | final target contract | `docs/plans/bgs_d429_phase_00_final_target_contract_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase00_result.md` |
| 1 | code evidence freeze | `docs/plans/bgs_d429_phase_01_code_evidence_freeze_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase01_result.md` |
| 2 | final surface authority | `docs/plans/bgs_d429_phase_02_final_surface_authority_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase02_result.md` |
| 3 | pydsge-Dynare matching | `docs/plans/bgs_d429_phase_03_pydsge_dynare_matching_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase03_result.md` |
| 4 | posterior and ridge resolution | `docs/plans/bgs_d429_phase_04_posterior_ridge_resolution_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase04_result.md` |
| 5 | synthetic recovery | `docs/plans/bgs_d429_phase_05_synthetic_recovery_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase05_result.md` |
| 6 | Appendix I--L routes | `docs/plans/bgs_d429_phase_06_appendix_i_l_routes_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase06_result.md` |
| 7 | published-results dossier | `docs/plans/bgs_d429_phase_07_published_results_dossier_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase07_result.md` |
| 8 | OBC/effect-size treatment | `docs/plans/bgs_d429_phase_08_obc_effect_size_treatment_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase08_result.md` |
| 9 | final report rewrite | `docs/plans/bgs_d429_phase_09_final_report_rewrite_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase09_result.md` |
| 10 | hostile review and final audit | `docs/plans/bgs_d429_phase_10_hostile_review_final_audit_subplan_2026_07_05.md` | `.../bgs_d429_final_replication_gap_closure_2026_07_05/d429_phase10_final_audit.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the D428 restricted BGS reconstruction be upgraded into a final BGS replication package, or must it close as a blocker-certified package? |
| Baseline/comparator | D428 report and audit, current package-local pydsge/Dynare artifacts, official RES paper/appendix, public author code/output. |
| Primary pass criterion | All final code/report/scientific gates pass, or every remaining lane has a true blocker certificate. |
| Veto diagnostics | Final-BGS claim without final surface/code/posterior/published-result evidence; OBC exactness overclaim; appendix same-object overclaim; posterior convergence overclaim; stale report not rebuilt. |
| Explanatory diagnostics | Local grep/readback checks, source/code inventories, bounded likelihood diagnostics, bounded sampler/synthetic checks, Claude review comments. |
| Not concluded | No final-BGS pass, no paper-error claim, no exact OBC validation, no posterior convergence, no source edits, and no runtime authorization unless the relevant phase passes its own gate. |
| Artifacts | Master program, phase subplans/results, ledger, review bundles/logs, final report/PDF/text extract, code inventories. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| D428 restricted report as baseline | D428 result | It is the current coherent submission object | Treating it as final replication | Phase 00 target contract | baseline |
| Claude Opus max effort review | PI instruction and review-gate guide | Needed for material plan/boundary review | Claude unavailable or prompt too broad | review-gate probe and compact bundle | reviewed default after gate passes |
| visible execution | template and user desire to avoid false stops | Keeps supervisor accountable in current conversation | Long commands may flood output | quiet visible execution pattern | reviewed default |
| package-local variants only until runtime gate | prior BGS policy | Avoids damaging source evidence | Claims become non-reproducible if artifacts drift | Phase 01 inventory/hash check | baseline |
| final-replication claim requires all gates | scientific evidence discipline | Prevents D428 restricted pass from being overclaimed | Agent marks goal complete too early | Phase 10 hostile audit | reviewed target |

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

If the audit finds a material flaw, patch the relevant subplan or write a
blocker note before executing.

## Quiet Visible Execution Pattern

For commands with large output, predeclare log paths and redirect full output
to logs. Print only exit status, key artifact paths, pass/fail fields, and
bounded failure tails. Logs are evidence; chat is not the log sink.

## Visible State Machine

For each phase:

1. `PRECHECK`: read subplan, confirm prerequisites, restate evidence contract,
   append ledger entry.
2. `EXECUTE_MINIMAL`: run only commands needed to answer the phase question.
3. `ASSESS_GATE`: compare outputs to pass/veto diagnostics, write phase result.
4. `PASS_REVIEW`: submit material result/subplan/final decision to Claude
   read-only review through `claude_review_gate.sh`.
5. `REPAIR_LOOP`: if fixable, patch visibly, rerun focused checks, and re-review.
   Stop after five Claude review rounds for the same blocker.
6. `ADVANCE_OR_STOP`: advance only after the current gate passes. Stop and write
   handoff if a human-required blocker appears.

Status/progress questions are not stop actions. When the PI asks for status,
why execution stopped, or whether the plan is finished, answer the question in
bounded form and then resume the active safe frontier unless the PI explicitly
requests a pause, stop, or redirection.

## Claude Review Command

Use compact bundles only. Standard command:

```bash
bash /home/chakwong/python/claudecodex/scripts/claude_review_gate.sh \
  --cwd /home/chakwong/python/DynareMCP \
  --review-name bgs-d429-master-program-review \
  --bundle /home/chakwong/python/DynareMCP/docs/reviews/bgs_d429_master_program_review_bundle_2026_07_05.md \
  --model opus \
  --effort max \
  --probe-effort low \
  --probe-timeout 90 \
  --timeout-seconds 180 \
  --max-retries 1 \
  --allow-bounded-fallback
```

Record `REVIEW_STATUS`, `VERDICT`, `RUN_DIR`, and `SUMMARY_JSON`.

If review status is `probe_timeout` or `transport_down`, run no further Claude
review in that phase. Record Claude unavailable and run a fresh Codex hostile
review.

Current review status, 2026-07-05: Claude review is unavailable for launch and
early material gates. The formal review gate did not receive escalation approval
before timeout, the first narrow worker probe did not return `OK` within the
90-second probe window, and a second 120-second tiny probe also timed out. The
launch path is therefore Codex hostile fallback review until a later tiny probe
returns `OK`.

If status is `timeout` or `no_verdict` after probe success, redesign the prompt
and compact bundle once. If the second prompt still fails, use Codex hostile
review and record that Claude was alive but the material prompt failed.

## Human-Required Stop Conditions

Stop if continuing would require:

- project-direction decision not already in the reviewed plan;
- package installation, credentials, private access, broad clone, or unusually
  large download;
- destructive git/filesystem action;
- source YAML/data/model edits;
- unbounded MCMC/posterior or long runtime not approved by a phase gate;
- changing pass/fail criteria after seeing results;
- publication/submission action;
- continuing after Claude and Codex do not converge after five review rounds.

## Final Visible Handoff

When execution completes or stops, write:

- final phase reached;
- final status;
- result artifacts;
- Claude/Codex review trail;
- checks actually run;
- unresolved blockers;
- what was not concluded;
- safest next senior-PI decision if any.
