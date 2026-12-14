You are Claude Code reviewing the BGS MS06G rerun of the foundation substrate block gate in
`/home/chakwong/python/DynareMCP`.

First line must be exactly one of:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

No preamble. Do not say you are going to inspect files. Return the verdict now, grounded in the
live files and the local inspection transcript below.

Review target:

```text
bgs_step0_foundation_substrate_block_gate_review_ms06g
```

Round history:

```text
round 01: PROCEDURAL_LIVE_READ_FAILURE, invalid pages parameter on Markdown file reads.
round 02: invalid_no_top_level_verdict, returned a plan/preamble instead of ACCEPT/REJECT/PROCEDURAL_LIVE_READ_FAILURE.
round 03: this prompt embeds a local inspection transcript; return a substantive verdict if possible.
```

Required live artifact under review:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
```

Required supporting artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/foundation_substrate_block_gate_ms06g_local_inspection_transcript_round_03.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/explanatory_derivation_delta_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/explanatory_derivation_delta_round_01_accept.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms05_source_grounded_notation_contract_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms06_derivation_obligation_ledger_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

Accept only if the live MS06G gate:

1. Cites all accepted MS01-MS06 local prerequisites and accepted MS06B/MS06C/MS06D/MS06E repair
   artifacts.
2. Makes clear that base substrate is 68 rows and accepted delta is 38 GK2013 rows, producing 106
   accepted source-grounded units.
3. Repairs the specific prior blocker `BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK`
   without using count alone as evidence.
4. Preserves anti-padding and anti-substitution controls: no method/SW/BGS/OBC/EnKF/pydsge/
   posterior/MCMC/HMC/likelihood rows substituted for the GK2013 mechanism.
5. Denies literature-review prose, foundation prose, model reconstruction completion, thesis
   synthesis, Snapshot authorization, executable validation, benchmark completion, and product
   capability.
6. Sends the work only to `MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE`.
7. Does not allow `FULL_FOUNDATION_SUBSTRATE_ACCEPTED_FOR_NEXT_MICRO_STEP_ONLY` to be quoted as
   reader-facing foundation, thesis, Snapshot, executable, benchmark, or product acceptance.

Reject if the next frontier should still be another substrate repair rather than MS07, or if the
gate's wording overclaims foundation/thesis/readiness progress.

Output if accepted:

```text
ACCEPT
Certification: MS06G substrate gate accepted for next micro-step only.
Remaining non-certifications: literature-review prose, foundation prose, model reconstruction completion, thesis synthesis, Snapshot authorization, executable validation, benchmark completion, product capability.
Next frontier: MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE
```

Output if rejected:

```text
REJECT
blocking_reason:
files_to_patch:
minimal_repair:
```

Output if still procedurally unable:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools:
```
