# BGS Deep Forensic Coverage Audit

Date: 2026-07-07

## Verdict

```text
PHASE10_COVERAGE_AUDIT_GENERATED_DEEP_READING_REQUIRED
```

This audit enumerates the declared BGS process-history corpus and measures first-pass coverage. It does not claim the corpus has been deeply read.

## Corpus And First-Pass Coverage

- Inventory rows: 37269
- First-pass selected artifacts: 234
- First-pass selected percentage: 0.63%
- Macro buckets inferred: 21
- Phase 11 reading queue rows: 256

## Risk Flags

- `high_value_unselected`: 18 macro buckets
- `technical_strata_underselected`: 10 macro buckets
- `low_fraction_selected`: 5 macro buckets
- `result_note_dominated`: 5 macro buckets
- `unmapped_corpus_mass`: 1 macro buckets

## Highest Under-Covered Buckets

- `M13` Source-led foundation, equation, and candidate-tree lane: 19486 rows, 14 selected (0.07%), high-value unselected 3344, flags: low_fraction_selected; high_value_unselected
- `M01` Active liquidity, QE, and CBL model-design lane: 5129 rows, 12 selected (0.23%), high-value unselected 679, flags: low_fraction_selected; high_value_unselected; technical_strata_underselected
- `M09` Posterior, sampler, prior, and ridge-debugging lane: 4815 rows, 12 selected (0.25%), high-value unselected 566, flags: low_fraction_selected; result_note_dominated; high_value_unselected; technical_strata_underselected
- `M02` Appendix I-L same-object and best-reconstruction lane: 1417 rows, 12 selected (0.85%), high-value unselected 490, flags: low_fraction_selected; result_note_dominated; high_value_unselected; technical_strata_underselected
- `UNMAPPED` Unmapped or support corpus: 283 rows, 0 selected (0.00%), high-value unselected 270, flags: high_value_unselected; unmapped_corpus_mass
- `M06` Final report assembly and committee-submission lane: 448 rows, 12 selected (2.68%), high-value unselected 256, flags: high_value_unselected; technical_strata_underselected
- `M04` Dynare bridge and same-surface likelihood lane: 2669 rows, 12 selected (0.45%), high-value unselected 184, flags: low_fraction_selected; high_value_unselected; technical_strata_underselected
- `M08` OBC and lower-bound exactness/approximation lane: 635 rows, 12 selected (1.89%), high-value unselected 144, flags: result_note_dominated; high_value_unselected; technical_strata_underselected

## Interpretation

The previous V4 document is justified as an evidence-grounded expanded draft, but not as a deep forensic absorption of the full artifact universe. The strongest next move is Phase 11: read the stratified queue, log contradictions and surprises, then revise episode dossiers only where the deeper evidence changes the story.
