# ResearchAssistant Seed-Campaign Correctness Repair

Date: 2026-07-29
Status: `IMPLEMENTED_LIVE_VALIDATED_AND_FULL_SUITE_GREEN_WITH_HELDOUT_LIMIT`
Owner repository: `/home/chakwong/python/ResearchAssistant`
Evidence repository: `/home/chakwong/python/DynareMCP`
Observed ResearchAssistant commit: `9c0008f5c41b860cc958a23652aee54168248154`

## Objective

Repair the multi-provider `survey seed-papers` workflow so it:

1. preserves exact seed identity as authority rather than treating it as topic
   vocabulary;
2. distinguishes exact lookup, broad nomination, provider rate limiting, and
   transport failure;
3. rejects or routes weak metadata matches to review instead of selecting them;
4. never fills a candidate quota with insufficiently supported rows; and
5. keeps historical campaigns replayable under their original schemas.

The repaired workflow remains a conservative metadata nomination system. It
does not establish technical relevance, paper correctness, centrality, or
literature completeness.

## Triggering Evidence

The trusted WP1 retry established that the providers are reachable and that
the remaining failure is chiefly ResearchAssistant selection logic:

- exact Crossref, OpenAlex, Semantic Scholar, and arXiv canaries returned HTTP
  200;
- Crossref and OpenAlex returned real campaign metadata;
- Semantic Scholar exact DOI lookup passed while broad search returned HTTP
  429;
- the exact Maliar DOI/title was recovered but was not selected;
- a fractional-Brownian-motion paper was selected because a year token
  satisfied a bibliographic-looking facet and generic terms appeared in a
  contaminated abstract;
- query-purpose labels were reused as paper-role evidence; and
- the selector preferred filling coverage/role slots to returning a smaller,
  higher-precision queue.

Primary evidence:

- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/provider_canary_retry_2026_07_29.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/wp1_network_retry_result_2026_07_29.md`
- the three `retry_20260729_*` campaign directories under
  `02_citation_closure/campaigns/`

## Correct Classification Of The Failure

The failure has four components:

| Component | Classification | Repair owner |
| --- | --- | --- |
| Formal campaign initially ran without trusted network escalation | Policy error | DynareMCP orchestrator; already corrected |
| HTTP/transport outcomes collapse into `not_available` | ResearchAssistant bug | Provider adapter |
| Exact known seed has no first-class authority in `seed-papers` | ResearchAssistant capability/correctness gap | Contract, provider, and fusion layers |
| Weak facet, role, and ranking logic selects false positives | ResearchAssistant bug | Relevance and selection layers |
| `Maliar Maliar Winant 2021` was passed as a topical required facet | Campaign-control error exposed by missing validation/interface | Orchestrator plus ResearchAssistant contract UX |

Do not repair this by hard-coding Maliar, DSGE, author names, paper titles, or
expected benchmark answers in production logic.

## Research And Engineering Evidence Contract

| Item | Contract |
| --- | --- |
| Baseline | Current `seed-papers` implementation at ResearchAssistant commit `9c0008f5...`, plus immutable failing retry artifacts |
| Primary pass criterion | Exact seed authority is retained; known false positives are not auto-selected; relevant non-seed candidates can still be nominated conservatively |
| Hard vetoes | Historical replay breaks; exact seed is omitted; false-positive controls are selected; route purpose becomes semantic role; 429 becomes provider absence; selector fills quota with weak rows; benchmark labels enter runtime |
| Explanatory diagnostics | Candidate count, match evidence, provider count/rank, citations, role hypotheses, abstract-quality flags |
| Non-conclusion | Passing deterministic fixtures does not establish live-provider recall, universal relevance, literature completeness, or expert-quality paper selection |
| Result artifact | ResearchAssistant implementation result plus updated DynareMCP WP1 handoff |

## Skeptical Plan Audit

The current synthetic benchmark is an insufficient baseline because its
positive and negative examples are clean and mostly title-aligned. Passing it
did not expose compound-facet ambiguity, bibliographic identity used as topic
evidence, route-label leakage, or contaminated abstracts.

The repair must not promote selected count, facet coverage, role coverage, or
provider agreement as pass criteria. A correct run may return zero or fewer
than `max_selected` candidates. Precision and honest review routing take
priority over quota completion.

The smallest valid regression substrate is a deterministic, minimized fixture
derived from the observed Maliar failure plus generic adversarial controls. A
new live search is not needed to develop the fix. Network access is reserved
for the final bounded canary and post-repair campaign.

Historical bundles are evidence, not migration inputs to rewrite. If output
fields or status enums change, version the schema and retain a read-only v1/v2
validator/replay path.

## Default And Assumption Audit

| Choice | Provenance | Status | Failure mode | Early diagnostic |
| --- | --- | --- | --- | --- |
| Exact identifiers outrank relevance heuristics | Existing `discovery_quality.py` seed-authority behavior | Reviewed default | Seed omitted despite known DOI | Exact Maliar DOI regression |
| Numeric/year tokens cannot establish topical relevance alone | Observed `2021` false match | Reviewed rule | Bibliographic identity becomes a topic facet | Year-only facet regression |
| Query route is provenance, not content evidence | Observed role leakage | Reviewed rule | Any search result inherits `DIRECT_METHOD`/`SURVEY` | Route-purpose-only regression |
| Weak matches route to review | Existing `weak_match_review_required` behavior elsewhere in ResearchAssistant | Reviewed default | False positives become selected seeds | Weak generic overlap regression |
| Fewer than cap is valid | Scientific evidence discipline | Reviewed default | Quota filling promotes noise | No-eligible and one-eligible regressions |
| Abstract-quality threshold | Triggered by contaminated Crossref/OpenAlex content | Hypothesis to calibrate | Long valid abstracts discarded or citation dumps counted | Clean-long and contaminated-abstract controls |
| Facet match strength | Current one-token rule is refuted | Hypothesis to calibrate on development fixtures | Recall loss or continued generic matches | Generic benchmark plus adversarial fixture |

Do not silently choose a new universal token threshold. Encode match evidence
by type and source, validate it on both existing generic cases and the new
adversarial cases, and keep borderline rows in review rather than forcing a
binary scientific judgment.

## Target Architecture

### 1. Versioned campaign contract

Add first-class repeated seed authorities to `survey seed-papers`, accepting
normalized DOI, arXiv ID, OpenAlex ID, Semantic Scholar ID, or title authority.
Bind the ordered normalized seed list into the campaign hash and artifacts.

Prefer reuse of the existing exact-identifier/title-resolution behavior in
`survey/discovery_quality.py`. Extract a shared resolver if necessary; do not
maintain two inconsistent seed-authority implementations.

Identity fields and topical facets must remain separate:

- seed authorities answer “which known paper anchors this campaign?”;
- required facets answer “which scientific concepts should nominations cover?”;
- aliases answer “which controlled vocabulary denotes those concepts?”

If a required facet appears bibliographic rather than conceptual, record a
warning and do not allow numeric/year overlap alone to prove coverage.

### 2. Provider-aware exact and broad routes

Create true exact-identifier routes for known seeds:

- Crossref `/works/{doi}`;
- OpenAlex DOI or work-ID lookup;
- Semantic Scholar `/paper/DOI:{doi}` or exact paper ID;
- arXiv exact ID when supplied.

Rename existing `exact_high_citation` and `exact_recent` topic routes to names
that truthfully describe broad title/topic search. Do not call a provider
search endpoint exact.

Run exact seed resolution before broad nomination. A resolved exact seed must
be represented as `SEED_AUTHORITY` and cannot lose eligibility to a topic
facet heuristic. Identity conflict or inconsistent exact metadata still fails
closed.

### 3. Typed provider outcomes and circuit breaker

Version the provider bundle/observation schema to distinguish at least:

- `available`;
- `empty`;
- `capped`;
- `rate_limited` with HTTP code and bounded retry metadata;
- `transport_failed` with category such as DNS, timeout, TLS, connection, or
  proxy;
- `http_failed` for other classified HTTP errors; and
- `skipped_after_provider_veto` for requests not sent after a provider-level
  circuit breaker.

On HTTP 429, preserve `Retry-After` when present and stop sending the remaining
broad routes to that provider unless the bounded retry policy explicitly
allows another request. Exact lookup success and broad-search rate limiting
must coexist in the same provider report.

Never include secrets, raw headers, or unrestricted exception text. Preserve
closed categories, status code, endpoint kind, timeout, and safe retry fields.

### 4. Conservative metadata evidence

Replace `matched = bool(any facet token overlap)` with evidence classes:

- exact seed identity;
- exact controlled alias/phrase;
- strong title evidence;
- corroborated title plus bounded abstract/concept evidence;
- weak overlap requiring review; and
- insufficient/irrelevant.

Required behavior:

- numeric/year overlap alone is never topical evidence;
- highly generic tokens such as `model`, `method`, `estimation`, `dynamic`, and
  `learning` cannot alone establish a compound facet;
- a compound facet requires more than one meaningful lexical anchor or an
  exact controlled phrase;
- evidence from title, abstract, and concepts remains separately visible;
- required facets are not reported covered from a single incidental token;
- weak matches use `REVIEW_REQUIRED_WEAK_MATCH`, not
  `SELECTED_SEED_CANDIDATE`.

Abstracts that exceed the reviewed size/structure boundary or resemble scraped
bibliographies/citation pages must be retained with hash/length provenance but
excluded from automatic relevance evidence. Calibrate the boundary on a clean
long-abstract fixture and the observed contaminated control.

### 5. Role inference and selection

Separate `query_purposes` from `role_hypotheses`. Search-route purpose may
explain why a row was observed, but it must not cause `DIRECT_METHOD`,
`SURVEY_OR_TUTORIAL`, `COMPETITOR`, or another semantic role.

Role inference may use explicit title/abstract/concept evidence and must retain
`unverified_metadata_hypothesis`. Ambiguous roles go to review.

Selection order must be:

1. resolved seed authorities;
2. strong direct-topic nominations;
3. strong adjacent/facet nominations;
4. stop.

Citation count, provider agreement, recency, and role/facet diversity may
break ties only within the same relevance class. They cannot upgrade a weak
match. `max_selected` is a cap, not a target.

## Regression Test Matrix

### Unit: provider and route behavior

Create focused tests, preferably in:

- `tests/unit/test_seed_paper_providers.py`;
- `tests/unit/test_seed_paper_relevance.py`; and
- existing `tests/unit/test_seed_papers.py` where compatibility is clearer.

Required cases:

1. DOI seed generates provider-specific exact URLs before broad routes.
2. Broad title routes are not named or classified as exact.
3. HTTP 429 becomes `rate_limited`, preserves safe retry metadata, and opens
   the circuit breaker for remaining broad requests.
4. DNS `URLError` becomes `transport_failed/dns`.
5. timeout becomes `transport_failed/timeout`.
6. HTTP 404/500 becomes classified `http_failed`, not provider absence.
7. HTTP 200 with zero rows remains `empty`.
8. Exact Semantic Scholar DOI success may coexist with broad-search 429.
9. Request, record, byte, endpoint, redirect, and timeout caps still fail
   closed.
10. No provider call occurs without public-discovery confirmation.

### Unit: relevance, roles, and selection

Required cases:

1. Exact Maliar DOI is `SEED_AUTHORITY` and selected first.
2. Exact Maliar title authority resolves when unique; ambiguity fails closed.
3. `2021` alone does not satisfy `Maliar Maliar Winant 2021` or any topical
   facet.
4. Generic words alone do not establish a compound technical facet.
5. Exact controlled phrase/alias remains eligible when source evidence is
   present.
6. Query purpose `direct_method` alone does not yield role `DIRECT_METHOD`.
7. Query purpose `survey_or_tutorial` alone does not yield a survey role.
8. Fractional Brownian motion control is not auto-selected.
9. Unrelated ill-conditioned parameter-estimation control is not auto-selected.
10. Kase--Melosi--Rottner neural-HANK record remains a strong nomination or
    explicit review candidate under source-visible evidence.
11. Sequential neural-DSGE record remains a strong nomination or explicit
    review candidate.
12. Contaminated bibliography-like abstract does not contribute automatic
    topic evidence.
13. Clean long abstract is not silently discarded without a quality reason.
14. One eligible candidate with cap 12 returns one.
15. Zero eligible candidates with cap 12 returns zero and an honest status.
16. Citations/provider count cannot promote a weak row over a strong row.

### Integration and replay

Add a minimized `maliar_adversarial` fixture to
`tests/fixtures/seed_papers_benchmark/` with explicit development-only
`must_find`, `must_review`, and `must_reject` expectations. Include only the
minimal metadata needed to reproduce the bug; record provenance hashes to the
immutable DynareMCP retry artifacts without copying the multi-megabyte
responses.

Required integration assertions:

- known Maliar seed authority is retained;
- false-positive controls are rejected or review-only;
- plausible neural-DSGE candidates survive nomination;
- selected count may be below the cap;
- CLI output and resume validation bind seeds and policy versions;
- old v1 provider bundles and v2 seed reports replay unchanged under their
  legacy validator;
- new artifacts cannot be validated as old schemas or vice versa;
- evaluator labels and case IDs remain absent from runtime source.

### Property and negative controls

Use deterministic parameterized tests without adding a new dependency:

- changing only a publication year cannot change topical eligibility;
- changing only route purpose cannot change semantic role;
- increasing citations cannot change relevance class;
- duplicating a provider row cannot create new topical evidence;
- removing all strong evidence cannot leave a selected row;
- permutation of provider order does not change normalized output.

## Implementation Phases

### Phase 0: writable isolation and failing fixtures

- Create a dedicated writable ResearchAssistant branch/worktree from commit
  `9c0008f5...`.
- Preserve the existing shared checkout and its untracked LaTeX byproducts.
- Copy only minimized, non-sensitive failure fixtures with provenance.
- Add failing tests before production changes.

Gate: every listed bug has a failing deterministic test, and existing tests
still show the prior accepted baseline.

### Phase 1: schema and legacy replay boundary

- Define versioned provider/campaign/report schemas for typed outcomes and seed
  authorities.
- Retain explicit legacy validators and replay tests.
- Document whether legacy artifacts are read-only or migratable; default is
  read-only, no implicit migration.

Gate: old fixtures replay byte-semantically unchanged; new fields cannot leak
into old schemas.

### Phase 2: exact seed and provider-status repair

- Implement exact routes and seed-first resolution.
- Implement typed status classification and provider circuit breaker.
- Add CLI `--seed` help and output provenance.

Gate: provider/route unit matrix passes, including 429 and no-network negative
controls.

### Phase 3: relevance, abstract, role, and selection repair

- Implement evidence classes and conservative facet matching.
- Quarantine contaminated abstracts from automatic evidence.
- Remove route-purpose role leakage.
- Make the selection cap non-filling.

Gate: Maliar adversarial and all existing generic benchmark cases pass without
paper-specific runtime logic.

### Phase 4: compatibility, documentation, and full local validation

- Update README, operator guide, known limitations, and maintainer guide.
- Explain seed authority, review routing, typed provider outcomes, and the
  metadata non-claim.
- Run focused tests, benchmark, compile check, and full suite.

Gate: no regression, no hidden evaluator labels, and no stale docs describing
`not_available` or selected-count semantics incorrectly.

### Phase 5: trusted canary and new campaign

- Run the exact public canary in trusted/network-enabled context.
- Run one small direct/foundation arm first.
- Inspect whether the known seed and negative controls behave correctly before
  running the remaining arms.
- Write to new dated directories; never overwrite existing retries.

Gate: exact seed retained, obvious false positives not selected, statuses
typed correctly, and all artifacts replay locally. This is live engineering
evidence only, not a recall or literature-completeness claim.

## Verification Commands

From the writable ResearchAssistant worktree:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3.11 -m pytest -q \
  tests/unit/test_seed_paper_providers.py \
  tests/unit/test_seed_paper_relevance.py \
  tests/unit/test_seed_papers.py \
  tests/integration/test_seed_papers_cli.py \
  tests/integration/test_seed_papers_benchmark.py \
  tests/unit/test_cli_architecture.py

CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3.11 \
  scripts/run_seed_papers_benchmark.py \
  --result-path /tmp/researchassistant_seed_repair_benchmark.json

python3.11 -m compileall -q src/research_assistant
git diff --check
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3.11 -m pytest -q
```

The final trusted canary and live campaign require explicit network-enabled
execution. GPU is intentionally hidden for every local test.

## Acceptance Gate

The repair is accepted only if all rows pass:

| Gate | Required result |
| --- | --- |
| Exact authority | Maliar DOI/title authority retained and ranked before nominations |
| False-positive controls | Fractional Brownian and unrelated parameter-estimation rows not auto-selected |
| Relevant nomination | Reviewed neural-DSGE controls remain selected or explicitly review-required |
| Facet integrity | No year-only or one-generic-token facet coverage |
| Role integrity | Route purpose alone never grants semantic role |
| Quota integrity | Selector may return fewer than cap |
| Transport integrity | 429, DNS, timeout, HTTP error, empty, capped, and available are distinct |
| Compatibility | Historical v1/v2 campaign replay remains valid and immutable |
| Regression | Existing generic benchmark and full suite pass |
| Live engineering | New trusted canary/campaign artifacts replay and match the repaired classifications |

## Continuation And Stop Rules

Continue from an expected failing candidate to the repair phase designed for
that failure. Stop only if:

- historical replay cannot be preserved without an explicit migration
  decision;
- a required provider contract has changed incompatibly;
- the proposed generic relevance policy cannot retain both the existing
  benchmark positives and the new adversarial positives without paper-specific
  logic;
- the full suite exposes an unrelated correctness defect that invalidates the
  chosen architecture; or
- writable ResearchAssistant isolation is unavailable.

Do not stop merely because one threshold or heuristic candidate fails. Revise
the evidence class or route the ambiguous row to review.

## Non-Claims After Repair

Even a fully accepted repair will not establish:

- universal scholarly search recall or precision;
- literature completeness;
- technical relevance without source inspection;
- correctness of any nominated paper;
- superiority of a Maliar improvement family;
- publication, product, or default readiness.

## 2026-07-30 Initial Closeout

The plan was executed in `/tmp/ResearchAssistant-seed-repair` on branch
`repair/seed-campaign-correctness`, based on commit `9c0008f5...`. The focused
gate passed 41 tests, the six-case frozen benchmark passed, the minimized
Maliar adversarial control passed, the trusted canary preserved current HTTP
200/429/empty outcomes, and one fresh direct/foundation campaign replayed
locally with the Maliar DOI first as `SEED_AUTHORITY`.

The full suite is not globally green: it reported 1792 passed, 229 skipped,
and 104 failed. An untouched baseline export reproduced the exact same 104
failed node IDs. These failures are therefore recorded as pre-existing
historical-fixture/environment debt, not silently waived and not attributed to
this repair. See
`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/researchassistant_seed_campaign_repair_result_2026_07_30.md`.

That initial implementation result retained an explicit full-suite limit. The
follow-up below supersedes only that engineering limit. No commit, merge, push,
or default promotion has occurred.

## 2026-07-30 Follow-Up Evidence Contract

This follow-up repairs the baseline suite's reproducibility defects and measures
the repaired relevance policy on a held-out, source-labeled fixture. It does not
change the scientific target or promote metadata scores to relevance truth.

| Item | Contract |
| --- | --- |
| Question | Does the repaired ResearchAssistant tree pass its historical contract tests from a fresh checkout, and how do its relevance classes behave on unseen labeled metadata? |
| Baseline | Untouched commit `9c0008f5c41b860cc958a23652aee54168248154`, CPU-only, offline where the test is not explicitly an authorized public canary |
| Primary suite criterion | Zero unexpected test failures; historical evidence is test-owned, portable, and tamper-checked |
| Held-out criterion | Report confusion-matrix counts by evidence class, with no production-threshold tuning or ranking claim |
| Hard vetoes | Weakening path/hash/replay checks; network dependence in offline tests; fixture labels imported by production code; treating held-out precision/recall as literature completeness |
| Explanatory diagnostics | Failure family, fixture provenance, evidence class, review routing, false-positive and false-negative counts |
| Non-conclusion | A green suite does not establish universal provider reliability, scholarly relevance, literature completeness, or method superiority |
| Artifact | ResearchAssistant repair result, held-out evaluation JSON/Markdown, run manifest, and reset memo |

The suite repair is an engineering correctness phase. The held-out evaluation
is a descriptive diagnostic and cannot promote a new default without a separate
target-specific evidence contract and human review.

## 2026-07-30 Follow-Up Closeout

The follow-up passed its engineering gate:

- pre-review final run `1899 passed, 229 skipped in 1359.67s` under CPU-only
  execution, with identical Git status before and after the suite;
- local review repaired missing request accounting for zero-request v2
  provider rows; and
- post-review final run `1900 passed, 229 skipped in 926.16s` under CPU-only
  execution, with shell wall time 886 s and identical pre/post Git status;
- no blanket skips were added for the 104 baseline failures;
- historical contract tests use explicit test-owned fixtures and retain their
  path, hash, budget, replay, and tamper checks;
- M23 builds and installs an offline wheel without requiring the optional
  `build` frontend;
- the Phase 7 validation-harness test writes to a temporary root rather than
  deleting and rebuilding tracked evidence;
- the adapter success path is tested against a frozen compatible provider;
- current DynareMCP document-QA compatibility is unsupported because its CLI
  no longer exposes the historical `document-utility` command; and
- the frozen held-out relevance set produced 5/8 descriptive agreement.

The three held-out mismatches are evidence against claiming that relevance
routing is solved. They are not authority to tune against the held-out labels.
Any next relevance repair must use a new development corpus and preserve a new
untouched confirmation set.

The isolated branch is technically ready for independent code review. It is
not committed, merged, pushed, or promoted as a default.
