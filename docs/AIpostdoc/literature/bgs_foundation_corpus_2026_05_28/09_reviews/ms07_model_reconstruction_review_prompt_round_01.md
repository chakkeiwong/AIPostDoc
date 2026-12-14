You are Claude Code reviewing an AI-PostDoc BGS benchmark micro-step.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before that first-line verdict.

Target class:

```text
bgs_benchmark_micro_step_review
```

Workspace:

```text
/home/chakwong/python/DynareMCP
```

Review only MS07 local model reconstruction. Do not certify thesis progress, foundation prose,
literature-review prose, Snapshot 08, executable validation, benchmark completion, or reusable
AI-PostDoc product capability.

Inspect these files:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_model_reconstruction_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/model_reconstruction.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms06_derivation_obligation_ledger_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/executable_code_registry.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
```

Reject unless all are true:

- `model_reconstruction.md` is a real model reconstruction from accepted substrate, not merely a table, source registry, equation anchor list, or governance artifact.
- It uses the accepted 106-unit substrate, including the GK2013 explanatory delta.
- It reconstructs the constrained-bank QE mechanism coherently: household SDF, bank balance sheet, net-worth timing, banker value, incentive constraint, bank SDF/Omega, spread FOCs, leverage/portfolio restriction, aggregate net worth, LSAP balance sheet, purchase-effect inequality, household arbitrage limits, and minimal DSGE/NK closure.
- It keeps GK2013 as the primary foundation and does not let SW, BGS, OBC/EnKF/pydsge, posterior, or method rows replace the primary economic benchmark.
- It explicitly preserves the no-run/static-code boundary.
- It does not create or authorize foundation prose, thesis prose, Snapshot 08, pydsge/Dynare/posterior/MCMC/HMC/likelihood jobs, benchmark-completion claims, or product-capability claims.
- It is sufficient to support the next local frontier only if accepted: `MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_FROM_ACCEPTED_RECONSTRUCTION`.

Reject if any fake-progress mode remains:

```text
source_registry_substituted_for_model_reconstruction
equation_ids_substituted_for_mechanism
generic_dsge_story_not_GK2013_reconstruction
SW_BGS_method_rows_displace_primary_foundation
static_alignment_overclaimed_as_executable_validation
MS07_acceptance_overclaimed_as_foundation_or_thesis_progress
```

If you accept, include exactly this scope line:

```text
Certification: MS07_MODEL_RECONSTRUCTION_ACCEPTED_LOCAL_MICRO_STEP_ONLY
```

If you reject, give concrete required patches and cite the file paths/sections that caused rejection.
