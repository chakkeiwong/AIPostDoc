# Claude Review Prompt: BGS Line-64 C.75 Layout Quarantine

You are a bounded reviewer. Do not edit files. Review only whether the Codex patch is logically
faithful, non-overclaiming, and useful for the BGS reconstruction plan.

## Review Target

Primary artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/line64_c75_pdf_layout_reinspection_2026_06_08.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/no_run_model_file_planning_document_2026_06_08.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/source_static_model_file_readiness_gate_2026_06_08.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/row_level_source_static_candidate_spine_model_planning_table.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/jpi_bgs_path_a_line64_layout_reinspection_record_2026_06_08.md
```

Plan/control surfaces:

```text
docs/plans/bgs_historical_predecessor_baseline_and_mod_selection_plan_2026_06_07.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/predecessor_derivation_workplan.md
docs/AIpostdoc/reset_memos/junior_pi_autonomy_microstep_failure_memo_2026_06_08.md
```

Evidence:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/00_seed_papers/bgs_qe_primary.pdf
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_c75_page_layout_evidence-057.png
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

## Question

Does the patch correctly change line 64 from a vague `C.75 layout hazard` into an explicit two-branch
quarantine:

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L64-B_PRINTED_C75_POSITIVE_RD_LAG
```

without overclaiming source correctness, executable readiness, model correctness, or thesis
progress?

## Required Review Checks

1. Inspect the primary artifact and enough source/code evidence to verify the stated sign conflict.
2. Check that the plan/gate documents do not authorize `.mod` creation, YAML edits, pydsge/Dynare,
   empirical replication, or thesis/final-PDF claims.
3. Check that the next frontier is coherent and not another micro-step stop.
4. Identify any blocking defect that would make the branch quarantine misleading or unsafe.

## Verdict Format

Start with exactly one of:

```text
ACCEPT
REJECT
```

Then give:

```text
blocking_findings:
nonblocking_findings:
required_repairs_if_reject:
summary:
```

Keep the review concise and concrete, with file references.
