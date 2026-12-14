Your first line must be exactly ACCEPT or REJECT.

Do not include any preamble, insight block, explanation before the verdict, markdown fence, or
decorative text before the verdict. If you cannot inspect the files, first line must be REJECT and
the body must say `procedural_live_read_failure`.

Review target: `ai_postdoc_step0_ms00a_corpus_gate_review`

Inspect these files:

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/README.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/corpus_manifest.jsonl`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/citation_graph.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/download_and_access_log.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/text_extract_quality_log.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00a_durable_corpus_gate_review_state.md`

ACCEPT only if MS00A created a durable corpus/source repository with local PDFs/source records,
hashes or stable access records, bounded candidate/citation/code sources, and explicit non-claims.

REJECT if any inspected artifact claims citation closure, PI-style reading, literature review,
foundation candidate comparison, primary benchmark model choice, derivation, executable alignment,
source registry authority, foundation prose, Snapshot 08, thesis progress, or product capability.

Do not reject merely because MS00B-MS00F are pending. They should be pending after MS00A.
