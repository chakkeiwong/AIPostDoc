# ResearchAssistant Seed-Campaign Repair Result

Date: 2026-07-30  
Status: `IMPLEMENTED_LIVE_VALIDATED_AND_FULL_SUITE_GREEN_WITH_HELDOUT_RELEVANCE_LIMIT`  
ResearchAssistant worktree: `/tmp/ResearchAssistant-seed-repair`  
Branch: `repair/seed-campaign-correctness`  
Baseline commit: `9c0008f5c41b860cc958a23652aee54168248154`

## Outcome

The ResearchAssistant seed-campaign correctness repair is implemented in the
isolated worktree. New campaigns use versioned seed authority, typed provider
outcomes, conservative relevance classes, non-filling selection, and replay-
bound v3 campaign/report/manifest artifacts. Historical v1 provider bundles and
v2 campaign artifacts remain read-only legacy artifacts and replay through the
unchanged legacy semantics.

The trusted live direct/foundation run passed the repair-specific engineering
gate. The Maliar DOI was retained first as `SEED_AUTHORITY`; the known
fractional-Brownian control was present but classified `insufficient` and
`NOT_SELECTED_TOPIC_MISMATCH`; Semantic Scholar HTTP 429 was retained as
`rate_limited`; remaining Semantic Scholar routes were
`skipped_after_provider_veto`; and selection stopped at three rows under a cap
of twelve.

This is a metadata nomination repair. It is not evidence of literature
completeness, paper correctness, technical relevance, or method superiority.

## Implementation Delta

| Area | Implemented behavior |
| --- | --- |
| CLI and campaign | Repeated `--seed`; normalized DOI, arXiv, OpenAlex, Semantic Scholar, and title authorities; seeds bound into v3 contract and replay |
| Exact routes | Provider-specific exact DOI/ID routes run before broad search; title resolution is explicit; unsupported provider/identifier pairs are typed without a network call |
| Provider status | `available`, `empty`, `capped`, `rate_limited`, `transport_failed`, `http_failed`, `unsupported_exact_route`, and `skipped_after_provider_veto` |
| Diagnostics | Closed DNS/timeout/TLS/connection/HTTP categories, safe bounded `Retry-After`, exact endpoint kind, and no raw headers or unrestricted exception text |
| Relevance | Numeric/generic overlap cannot establish compound facets; controlled phrases and multi-anchor evidence are visible by source; weak rows route to review |
| Abstracts | Clean and contaminated abstracts retain word/character count and SHA-256; citation-page-like or oversized text is excluded from automatic relevance |
| Roles | Query purpose remains provenance and does not create semantic paper roles |
| Selection | Resolved authorities first, then strong nominations, then stop; citations/provider count are within-class tie-breakers only; cap is not a target |
| Replay | v1/v2 historical behavior remains legacy; v2 provider observations bind v3 campaign/report/manifest behavior; schema mixing and tampering fail closed |

The follow-up repair also makes the full ResearchAssistant suite reproducible
from the isolated checkout. Historical M20/M21 tests now own deterministic
contract fixtures instead of depending on ignored run directories, M23 builds
an offline wheel through the installed PEP 517 `pip wheel` frontend, and the
document-QA adapter success path uses a frozen contract-compatible provider.
The current DynareMCP checkout no longer exposes the historical
`document-utility` command; that live cross-repository compatibility remains
unsupported rather than being reported as a pass.

No `dsge_hmc` file was touched.

## Verification Evidence

| Gate | Result |
| --- | --- |
| Deterministic pre-repair reproduction | `11 failed` on pinned baseline, covering seed omission, collapsed transport, weak relevance, role leakage, and quota filling |
| Focused repaired gate | pre-review `44 passed in 0.90s`; post-review provider/relevance/replay/CLI matrix `45 passed in 0.72s`; historical portability/M23/adapter matrix `162 passed in 23.21s` |
| Compile and diff | targeted `compileall` passed; `git diff --check` passed |
| Generic benchmark | 6/6 frozen cases passed; 9/9 must-find rows retained; 0 forbidden selections; 0 facet or role gaps; result SHA-256 `3449650e...` inside artifact |
| Adversarial benchmark | `tests/fixtures/seed_papers_benchmark/maliar_adversarial.json`: Maliar authority retained; fractional Brownian and unrelated parameter estimation not selected; Kase/sequential rows selected or review-visible |
| Legacy replay | v1 provider/v2 campaign fixtures replayed unchanged; tamper tests passed |
| Full suite, repair worktree | final post-review run: `1900 passed, 229 skipped in 926.16s` with `CUDA_VISIBLE_DEVICES=-1` and `PYTHONPATH=src`; shell wall time 886 s; pre/post Git status identical |
| Baseline failure closure | The 104 baseline failures were repaired without blanket skips: historical test fixtures are portable, absolute checkout assumptions are removed from success-path tests, and M23 no longer requires the undeclared `build` frontend |
| Held-out relevance | 5/8 descriptive agreement; two one-facet rows were over-selected and one unrelated neural-network row was routed to review; no production threshold was changed |
| Optional static tools | `ruff` and `mypy` unavailable in the environment; no install was authorized |

The suite is now self-contained under the tested CPU-only environment. This is
an engineering-correctness result. It does not promote the historical campaign
fixtures into scientific evidence or establish compatibility with every future
DynareMCP interface.

## Held-Out Relevance Evaluation

Artifact:
`10_orchestration/researchassistant_seed_relevance_heldout_result_2026_07_30.json`

The frozen eight-case cross-domain set was evaluated after implementation and
was not used to tune the repaired policy. Labels describe metadata routing only:
`auto_select`, `review`, or `reject`. The observed descriptive accuracy was
`5/8 = 0.625`.

| Expected class | Auto-selected | Review | Rejected |
| --- | ---: | ---: | ---: |
| Auto-select | 2 | 0 | 0 |
| Review | 2 | 1 | 0 |
| Reject | 0 | 1 | 2 |

The errors expose a remaining hypothesis: the current `strong_direct` rule can
auto-select a record when only one of multiple required facets is strongly
covered, and generic neural-network overlap can be too permissive for review.
These errors were not repaired from the held-out set because that would leak
evaluation labels into development. A future repair requires a new development
corpus and a separately frozen confirmation set.

The held-out result does not establish universal precision, recall, literature
completeness, technical correctness, scientific importance, or provider
reliability.

## External QA Compatibility

ResearchAssistant's document-QA adapter still fails closed when an external
provider is unavailable or returns an incompatible result. Its deterministic
success-path tests now invoke a frozen provider implementing
`dynaremcp.document_utility_request.v1` and
`dynaremcp.document_utility_result.v1`.

The current `/home/chakwong/python/DynareMCP` CLI does not register
`document-utility`; it returns an argparse `invalid choice` error. No maintained
replacement with the same request/result contract was found. Therefore live
ResearchAssistant-to-current-DynareMCP document QA is `unsupported`, not a
passing integration and not evidence that either repository is generally
broken.

## Trusted Live Evidence

Canary:
`10_orchestration/researchassistant_seed_repair_canary_2026_07_30.json`

- Crossref exact DOI: HTTP 200, consistent DOI/title.
- OpenAlex exact DOI: HTTP 200, consistent DOI/title and `W3185583307`.
- Semantic Scholar exact DOI: HTTP 429, classified `rate_limited`.
- arXiv title query: HTTP 200 with zero results, classified `empty`.

Fresh campaign:
`02_citation_closure/campaigns/repair_20260730_direct_foundation/`

- schema chain: provider bundle v2 -> observations v2 -> campaign/report/manifest v3;
- provider statuses: Crossref `available`, OpenAlex `available`, Semantic Scholar `rate_limited`;
- 23 dispatched requests, 314 provider rows, 198 unique provider records;
- exact authority: `doi:10.1016/j.jmoneco.2021.07.004`;
- selected count: 3 of cap 12;
- selected nominations: Maliar authority, Shiono variational-Bayesian DSGE, and Frenzel--Ferrari Minesso sequential neural DSGE;
- fractional Brownian control: not selected;
- unresolved authorities: none;
- uncovered facet: `differentiable estimation`;
- local offline replay: exact pass.

The live result does not establish that the two non-seed selections are
technically central or correct. They remain source-inspection nominations.

## Transport Versus Relevance Decision

| Observation | Evidence role | Decision | Not concluded |
| --- | --- | --- | --- |
| Crossref/OpenAlex exact DOI HTTP 200 | hard transport/identity screen | exact seed identity supported by two current providers | provider reliability or source correctness |
| Semantic Scholar exact DOI HTTP 429 | hard typed provider outcome | `rate_limited`; not provider absence; circuit breaker fired | no record exists or provider is broken |
| arXiv title query HTTP 200/zero rows | hard endpoint plus empty-result screen | `empty`; not transport failure | no arXiv version exists under all queries |
| Maliar authority has weak topic-facet metadata | authority/relevance separation check | retained as authority independent of facet heuristic | metadata proves scientific relevance |
| Fractional Brownian row is insufficient | hard false-positive development control | not selected | universally irrelevant to all adjacent questions |
| Sequential neural DSGE title/abstract is strong | nomination criterion | eligible for source inspection | correctness, superiority, or downstream HMC value |
| Kase row absent from bounded live arm | explanatory coverage gap | retain in source queue from prior retry | rejected by repaired classifier |

## Bounded Source-Inspection Queue

1. Maliar, Maliar, and Winant (2021), DOI
   `10.1016/j.jmoneco.2021.07.004`: primary foundation and already-read source;
   use as the anchor, not as a metadata-derived centrality claim.
2. Frenzel and Ferrari Minesso, *Sequential solution for DSGE models with deep
   neural networks*, DOI `10.2139/ssrn.6835726`: inspect technical method,
   objective, training distribution, benchmarks, and appendices.
3. Shiono, *Combining a DSGE Model with Variational Bayesian Neural Networks*,
   DOI `10.2139/ssrn.3857010`: inspect whether it is actually a solver or an
   estimation architecture and whether its target matches this survey.
4. Kase, Melosi, and Rottner, *Estimating Nonlinear Heterogeneous Agents Models
   with Neural Networks*, DOI `10.21033/wp-2022-26`: retain from the prior
   bounded queue; absence in this live arm is not rejection.
5. Scheidegger, *Deep Learning for Solving and Estimating Dynamic Models in
   Economics and Finance*, DOI `10.2139/ssrn.6758340`: currently
   `REVIEW_REQUIRED_WEAK_MATCH`; inspect only after the direct sources.

Do not expand the remaining campaign arms automatically. First inspect these
bounded sources and decide whether the uncovered differentiable-estimation
facet needs a separately scoped campaign.

## Decision And Inference Status

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept seed-campaign repair for this lane | Passed deterministic, legacy, adversarial, canary, live, replay, and full-suite gates | No engineering veto fired | held-out relevance has three routing errors | use repaired v3 campaign for bounded nominations with review | product/default readiness |
| Preserve historical schemas | Passed | no implicit migration | old artifacts retain known weak semantics | read-only replay only | historical output is scientifically correct |
| Accept current live shortlist as metadata queue | Passed as nomination artifact | technical source inspection pending | two non-seed papers may not match the downstream target | inspect bounded queue | centrality or technical relevance |
| Declare tested ResearchAssistant suite green | Passed: `1900/1900` executed tests | final suite left Git status unchanged | external independent review blocked by tenant policy; held-out relevance still limited | permitted independent review before merge | scientific or product readiness |
| Declare held-out relevance solved | Failed | 3/8 routing mismatches | small synthetic held-out set | new development corpus before another confirmation set | universal relevance quality |
| Declare current DynareMCP document-QA integration supported | Failed | historical command retired | no contract-compatible replacement identified | version or redesign the cross-repository interface if still needed | general DynareMCP failure |

| Inference row | Status |
| --- | --- |
| Hard veto screen | No engineering veto; full suite green; held-out routing errors preserved |
| Statistically supported ranking | Not applicable and not supported |
| Descriptive-only differences | candidate counts, citations, provider counts, live result volumes, and held-out 5/8 agreement |
| Default readiness | repaired v3 path is implemented for this isolated branch; no merge/default promotion occurred |
| Next evidence needed | independent code review before merge; source inspection of the bounded queue; new development corpus for relevance repair |

## Post-Run Red Team

The held-out errors show the strongest alternative explanation directly: the
policy is not simply conservative; it can still over-select one-facet matches
and over-route generic overlap to review. Conversely, tightening the rule may
lose relevant papers with weak metadata. The evidence would be overturned if
independent review finds schema mixing, historical replay drift, weakened
tamper checks, a selected adversarial false positive, or live replay failure.
The weakest evidence remains substantive relevance of the two non-seed live
selections because neither was technically read in this run.

No commit, push, merge, package install, GPU run, training, HMC, posterior
experiment, publication action, or `dsge_hmc` edit was performed.
