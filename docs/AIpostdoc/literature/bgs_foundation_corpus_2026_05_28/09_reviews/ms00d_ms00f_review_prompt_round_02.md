# Claude Review Prompt: MS00D-MS00F Foundation Choice, Derivation, Alignment Round 02

Your previous response was invalid because it put an insight/preamble before the verdict and reported a procedural read failure.

Output rule:

- The first character of your response must be `A` or `R`.
- First line must be exactly `ACCEPT` or `REJECT`.
- No insight block.
- No preamble.
- If live file inspection fails, first line must be `REJECT` and second line must be exactly `procedural_live_read_failure`.

File-reading instruction:

- These are Markdown, JSONL, YAML, and Python text files.
- Read them with ordinary text/shell reads such as `cat`, `sed`, `rg`, or equivalent.
- Do not use PDF/page-read tools.
- Do not use wildcard expansion in a tool call; inspect the explicit filenames below.

Review target: `ai_postdoc_bgs_step0_ms00d_ms00f_review`

Repo root: `/home/chakwong/python/DynareMCP`

Inspect these files exactly:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00b_citation_closure_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00c_pi_reading_notes_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00c_claude_review_rounds/ms00c_round_03_accept.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/sw2007_ecbwp722_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gk2013_ijcb_qe123_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gk2011_jme_unconventional_policy_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/gi2015_occbin_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/boehl_strobel_2020_zlb_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/boehl_2021_obc_pi_reading_note.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_candidate_comparison.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/primary_benchmark_model_choice.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00d_ms00f_review_state.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_qe_bgs_readme.md
```

Reject unless the artifacts close these loopholes:

- no unique primary benchmark model;
- BGS target paper treated as the primary foundation;
- SW2007 treated as sufficient foundation despite no QE/banks;
- method papers treated as economic foundations;
- derivation notes are only equation anchors with no model reconstruction;
- derivation ledger pads equations to chase 100-200 count;
- Step 0 falsely claims full 100-200 foundation readiness;
- no static code alignment or precise no-run certificate;
- code alignment ignores forbidden pydsge/MCMC/posterior/long likelihood paths;
- artifacts claim literature review completion, thesis progress, Snapshot 08, executable success, or empirical validity.

Accept only if:

- the primary benchmark choice is coherent and source-grounded;
- extension and method layers are separated;
- the derivation notes provide a meaningful GK2013 benchmark spine before BGS extensions;
- the derivation ledger has non-padding reasons and honest readiness boundary;
- the no-run certificate precisely names inspected code, blockers, forbidden commands/jobs, and next unblocker;
- the review state preserves the next frontier: junior-PI BGS review/proposal memo.

If rejecting substantively, give concrete file-specific repair instructions.
