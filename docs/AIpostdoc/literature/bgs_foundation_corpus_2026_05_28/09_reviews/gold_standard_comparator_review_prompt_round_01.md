You are Claude Code reviewing the pre-prose gold-standard comparator for AI-PostDoc BGS MS08.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before the first-line verdict.

Target class:

```text
bgs_ms08_gold_standard_comparator_review
```

Workspace:

```text
/home/chakwong/python/DynareMCP
```

Review artifact:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/gold_standard_foundation_chapter_comparator.md
```

Context artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_model_reconstruction_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/model_reconstruction.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gk2013_ijcb_qe123_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
AGENTS.md
```

Reject unless all are true:

- The comparator is grounded in an actual named external source/exemplar, not an invented generic standard.
- It uses GK2013 Sections 2-3 appropriately as the comparator because GK2013 is the selected primary foundation for BGS.
- It extracts actionable standards for MS08 reader-facing foundation exposition: motivation, block order, citation density, derivation explanation, notation introduction, source-equation traceability, code/no-run correspondence, and extension hygiene.
- It explicitly says comparator acceptance is substrate only and does not certify MS08 prose, thesis progress, Snapshot 08, executable validation, benchmark completion, or product capability.
- It blocks generic textbook prose, source-registry substitution, and SW/BGS/method displacement of GK2013.

If accepted, include exactly:

```text
Certification: GOLD_STANDARD_COMPARATOR_ACCEPTED_AS_MS08_PRE_PROSE_SUBSTRATE_ONLY
```

If rejected, give concrete required patches.
