# WP1 Network-Enabled Retrieval Retry Result

Date: 2026-07-29
Status: `TRANSPORT_GATE_PASSED_METADATA_RELEVANCE_GATE_FAILED`
Plan: `docs/plans/maliar_wp1_network_enabled_retry_2026_07_29.md`

## Outcome

The formal retry succeeded at the policy and provider-access boundary. The
trusted canary returned HTTP 200 from Crossref, OpenAlex, exact Semantic
Scholar DOI lookup, and arXiv. Three fresh ResearchAssistant campaign arms then
completed and passed local replay validation. Crossref and OpenAlex returned
real metadata. Semantic Scholar's broad search endpoint returned HTTP errors
consistent with the separately observed HTTP 429 rate limit; exact DOI lookup
remains available.

The retry did not pass the scientific candidate-quality gate. ResearchAssistant
correctly labels metadata as non-certifying, but its generic facet/token
selector still elevates broad false positives. Selected-row counts therefore
cannot be interpreted as relevant-paper counts.

## Run Manifest

| Field | Value |
| --- | --- |
| DynareMCP commit | `362344505461a4b2dbbceef85de23f1da0b0c5a8` with unrelated dirty work preserved |
| ResearchAssistant commit | `9c0008f5c41b860cc958a23652aee54168248154` with unrelated generated proposal files preserved |
| Environment | local Python 3.11; trusted/network-enabled public HTTPS execution |
| GPU | N/A; metadata-only run |
| Seed | N/A; deterministic provider responses at access time |
| Canary artifact | `10_orchestration/provider_canary_retry_2026_07_29.json` |
| Provider hosts | `api.crossref.org`, `api.openalex.org`, `api.semanticscholar.org`, `export.arxiv.org` |
| Historical artifacts | unchanged |
| New artifacts | three `retry_20260729_*` campaign directories |

## Provider And Campaign Results

| Arm | Requests | Provider rows | Unique records | Selected by generic policy | Provider status | Scientific disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Direct/foundation | 24 | 320 | 170 | 2 | Crossref capped; OpenAlex capped; Semantic Scholar broad search unavailable/rate-limited | Selector failed: both selected rows are false positives; Maliar DOI was recovered but not selected |
| Variance/adaptive | 24 | 320 | 181 | 12 | Crossref capped; OpenAlex capped; Semantic Scholar broad search unavailable/rate-limited | Nomination pool only; contains generic variance-reduction literature and no established AiO-target improvement |
| Neural/downstream | 33 | 373 | 209 | 12 | Crossref capped; OpenAlex mixed available/capped; Semantic Scholar broad search unavailable/rate-limited | Contains plausible technical-inspection candidates mixed with clear false positives |

All three campaign directories pass `validate_seed_paper_campaign` against the
ResearchAssistant schemas and hashes.

## Plausible Technical-Inspection Queue

The following rows are nominations only. They require primary-source retrieval
and PI-style technical reading before they can support the survey:

| Candidate | Identifier | Why inspect | Current boundary |
| --- | --- | --- | --- |
| *Deep learning for solving dynamic economic models* | `10.1016/j.jmoneco.2021.07.004` | Exact seed identity recovered in the direct arm | Already primary source; selection failure diagnoses ranking, not source relevance |
| *Estimating Nonlinear Heterogeneous Agents Models with Neural Networks* | `10.21033/wp-2022-26` | Neural solution plus structural estimation on nonlinear HANK | Metadata/abstract only in this retry |
| *Sequential solution for DSGE models with deep neural networks* | `10.2139/ssrn.6835726` | Direct neural DSGE competitor candidate | Metadata only; publication/source status not checked |
| *Deep Learning for Solving and Estimating Dynamic Models in Economics and Finance* | `10.2139/ssrn.6758340` | Recent survey/teaching candidate spanning Deep Equilibrium Nets and estimation | Metadata abstract only; very recent source and technical authority not checked |
| *Solution and Estimation Methods for DSGE Models* | `10.3386/w21862` and chapter DOI `10.1016/bs.hesmac.2016.03.006` | Classical solution/estimation comparator context | Relevance plausible; not a neural improvement by itself |
| *Learning state and proposal dynamics in state-space models using differentiable particle filters and neural networks* | `10.1016/j.sigpro.2025.109998` | Downstream differentiable state-space candidate | Metadata only; relation to HMC target not checked |

The variance arm nominates broad Monte Carlo variance-reduction sources, but
none may be called an AiO-valid improvement without a derivation showing the
required independence and target preservation.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | What is not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept the network-policy repair | Passed: trusted canary and real provider responses | No transport/schema continuation veto | Semantic Scholar broad search remains rate-limited | Keep trusted preflight mandatory | No provider completeness or recall claim |
| Accept campaign artifacts as metadata evidence | Passed: all three replay validations succeed | No artifact-integrity veto | Provider responses are capped and time-varying | Preserve directories and hashes | No source or technical-claim support |
| Reject generic selected rows as a scientific shortlist | Failed: direct arm selected two obvious false positives; other arms mix plausible and irrelevant rows | Scientific relevance veto fired | Better query/relevance policy may improve nomination precision | Apply exact-seed anchoring and stronger required-facet/review gate before another broad selector run | No statement that unselected papers are irrelevant |
| Continue WP1 technical closure | Not yet passed | Literature closure remains incomplete, not direction-rejected | Which nominated sources survive full-text inspection | Retrieve and technically inspect the bounded plausible queue | No improvement-family selection yet |

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard provider/access screen | Passed for all exact canaries; Crossref/OpenAlex campaign transport passed |
| Hard artifact-validity screen | Passed for all three new campaigns |
| Semantic Scholar broad search | Rate-limited/not available through the broad route; exact DOI lookup passed |
| Statistically supported ranking | Not applicable and not attempted |
| Descriptive-only differences | Candidate and selected counts are provider/query-policy outputs only |
| Default readiness | Failed; generic selector is not suitable as an autonomous scientific shortlist |
| Next evidence needed | Primary-source inspection of the bounded plausible queue plus stronger relevance-policy validation |

## Post-Run Red Team

Strongest alternative explanation: the selected false positives may be caused
more by the supplied compound topic/facet phrasing than by the generic selector
alone. This does not rescue the current output: a formal scientific campaign
must be robust enough to reject obvious unrelated rows or route them to review,
and the exact Maliar seed should not lose to unrelated candidates.

The result would change if a source-inspected queue showed that the apparently
plausible candidates are technically irrelevant, or if a repaired relevance
policy failed to retain the known seed and reject the retained false-positive
controls. The weakest evidence is substantive relevance because no newly
nominated primary source was read in this run.

