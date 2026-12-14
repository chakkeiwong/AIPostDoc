# WP1 Network-Enabled Retrieval Retry

Date: 2026-07-29
Status: `COMPLETE_WITH_METADATA_RELEVANCE_FAILURE`
Parent plan: `docs/plans/maliar_neural_solver_research_autonomy_program_2026_07_29.md`

## Scope

Retry the failed WP1 public metadata campaigns in a trusted/network-enabled
execution context. This is a retrieval and identity-coverage run only. It does
not fetch PDFs, use private/paywalled sources, execute models, select an
improvement family, or support technical claims.

## Research Question

Does bounded public metadata/citation discovery identify technically relevant
predecessors, competitors, downstream differentiable-estimation papers, and
variance/adaptive/derivative method families needed for the Maliar solver
survey?

## Evidence Contract

- Baseline/comparator: historical WP1 bundles are failed-context records, not a
  valid provider-coverage baseline.
- Primary pass criterion: at least one trusted canary reaches each relevant
  public provider and returns a syntactically valid response or a classified
  provider response.
- Search criterion: new campaign artifacts preserve provider rows, identity
  reconciliation, query routes, request caps, and candidate dispositions.
- Hard vetoes: endpoint outside allowlist, malformed response, output collision,
  missing canary, unclassified transport failure, or budget violation.
- Rate-limit rule: HTTP 429 is `rate_limited`, not provider absence. Exact DOI
  lookup may unlock seed identity even if broad Semantic Scholar search is
  rate-limited; broad closure remains incomplete if no bounded fallback is
  available.
- Empty-result rule: HTTP 200 with zero records is `empty`, not unavailable.
- Non-claims: metadata does not establish relevance, centrality, correctness,
  literature completeness, source availability, or method superiority.

## Allowlist And Budgets

- `https://api.crossref.org`
- `https://api.openalex.org`
- `https://api.semanticscholar.org`
- `https://export.arxiv.org`
- Maximum 36 provider metadata requests per campaign arm.
- Maximum 20 records per response and 2 MB per response.
- Maximum 32 MB aggregate response bytes.
- Absolute output paths under the dated corpus retry directory.

## Pre-mortem And Stop Conditions

- The restricted context may still be used accidentally. Canary artifact must
  record network context and HTTP status before any campaign call.
- Semantic Scholar may return 429. Preserve that provider-specific status and
  continue only with Crossref/OpenAlex evidence; do not call it unavailable.
- Broad aliases may nominate false positives. Candidate rows remain metadata
  nominations and require technical source inspection before selection.
- A generated output may collide with an existing artifact. Every retry arm
  uses a new directory and the command must fail closed on collision.

## Planned Arms

1. Exact four-provider canary for DOI `10.1016/j.jmoneco.2021.07.004`.
2. Direct method and foundation discovery.
3. Variance/AiO and adaptive-coverage discovery.
4. Neural competitors and differentiable downstream/HMC discovery.

## Artifacts

- Canary: `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/provider_canary_retry_2026_07_29.json`
- Campaign arms: `.../02_citation_closure/campaigns/retry_20260729_<arm>/`
- Consolidated result: `.../10_orchestration/wp1_network_retry_result_2026_07_29.md`
