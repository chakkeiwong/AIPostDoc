You are Claude Code reviewing the repaired pre-prose gold-standard comparator for AI-PostDoc BGS MS08.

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

This is round 02 after a valid round 01 rejection. Inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/gold_standard_foundation_chapter_comparator.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/gold_standard_comparator_round_01_reject.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gk2013_ijcb_qe123_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/canonical_source_registry.md
```

Reject unless all are true:

- The comparator is grounded in actual named GK2013 Sections 2-3, not an invented generic standard.
- It uses GK2013 appropriately because GK2013 is selected primary foundation for BGS.
- It extracts actionable MS08 standards for motivation, block order, citation density, derivation explanation, notation introduction, source-equation traceability, code/no-run correspondence, extension hygiene, and anti-registry substitution.
- It explicitly says comparator acceptance does not certify MS08 reader-facing prose, human-readable foundation exposition, thesis progress, Snapshot 08, executable validation, benchmark completion, or product capability.
- It hard-vetoes generic textbook prose/source-free paraphrase, source-registry substitution, and SW/BGS/method displacement of GK2013 in comparator ordering/exposition priority/benchmark tone.

If accepted, include exactly:

```text
Certification: GOLD_STANDARD_COMPARATOR_ACCEPTED_AS_MS08_PRE_PROSE_SUBSTRATE_ONLY
```

If rejected, give concrete required patches.
