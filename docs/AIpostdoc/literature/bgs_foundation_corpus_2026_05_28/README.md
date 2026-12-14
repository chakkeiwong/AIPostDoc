# BGS Foundation Corpus

Date: 2026-05-28
Gate: `durable_literature_and_foundation_corpus_gate`
Status: `ACCEPT_MS00A_ONLY`

## Scope

This corpus is the Step 0 durable paper/source repository for the BGS benchmark lane. It is not a
literature review, not a PI-style reading-note package, not a foundation candidate comparison, not
a benchmark derivation, and not thesis prose.

Downstream gates remain pending:

```text
citation_closure_gate
PI_style_technical_reading_notes_gate
foundation_candidate_comparison_gate
primary_benchmark_model_choice_gate
derivation_based_baseline_model_gate
executable_or_no_run_alignment_gate
```

Source registry, foundation prose, and Snapshot 08 remain non-authoritative until those gates pass.

## Layout

```text
00_seed_papers/
01_primary_foundation_candidates/
02_citation_closure/
03_code_and_replication_sources/
04_text_extracts/
05_pi_reading_notes/
06_equation_inventory/
07_derivation_notes/
08_foundation_model/
09_reviews/
```

## Contents

The corpus currently contains:

- 1 BGS seed paper PDF;
- 6 primary foundation candidate PDFs;
- 8 citation-closure PDFs;
- BGS local replication witnesses and bounded public code/source records;
- text extracts for available PDFs;
- manifest, citation-graph scaffold, download/access log, and MS00A review state.

## Non-Claims

- No paper is counted as technically read.
- No citation closure is complete.
- No foundation candidate is selected.
- No displayed equation or derivation unit is accepted.
- No source registry or thesis synthesis is authorized.
- No pydsge, MCMC, HMC, posterior, long likelihood, install, clone, commit, or push was run.

## Known Quality Notes

- `bernanke_gertler_gilchrist_1999_financial_accelerator.pdf` is durable, but the `pdftotext`
  extract is unusable/scanned-like and only 75 bytes. Later PI-style reading must inspect the PDF
  directly or obtain a better text source before counting it as read.
- Several early URL attempts returned HTML rather than PDFs. Those files were preserved under
  `09_reviews/` as audit evidence and are not counted as source PDFs.
- Text extracts are convenience witnesses only. They are not equation truth and do not satisfy
  PI-style technical reading.

## Next Frontier

After MS00A review:

```text
citation_closure_gate
```

The next gate should turn `citation_graph.md` from a scaffold into a bounded citation-closure
artifact with row-level include/skip/blocker reasons.
