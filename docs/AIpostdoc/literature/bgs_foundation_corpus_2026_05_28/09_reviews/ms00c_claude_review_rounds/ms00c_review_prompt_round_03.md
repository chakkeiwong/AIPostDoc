# Claude Review Prompt: MS00C PI Reading Notes Gate Round 03

Output rule:

- The first character of your response must be `A` or `R`.
- The first line must be exactly `ACCEPT` or `REJECT`.
- No insight block.
- No preamble.
- No Markdown fence before the first line.
- If a tool/read failure prevents inspection, first line must be `REJECT` and second line must be exactly `procedural_live_read_failure`.

Important file-reading instruction:

- These are Markdown and JSONL text files, not PDFs.
- Inspect them with ordinary text/shell reads such as `cat`, `sed`, `rg`, or equivalent.
- Do not use a PDF/page reader or a `pages` argument.

Review target: `ai_postdoc_bgs_step0_ms00c_pi_reading_notes_review`

Repo root: `/home/chakwong/python/DynareMCP`

Inspect these files:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00b_citation_closure_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/text_extract_quality_log.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/corpus_manifest.jsonl
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/sw2007_ecbwp722_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gk2013_ijcb_qe123_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gk2011_jme_unconventional_policy_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gi2015_occbin_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/boehl_strobel_2020_zlb_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/boehl_2021_obc_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00c_pi_reading_notes_gate.md
```

Reject unless MS00C closes these loopholes:

- paper titles, abstracts, or family summaries treated as technical reading;
- equation anchors without model-block inspection;
- source registry substituted for PI reading notes;
- wrong-paper `GK2011_NBER_W15275` counted as GK2011;
- method papers substituted for the economic DSGE/QE foundation;
- missing appendix status where appendix equations matter;
- claims of literature review, foundation choice, thesis progress, Snapshot 08, executable success, pydsge, posterior, MCMC, or long likelihood;
- no explicit mapping from source claims to BGS foundation decision.

Accept only if each active MS00C source has a technical note covering:

```text
model primitives
household block or explicit non-applicability
firm/intermediary block or explicit non-applicability
policy block
constraints and timing
state/control variables
shock processes
solution/inference method
main equations read
appendix status
paper claims vs derivable implications vs unchecked empirical claims
mapping to BGS/foundation
code/replication evidence
blockers/open questions
```

If rejecting substantively, give concrete file-specific repair instructions.
