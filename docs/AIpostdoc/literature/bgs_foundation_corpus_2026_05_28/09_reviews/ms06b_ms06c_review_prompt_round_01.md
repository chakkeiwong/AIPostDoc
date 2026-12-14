You are Claude Code reviewing BGS MS06B/MS06C execution in
`/home/chakwong/python/DynareMCP`.

First line must be exactly one of:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

No preamble before the verdict.

Review target:

```text
bgs_ms06b_ms06c_reader_understanding_delta_plan_review
```

This is not thesis review, not foundation-readiness review, and not product-capability review. It
only reviews whether MS06B and MS06C are acceptable non-authoritative steering artifacts before any
MS04-MS06 explanatory delta rows are added.

Inspect these live artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms06b_reader_understanding_contract_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/reader_understanding_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms06c_explanatory_derivation_delta_plan_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/explanatory_derivation_delta_plan.md
```

Also inspect context:

```text
docs/plans/reviews/reader_understanding_controller_repair_2026_05_30/final_execution_review_status.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/templates/reader_understanding_contract_template.md
docs/AIpostdoc/templates/explanatory_derivation_delta_plan_template.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/primary_benchmark_model_choice.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
```

REJECT unless:

1. `reader_understanding_contract.md` exists before any new MS04-MS06 delta rows and is explicitly
   non-authoritative.
2. The reader-understanding contract explains the GK2013 benchmark mechanism in plain language,
   without relying on audit IDs or private governance vocabulary.
3. It identifies reader prerequisites, essential equation families, current opacity, future
   explanation paragraph map, extension boundary, educated-outsider two-minute question,
   row-count risk, veto criterion, and non-claim boundary.
4. `explanatory_derivation_delta_plan.md` exists before any new rows and depends on the contract.
5. The delta plan states the 68-unit/28-derivation-ready starting state and the
   `BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK` blocker.
6. The delta plan names the human explanation gap, not only the row deficit.
7. The proposed source-equation families prioritize primary GK2013 mechanism and closure gaps
   before SW/BGS/method rows.
8. Each proposed family has source basis, expected MS04/MS05/MS06 delta, extension boundary,
   not-padding reason, and stop/veto condition.
9. The plan blocks mechanical row-count expansion, equation padding, method-row substitution, BGS
   extension substitution, and source-registry-style ritual.
10. Both artifacts deny thesis prose, foundation prose, literature-review prose, model
    reconstruction, Snapshot authorization, executable validation, posterior/likelihood/MCMC/HMC
    work, benchmark completion, and product capability.

If ACCEPT, state this exact certification scope:

```text
MS06B_MS06C_ACCEPTED_STEERING_ONLY
```

and state the next frontier:

```text
MS04-MS06 explanatory delta expansion
```

Also state:

```text
not thesis progress
not foundation readiness
not Snapshot authorization
not executable validation
not product-capability acceptance
```

If REJECT, provide:

```text
blocking_reason:
files_to_patch:
minimal_repair:
```

If a read/tool problem prevents live inspection, use `PROCEDURAL_LIVE_READ_FAILURE` and name the
failed read/tool. Do not give a substantive verdict from memory.
