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

This is round 02. Round 01 returned `REJECT` only because file inspection failed. That is recorded
as `procedural_live_read_failure`, not substantive rejection:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_claude_review_rounds/round_01_procedural_live_read_failure.md
```

Use live file reads if available. If live reads fail again, use this local inspection transcript:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_claude_review_rounds/round_02_local_inspection_transcript.md
```

Review these artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_model_reconstruction_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/model_reconstruction.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_claude_review_rounds/round_02_local_inspection_transcript.md
```

Reject unless all are true:

- `model_reconstruction.md` is a real model reconstruction from accepted substrate, not merely a table, source registry, equation anchor list, or governance artifact.
- It uses the accepted 106-unit substrate, including the GK2013 explanatory delta.
- It reconstructs the constrained-bank QE mechanism coherently: household SDF, bank balance sheet, net-worth timing, banker value, incentive constraint, bank SDF/Omega, spread FOCs, leverage/portfolio restriction, aggregate net worth, LSAP balance sheet, purchase-effect inequality, household arbitrage limits, and minimal DSGE/NK closure.
- It keeps GK2013 as the primary foundation and does not let SW, BGS, OBC/EnKF/pydsge, posterior, or method rows replace the primary economic benchmark.
- It explicitly preserves the no-run/static-code boundary.
- It does not create or authorize foundation prose, thesis prose, Snapshot 08, pydsge/Dynare/posterior/MCMC/HMC/likelihood jobs, benchmark-completion claims, or product-capability claims.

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

If you reject substantively, give concrete required patches and cite the file paths/sections that
caused rejection. If you still cannot inspect evidence, say `procedural_live_read_failure` and do
not give a substantive verdict.
