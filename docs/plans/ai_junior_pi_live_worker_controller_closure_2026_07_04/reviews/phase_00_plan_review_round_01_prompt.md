READ-ONLY REVIEW ONLY. Do not edit files, run commands, launch agents, or change state.

Codex is supervisor/executor. Claude is reviewer only.

Review this bounded continuation plan summary:

- Goal: continue from accepted local AI Junior PI `wrap-worker-output` wrapper toward supervised
  live-worker output and a minimal controller-loop skeleton.
- Proposal anchor: `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`.
- Prior baseline: `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/`.
- Prior accepted evidence: Phase 06 result says local completed-file wrapper passed; Phase 05 dummy
  matrix had 5 positive rows, 18 blocked negative classes, `I01`-`I10` pass, and provenance hash
  propagation.
- Current hard boundary: live worker/subagent has not yet produced output; sidecars are harness
  fixtures; grammar is closed and fixture-scoped; no product/benchmark/scientific/runtime claim.
- New phases:
  - 00 setup/review;
  - 01 live-worker prompt/output/finalization contract and approval packet;
  - 02 single-file live-worker smoke, or stop at approval boundary;
  - 03 four-fixture live-worker matrix, or stop at approval boundary;
  - 04 finalization protocol hardening;
  - 05 minimal controller-loop skeleton;
  - 06 benchmark/product-boundary handoff.
- Primary pass: each phase either passes its local checks or stops at a named human/model/runtime
  boundary; if live worker is executed, wrapper run must pass `validate-run-directory` with
  `I01`-`I10` and no forbidden artifacts.
- Vetoes: unauthorized live worker launch; worker writes multiple files or forbidden artifacts;
  worker claims authorization; no stable finalization; grammar broadened after seeing live output;
  wrapper gate bypassed; product/benchmark/scientific claim.
- Approval boundaries: explicit approval required before launching output-producing Codex subagent
  or Claude Code worker, using paid/model calls beyond read-only review, allowing worker writes
  outside designated run dir, package/environment setup, or runtime/model-file/YAML work.
- Claude may be used only as read-only reviewer through
  `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`; Claude cannot authorize any
  human, runtime, model-file, funding, product, or scientific boundary.
- Local validator checks all phase subplans include objective, entry conditions, required artifacts,
  checks/reviews, evidence contract, forbidden claims/actions, handoff conditions, stop conditions,
  end-of-phase procedure, local repair loop, skeptical audit, and live-worker/product/runtime
  boundary markers.
- Current local validator status before review: accepted except phase results not yet written.
- Current focused wrapper tests before review: pass.

Review bounded artifacts by path if needed:

- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/master_program.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/visible_gated_runbook.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_00_program_setup_and_review.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_01_live_worker_input_finalization_contract.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_02_single_file_live_worker_smoke.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_03_live_worker_fixture_matrix.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_04_finalization_protocol_hardening.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_05_controller_loop_skeleton.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_06_benchmark_product_boundary_handoff.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/validate_runbook.py`

Check for wrong baseline, proxy metric promoted to pass criterion, missing stop condition, unfair
comparison, hidden assumption, stale context, environment mismatch, unsupported claim, artifact
mismatch, feasibility, and boundary safety.

Findings first. End with exactly `VERDICT: AGREE` or `VERDICT: REVISE`.
