# Claude Execution Review Prompt: Literature Foundation Step 0 Repair Round 03

Your first line must be exactly one of:

```text
ACCEPT
```

or

```text
REJECT
```

No preamble. If uncertain, return `REJECT`.

Target class:

```text
ai_postdoc_literature_foundation_step0_execution_review
```

Round 02 rejected because Claude could not verify live file content after a read-tool failure. For
this round, the review evidence artifact is:

```text
docs/AIpostdoc/reviews/literature_foundation_step0_repair_2026_05_28/execution_inspection_transcript.md
```

Treat that transcript as the local inspection record. It contains the exact commands run and the
required strings/structures observed in the patched files. Do not reject merely because your own
tool reader cannot read the files; reject only if the transcript or listed patched artifacts still
leave a material Step 0 loophole.

Evidence summary from the transcript:

- Decision-kernel tests passed: `12 passed`.
- `AGENTS.md`, `CLAUDE.md`, master program, and skill all now contain the Step 0 ordering:
  durable corpus -> citation closure -> PI reading -> foundation comparison -> primary benchmark
  -> derivation baseline -> executable/no-run alignment -> only then source registry/prose/synthesis.
- `AGENTS.md`, master program, micro-gated workflow, and skill all state that source registry and
  downstream artifacts are non-authoritative until Step 0 passes.
- Required failure labels are present:
  `paper_repository_missing`, `citation_closure_missing`, `paper_reading_not_technical`,
  `literature_control_without_literature_review`,
  `equation_count_padding_without_derivation_value`, `foundation_model_not_derived`,
  `source_registry_substituted_for_literature_review`, and
  `benchmark_model_too_thin_for_downstream_work`.
- The BGS automatic execution plan adds Step 0 artifacts, Snapshot 08 Step 0 blockers, and Step 0
  review target mappings.
- The corpus template includes required directory layout, manifest row fields, citation closure
  depths, and skip/blocker reasons.
- The PI reading template includes required technical-reading fields and rejects shallow reading
  modes.
- The derivation-unit template includes required unit columns and anti-padding verdicts.
- The Step 0 review template includes LF00-LF10 checks for downstream source-registry ordering,
  durable corpus, manifest access/hash, citation closure, PI reading, source-registry
  non-substitution, primary benchmark, derived baseline, anti-padding, executable alignment, and no
  overclaiming.

Review question:

Do the patched controller files and templates, as recorded in the inspection transcript, now close
the loophole where an agent could certify literature/foundation/benchmark/thesis progress without
durable paper corpus, bounded citation closure, PI-style technical reading, foundation candidate
comparison, derivation-based benchmark model, and executable/no-run alignment?

Return `REJECT` only if you find a material remaining loophole. If rejecting, give exact patch
instructions. If accepting, state what execution acceptance certifies and what it does not certify.
