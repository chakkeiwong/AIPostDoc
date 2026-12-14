# Exhaustive Source Disposition Summary

Date: 2026-07-30

Status: `BOUNDED_SCREENING_COMPLETE_TECHNICAL_USE_SOURCE_GATED`

This summary accounts for every unique identity in the bounded ResearchAssistant campaign surface, every item in the seed paper's 39-reference bibliography, every work in the bounded OpenAlex citing set, and the depth-2 sources needed for equations or mechanisms. The JSONL ledger is the row-level authority. Metadata-screened roles are routing judgments only; substantive survey claims use rows with `technical_claim_support=true`.

- Campaign reports: 14
- Unique identities: 986
- Rows requiring technical or identity review: 268

## Disposition Counts

| Disposition | Count |
| --- | ---: |
| `BACKGROUND_ONLY` | 209 |
| `BLOCKED_UNAVAILABLE` | 3 |
| `CORE_METHOD` | 1 |
| `DIRECT_COMPARATOR` | 28 |
| `DOWNSTREAM_CONTEXT_ONLY` | 4 |
| `DUPLICATE_OR_SUPERSEDED` | 12 |
| `EVALUATION_STANDARD` | 6 |
| `IMPROVEMENT_EVIDENCE` | 40 |
| `IRRELEVANT_TO_SURVEY` | 661 |
| `UNRESOLVED_IDENTITY` | 22 |

## Interpretation

`IRRELEVANT_TO_SURVEY` rows remain in the JSONL and readable Markdown ledgers with an explicit reason. `BACKGROUND_ONLY` rows remain visible but do not enter the report unless they provide a prerequisite that the reader needs. A positive metadata disposition does not authorize a technical claim unless `technical_claim_support=true`; inaccessible nominations are explicitly `BLOCKED_UNAVAILABLE` where material.

Provider caps and Google Scholar's unsupported automated route remain coverage limitations. This ledger is exhaustive only for the recorded campaign surface.

## Inputs

- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/adaptive_coverage/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/derivative_downstream/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/neural_competitors/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/repair_20260730_direct_foundation/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/retry_20260729_direct_foundation/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/retry_20260729_neural_downstream/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/retry_20260729_variance_adaptive/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/survey_20260730_accuracy_single/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/survey_20260730_constraints_single/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/survey_20260730_neural_solver_single/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/survey_20260730_state_coverage_single/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/campaigns/variance_aio/seed_report.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/00_seed_papers/maliar2021_crossref.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/02_citation_closure/source_attempts/maliar2021_openalex_citing_works_20260730.json`
