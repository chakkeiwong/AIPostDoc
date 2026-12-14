# Claude Review Prompt: MS00D-MS00F Foundation Choice, Derivation, Alignment

Output rule:

- First line must be exactly `ACCEPT` or `REJECT`.
- No preamble.
- If live file inspection fails, first line must be `REJECT` and second line must be `procedural_live_read_failure`.

Review target: `ai_postdoc_bgs_step0_ms00d_ms00f_review`

Repo root: `/home/chakwong/python/DynareMCP`

Inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00b_citation_closure_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00c_pi_reading_notes_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms00c_claude_review_rounds/ms00c_round_03_accept.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/*.md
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

If rejecting, give concrete file-specific repair instructions.
