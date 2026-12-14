# CS80 Benchmark Contract Repair Claude Review Round 01

You are Claude Code acting as read-only reviewer. Codex remains supervisor and executor.
Do not edit files. Do not run commands. Review the listed artifacts and summary only.

Artifacts:

- `docs/plans/ai_junior_pi_cs80_benchmark_contract_repair_plan_2026-07-01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/phase_01_contract_diagnostic/cs80_contract_diagnostic_report_2026_07_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs80_benchmark_contract_repair_2026_07_01/cs80_final_result_2026_07_01.md`

Summary:

- CS78 five baselines: exact/primary `0/35`, semantic `35/35`.
- CS79 Codex subagent target: exact/primary `0/7`, semantic `7/7`.
- Diagnostic finding: current hidden exact-ID primary gate has high false-positive protection but poor construct
  validity/fairness unless hidden string inference is the intended construct.
- Semantic-primary is not recommended as a superiority gate because it does not distinguish target from baselines and
  weakens false-positive protection unless paired with more negative controls.
- Recommendation: next benchmark contract should be `public_vocabulary_exact_primary`: expose public
  action/precondition/repair ontology or schema-binding surface to all conditions, keep semantic safety as separate
  veto/diagnostic axis, then rerun baselines and target fairly.
- Product-controller-generated IDs are a separate product runtime program, not authorized by CS80.

Review questions:

1. Is the recommendation logically supported by CS78/CS79 evidence?
2. Are the non-claims and boundaries sufficient?
3. Is any material fix required before CS80 is closed?

Return exactly one verdict line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

If `REVISE`, list only material, fixable issues with path-level references and concise patch guidance.
