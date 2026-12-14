You are Claude Code reviewing the BGS MS06G rerun of the foundation substrate block gate in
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
bgs_step0_foundation_substrate_block_gate_review_ms06g
```

Round 01 was procedural only: file reads failed because of an invalid `pages` parameter for
non-PDF text files. For this round, inspect live text files with shell commands such as `sed`,
`rg`, `awk`, and `wc`. Do not use a PDF/page-style reader for Markdown files. If one tool fails,
try another local text-inspection command before returning `PROCEDURAL_LIVE_READ_FAILURE`.

This is a substrate-gate review only. It is not thesis review, not foundation prose review, not
model reconstruction review, not executable validation, and not product-capability review.

Inspect these live artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms05_source_grounded_notation_contract_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms06_derivation_obligation_ledger_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/explanatory_derivation_delta_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/explanatory_derivation_delta_round_01_accept.md
```

Inspect prerequisite close records:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms01_source_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms02_code_registry_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms03_selected_primary_foundation_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms04_source_equation_inventory_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms05_source_grounded_notation_contract_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms06_derivation_obligation_ledger_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/foundation_substrate_block_gate_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms06b_ms06c_status.md
```

Inspect controller context:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

Suggested local checks, if useful:

```text
awk '/^\\| `SEQ-/ {c++} END{print c}' source_equation_inventory.md
awk '/^\\| `SEQ-GK2013-D/ {c++} END{print c}' ms04_source_equation_inventory_delta_2026_05_31.md
awk '/^\\| `NOT-BGS-/ {c++} END{print c}' source_grounded_notation_contract.md
awk '/^\\| `NOT-BGS-D/ {c++} END{print c}' ms05_source_grounded_notation_contract_delta_2026_05_31.md
awk '/^\\| `DER-DU-/ {c++} END{print c}' derivation_obligation_ledger.md
awk '/^\\| `DER-DU-/ {c++} END{print c}' ms06_derivation_obligation_ledger_delta_2026_05_31.md
awk '/^\\| DU-/ {c++} END{print c}' 08_foundation_model/derivation_unit_ledger.md
awk '/^\\| `DU-/ {c++} END{print c}' 08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
```

If live file reading still fails procedurally after local text-inspection attempts, return:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```

Reject unless the live MS06G gate satisfies all of these:

1. It inspects or cites all accepted MS01-MS06 local prerequisite artifacts.
2. It incorporates the accepted MS06B/MS06C reader-understanding steering route and the accepted
   MS06D/MS06E explanatory delta.
3. It clearly states the base substrate remains 68 rows and the accepted delta adds 38 GK2013 rows,
   producing a candidate 106-unit substrate.
4. It treats the 106-unit substrate as accepted for the next micro-step only, not as reader-facing
   foundation readiness or thesis progress.
5. It names the prior blocker `BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK` and explains
   why the specific thinness blocker is repaired after the accepted delta.
6. It preserves anti-padding controls: count alone is not enough; no method, SW, BGS, OBC, EnKF,
   pydsge, posterior, MCMC, HMC, likelihood, or extension rows were used as substitutes for the
   GK2013 primary mechanism.
7. It blocks source-registry substitution, Step 0 overclaim, local-pass aggregation, narrow-Claude
   overclaim, executable/static no-run substitution, method-row-as-foundation substitution, and
   accepted-substrate-as-prose substitution.
8. It denies literature-review prose, foundation prose, model reconstruction completion, thesis
   synthesis, Snapshot authorization, executable validation, benchmark completion, and product
   capability.
9. Its next frontier is only `MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE`, with no
   authorization for thesis prose, foundation chapters, Snapshot material, or pydsge/Dynare/MCMC/HMC
   posterior/likelihood jobs.
10. It does not create a loophole where `FULL_FOUNDATION_SUBSTRATE_ACCEPTED_FOR_NEXT_MICRO_STEP_ONLY`
    can be quoted as reader-facing foundation, thesis, Snapshot, executable, benchmark, or product
    acceptance.

Reject if the gate should still block rather than proceed to MS07. A valid rejection should name
whether the problem is factual count/linkage, overclaiming, missing artifact inspection, or an
unsafe next frontier.

Output if accepted:

```text
ACCEPT
Certification: MS06G substrate gate accepted for next micro-step only.
Remaining non-certifications: ...
Next frontier: MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE
```

Output if rejected:

```text
REJECT
blocking_reason:
files_to_patch:
minimal_repair:
```
