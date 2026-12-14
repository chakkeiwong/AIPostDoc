You are Claude Code reviewing an AI-PostDoc BGS Step 0 micro-step.

First line must be exactly ACCEPT or REJECT. No preamble.

Review target: `ai_postdoc_bgs_ms00b_citation_closure_gate`

Inspect the actual files:

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00b_citation_closure_gate.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/citation_graph.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/corpus_manifest.jsonl`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/text_extract_quality_log.md`
- representative text extracts for BGS, SW2007, GK2013, GK2011 corrected source, GI2015, Boehl-Strobel 2020, and Boehl 2021.

Reject unless MS00B:

- contains bounded depth 0/depth 1/depth 2 citation-closure rows;
- gives include/defer/skip/blocker verdicts with reasons;
- does not count a paper as read;
- does not treat source registry, titles, abstracts, or equation anchors as literature review;
- detects or blocks source-quality defects, especially wrong-paper or unusable-extract cases;
- preserves Snapshot 08/thesis prose/non-run boundaries;
- identifies a concrete MS00C technical-reading frontier.

If rejecting, name the exact gap and the smallest patch required.
