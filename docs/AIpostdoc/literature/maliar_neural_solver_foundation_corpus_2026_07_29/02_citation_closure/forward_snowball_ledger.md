# Forward Citation Closure Ledger

Date: 2026-07-29

Status: `PROVIDER_LIMITED_NOT_ZERO`

The bounded ResearchAssistant provider campaign did not produce a technically
usable forward-citation sample for the primary paper. Semantic Scholar was
unavailable, while Crossref/OpenAlex routes were capped and not a reliable
successor search. Google Scholar is outside the supported automated route.

This is an access and coverage limitation. It is not evidence that there are
no citing papers or successors. A future source-closure pass should use a
bounded OpenAlex citing-works query or a manually reviewed public export, then
inspect at least one post-2021 neural DSGE successor and one differentiable
filtering/HMC source before family selection.

Required next evidence:

- exact primary DOI query with a stored raw response and retrieval timestamp;
- capped citing-work list with identity, role, source URL, and omission rows;
- technical inspection of the closest post-2021 neural successor;
- explicit duplicate/superseded/version decisions.

## Closure Campaign Update (2026-07-29)

Three narrow ResearchAssistant campaigns were attempted for adaptive coverage,
derivative-aware downstream estimation, and neural DSGE competitors. Each
campaign wrote a durable provider bundle and seed report under
`campaigns/{adaptive_coverage,derivative_downstream,neural_competitors}/`.
All three returned `blocked_all_providers_unavailable` with zero candidates;
Crossref, OpenAlex, and Semantic Scholar were each `not_available`.

This strengthens the access record but does not add technical source support.
The campaigns must not be interpreted as evidence that the requested method
families or successor papers are absent.

## Repaired Campaign And Technical Closure: 2026-07-30

The repaired v3 campaign and bounded exact-source pass supersede the historical
provider-unavailable interpretation for current decisions. The live queue is a
nomination surface only; technical classification follows full-source review.

| Source | Citation/role relation | Technical status | Decision |
| --- | --- | --- | --- |
| Azinovic, Gaegauf, Scheidegger (2022), *Deep Equilibrium Nets* | Maliar primary reference and closest direct neural-solver comparator | 2019 working paper, author-linked code, benchmark source, and trained-weight inventory inspected at commit `6b34fad66f3300a20bd97a715bd00428394d3ac1`; journal PDF blocked | Direct comparator accepted with working-paper/journal-version boundary |
| Kase, Melosi, Rottner (2022) | Post-Maliar solver/estimation extension | 56-page EconStor source inspected | Downstream parameter-conditioned solver and likelihood-surrogate comparator |
| Corenflos et al. (2021) | Downstream differentiable-filter method | Existing paper/supplement/code audit reused | Candidate and veto source; finite-epsilon target is biased and code gaps remain |
| Alenlov, Doucet, Lindsten (2019) | Downstream HMC target boundary | arXiv paper technically inspected | Exact pseudo-marginal targeting requires nonnegative unbiased likelihood and differentiable auxiliary parameterization |
| Frenzel, Ferrari Minesso (2026 metadata) | Newer neural-DSGE solver nomination | Abstract/metadata only; SSRN HTTP 403 | Retain for future technical inspection; no current claim |

This closes the minimum direct-comparator and downstream-source roles needed to
write a target-specific comparison plan. It does not establish forward-citation
completeness, source superiority, or implementation readiness.
