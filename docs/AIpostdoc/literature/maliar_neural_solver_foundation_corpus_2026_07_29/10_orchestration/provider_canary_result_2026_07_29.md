# Provider Canary Result: 2026-07-29

## Question

Why did the ResearchAssistant campaigns report Crossref, OpenAlex, Semantic
Scholar, and arXiv as unavailable when these services are normally searchable?

## Evidence Contract

- Question: distinguish provider/API failure from execution-environment failure,
  endpoint/rate-limit behavior, and ResearchAssistant observability defects.
- Exact comparator: the Maliar et al. DOI `10.1016/j.jmoneco.2021.07.004`.
- Primary diagnostic: an HTTP response from each provider, with status and
  returned identity where available.
- Veto diagnostics: malformed endpoint, non-HTTP transport failure in the
  trusted canary, or inconsistent DOI identity across providers.
- Explanatory diagnostics: response size, citation count, search ranking, and
  arXiv result count.
- Non-claim: this canary does not establish literature completeness, technical
  relevance, source availability, or correctness of any paper.

## Trusted Canaries

The canaries were read-only and used the exact provider endpoints.

| Provider | Request | Result | Interpretation |
|---|---|---|---|
| Crossref | `GET /works/10.1016%2Fj.jmoneco.2021.07.004` | HTTP 200; DOI and title returned | Reachable and exact identity resolved |
| OpenAlex | `GET /works/https://doi.org/10.1016/j.jmoneco.2021.07.004` | HTTP 200; `W3185583307` and DOI returned | Reachable and exact identity resolved |
| Semantic Scholar | `GET /paper/DOI:10.1016/j.jmoneco.2021.07.004` | HTTP 200; paper ID and DOI returned | Reachable and exact identity resolved |
| Semantic Scholar search | `GET /paper/search?...query=10.1016...` | HTTP 429 | Broad search route was rate-limited; this is not provider absence |
| arXiv | title query | HTTP 200; `totalResults=0` | Endpoint reachable; the published Maliar article has no arXiv result in this query |

The same exact Crossref and OpenAlex query paths used by the ResearchAssistant
adapter returned HTTP 200 in the trusted context. Its Semantic Scholar search
path returned HTTP 429, while the exact DOI endpoint returned HTTP 200.

## Historical Campaign Classification

- The initial seed bundle recorded all 36 Crossref, OpenAlex, and Semantic
  Scholar requests as `not_available` with `detail: URLError` and no response.
- The adaptive, derivative-downstream, and neural-competitor bundles recorded
  the same pattern.
- The variance campaign is different: Crossref and OpenAlex returned capped
  metadata, while Semantic Scholar recorded `HTTPError` (consistent with the
  observed 429 behavior).
- Therefore the all-provider `URLError` campaigns are best classified as
  transport/environment failures in the execution context, not as evidence
  that the APIs were unavailable or that the queries were invalid.
- The variance campaign demonstrates partial provider availability plus a
  Semantic Scholar rate-limit failure, not a clean three-provider search.

## ResearchAssistant Defects

1. `survey/seed_paper_providers.py` catches `OSError`, `URLError`, and
   `HTTPError` together and stores only `type(exc).__name__` as `detail`.
   DNS failure, proxy refusal, TLS failure, timeout, connection refusal, and
   HTTP 429 therefore become the same effective `not_available` outcome.
2. The older `query/discovery.py` preserves an HTTP code for `HTTPError`, but
   still labels it `unavailable` and does not record `Retry-After` or response
   body. It also exposes only broad Semantic Scholar search, not an exact DOI
   lookup path.
3. The metadata candidate stage is intentionally not a technical literature
   filter, but its generic topic policy permits a one-token title match
   (`RELEVANCE_MINIMUM_MATCHED_TOKENS = 1`). Broad aliases can consequently
   nominate false positives such as unrelated survival-analysis or queueing
   entries. Later relevance ledgers must reject or review these rows; provider
   records alone cannot support technical claims.

## Verdict

The problem was not that ResearchAssistant cannot search these APIs. The
historical corpus contains a real environment/network failure and a real
observability defect, plus a Semantic Scholar endpoint/rate-limit issue and a
weak metadata-relevance nomination policy. It does not contain evidence of a
mathematical bug in the Maliar analysis or evidence that the literature search
question is impossible.

## Repair Trigger

Before rerunning a campaign, run one exact-identifier canary per provider and
persist status, HTTP code, exception class, exception category, retry metadata,
and endpoint. Prefer exact DOI/OpenAlex/arXiv identifiers for seed resolution;
use broad Semantic Scholar search only with bounded retry/backoff and explicit
429 classification. Keep historical bundles immutable and write repaired runs
to a new campaign directory.

