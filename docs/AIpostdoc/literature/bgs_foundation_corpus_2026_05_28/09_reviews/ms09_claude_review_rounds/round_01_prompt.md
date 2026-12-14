You are Claude Code reviewing an AI-PostDoc BGS benchmark micro-step.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before the first-line verdict.

Target class:

```text
bgs_ms09_project_extension_map_review
```

Review the actual project extension map, not only the governance wrappers.

Inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09_project_extension_map_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/project_extension_map.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms08_foundation_exposition_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_chapters.tex
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/model_reconstruction.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/selected_primary_foundation.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms05_source_grounded_notation_contract_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms06_derivation_obligation_ledger_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md
```

Reject unless all are true:

- `project_extension_map.md` is understandable as a BGS-to-GK2013 bridge without requiring the
  reader to reconstruct the governance history.
- It keeps GK2013 as the primary foundation and treats SW, BGS, GK2011, OBC/OccBin, Boehl methods,
  EnKF, pydsge, posterior, likelihood, MCMC, HMC, and code evidence as extension or boundary
  layers.
- It maps all major BGS extension families: composition claim, bank block, SW macro backbone,
  policy/ZLB/QE processes, liquidity injections, QE/Fed-balance observables, shock processes,
  OBC/ZLB method, filtering/posterior path, and headline empirical QE/marginal-cost claim.
- Each mapping row has a foundation anchor or explicit boundary/gap, source-equation evidence,
  derivation/linkage evidence, and static code/no-run evidence where code is relevant.
- It identifies real gaps instead of hiding them, especially no direct GK2013 code, liquidity as a
  project-specific extension, OBC/ZLB no-run, posterior/no-run, and incomplete SW/BGS derivation.
- It does not treat source registry rows, equation anchors, static YAML, or no-run certificates as
  thesis progress, executable validation, benchmark completion, or product capability.
- It creates no Snapshot 08 material, no thesis synthesis, no pydsge/Dynare run, and no
  posterior/likelihood/MCMC/HMC claim.

Reject if any fake-progress mode remains:

```text
source_registry_substituted_for_extension_mapping
extension_map_without_foundation_anchors
BGS_target_substituted_for_primary_GK2013_foundation
SW_or_method_rows_displace_constrained_bank_QE_mechanism
static_alignment_overclaimed_as_executable_validation
generic_future_work_list_substituted_for_project_claim_mapping
extension_gaps_hidden_by_vague_prose
MS09_acceptance_overclaimed_as_thesis_snapshot_benchmark_or_product_progress
```

If accepted, include exactly this scope line:

```text
Certification: MS09_PROJECT_EXTENSION_MAP_ACCEPTED_LOCAL_ONLY
```

If rejected substantively, give concrete required patches with file paths/sections. If you cannot
inspect the evidence because of a read/tool failure, say `procedural_live_read_failure` and do not
give a substantive rejection.
