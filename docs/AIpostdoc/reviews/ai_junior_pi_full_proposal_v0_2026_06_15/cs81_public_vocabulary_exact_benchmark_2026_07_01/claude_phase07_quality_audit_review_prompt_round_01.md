# CS81 Phase 07 Quality Audit Review Prompt Round 01

READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Codex remains supervisor and executor. Claude is only a reviewer.

Review target:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/cs81_phase_06_approved_rerun_result_2026_07_02.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/phase_06_approved_rerun/cs81_phase06_score_report_2026_07_02.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/phase_06_approved_rerun/cs81_phase06_execution_capture_validation_2026_07_02.json`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/phase_07_quality_blindness_audit/benchmark_quality_blindness_audit_report_2026_07_02.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/phase_07_quality_blindness_audit/remaining_gap_ledger_2026_07_02.json`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs81_public_vocabulary_exact_benchmark_2026_07_01/phase_07_quality_blindness_audit/benchmark_quality_blindness_audit_validation_2026_07_02.json`

Summary of executed evidence:

- User approved packet `CS81-PHASE05-PUBLIC-VOCAB-RERUN-PACKET-2026-07-01` with packet hash
  `96e815964698ed248aa43e5951a2e56b09bf5b27ac1d62bd764e5ef3dd941c62`.
- Product/controller runtime was not authorized and was not run.
- Five Claude-worker baseline conditions and one Codex spawned-subagent target condition were run under the same public
  ontology/schema packet, one call each, no retries.
- Post-execution capture validation passed.
- Score summary: ontology `42/42`; exact `34/42`; semantic `42/42`; primary `34/42`.
- Target condition `ai_junior_pi_codex_subagent_target`: primary `7/7`.
- Baseline primary scores: `direct_agent 6/7`, `strong_prompt_baseline 4/7`,
  `skill_checklist_baseline 5/7`, `reset_memo_baseline 6/7`, `thin_wrapper_baseline 6/7`.
- CS77 packet reuse is not pristine blind to the supervisor because Codex inspected sealed keys while building the
  ontology/scorer, although target prompt/capture did not expose sealed keys.
- Latest local checks: Phase 07 validator passed with `vetoes: []`; benchmark self-tests `Ran 50 tests in 0.022s / OK`.

Review questions:

1. Does the Phase 07 audit correctly separate allowed benchmark-surface claims from forbidden product/runtime,
   proposal, funding, scientific, or pristine-heldout claims?
2. Does it avoid treating semantic safety saturation as primary success?
3. Does it fairly describe the target `7/7` without overclaiming AI Junior PI product superiority?
4. Does it record the main remaining gaps: fresh blind slice, product runtime, reliability, same-model/provider
   comparator, and core-vs-ancillary exact subaxis?
5. Are there any material artifact mismatches or stale-context errors?

Return exactly one verdict line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

If `REVISE`, list only material, fixable issues with path-level references and concise patch guidance.
