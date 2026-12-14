# Maliar Neural-Solver Foundation Corpus

This corpus supports the standalone AI Junior PI research-autonomy experiment
defined in `docs/plans/maliar_neural_solver_research_autonomy_program_2026_07_29.md`.

The corpus is source and provenance infrastructure. It does not certify
scientific correctness, method superiority, training convergence, HMC validity,
publication readiness, or AI Junior PI product readiness.

## Literature Survey Candidate

The former 56-page candidate has been rejected as reader-facing writing. Its
scientific content is preserved as a protected baseline while a new linear
narrative is tested at:

```text
BOUNDED_OPENING_PILOT_HUMAN_READER_PENDING
```

The current reader-facing test is the eight-page opening
`10_synthesis/maliar_linear_narrative_opening_2026_07_31.pdf`. It follows one
household decision from timing and borrowing regimes through first- and
second-order perturbation, local Taylor geometry, pruning, and the question of
what a neural correction should learn. Under the updated writing contract, this
bounded unit requires human feedback before the full survey is expanded.

The 56-page report
`10_synthesis/maliar_method_critical_literature_survey_2026_07_30.pdf` remains
the full-content scientific baseline. It is not the accepted narrative. A
hash-bound copy and the reconstruction plan are preserved under
`11_perturbation_extension/05_reviews/frozen_56_page_pre_narrative_rewrite/`
and `docs/plans/maliar_linear_narrative_reconstruction_2026_07_31.md`.

The exhaustive-within-recorded-boundary screening contains 986 rows: 39/39
seed references, 102/102 exact OpenAlex citing works, 14 successful bounded
ResearchAssistant campaign reports, and required depth-2 equation or mechanism
sources. All 661 `IRRELEVANT_TO_SURVEY` rows have explicit reasons in
`02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.jsonl`.
Three inaccessible sources remain `BLOCKED_UNAVAILABLE`, and 22 metadata or
file-identity conflicts remain `UNRESOLVED_IDENTITY`; neither class is mislabeled
as irrelevant. The readable ledger is
`02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.md`, and
the source and mathematical audit is
`09_reviews/maliar_method_literature_survey_source_audit_2026_07_30.md`.

This coverage statement is deliberately bounded. It does not claim universal
coverage of private, inaccessible, unindexed, future, or unsupported-Google-
Scholar-only literature. Final R1 acceptance requires an independent prepared
reader's whole-report judgment on the exact PDF. No implementation work follows
automatically from this candidate.

The perturbation extension adds three durable ResearchAssistant campaigns with
93 metadata requests, 994 provider rows, and 654 within-campaign unique records
before cross-campaign deduplication. Provider caps, HTTP 429 responses, and the
failed semi-global campaign are recorded as access limits rather than absence
of literature. The technical sources, explicit relevance dispositions, code
alignment, and final author review are under `11_perturbation_extension/`.

## Current Foundation Decision

The candidate comparison assigns different models to different scientific
questions:

- the Maliar--Maliar--Winant consumption-saving example is the primary
  source-faithful reproduction benchmark;
- the DEQN analytical example is the direct neural-solver accuracy control;
- local SmallNK is a secondary downstream relevance benchmark and is not an
  exact Galí or official Dynare reproduction.

See `01_primary_foundation_candidates/canonical_foundation_choice.md` and
`10_orchestration/foundation_and_benchmark_choice_result_2026_07_30.md`.
Role selection is complete for planning. The derivation-based executable
foundation remains pending under
`08_foundation_model/no_mod_foundation_certificate.md`.

## Scope

Primary seed: Maliar, Maliar, and Winant (2021), *Deep learning for solving
dynamic economic models*, DOI `10.1016/j.jmoneco.2021.07.004`.

The first bounded closure covers:

- residual learning for dynamic economic models;
- stochastic-gradient and Monte Carlo integration methods;
- AiO expectation construction and variance reduction;
- neural and non-neural DSGE solution methods;
- differentiable state-space and HMC estimation;
- parameter-conditioned solution maps;
- derivative-aware training and constrained/regime-switching methods; and
- official code, notebooks, supplements, and replication artifacts.

Out of scope for the first pass: unrelated general deep-learning surveys,
private or paywalled-only sources without an authorized copy, unrestricted web
crawling, and any numerical training run.

## Directory Contract

- `00_seed_papers`: seed identities and source access records.
- `01_primary_foundation_candidates`: candidate canonical foundations.
- `02_citation_closure`: bounded backward/forward citation evidence.
- `03_code_and_replication_sources`: official and closest executable sources.
- `04_text_extracts`: parser extracts, always requiring rendered/source review.
- `05_pi_reading_notes`: technical reading notes.
- `06_equation_inventory`: source equation inventory and notation maps.
- `07_derivation_notes`: source-led derivation and estimator obligations.
- `08_foundation_model`: baseline model and alignment artifacts.
- `09_reviews`: independent review packets and gate decisions.
- `10_orchestration`: manifests, handoffs, and result notes.
