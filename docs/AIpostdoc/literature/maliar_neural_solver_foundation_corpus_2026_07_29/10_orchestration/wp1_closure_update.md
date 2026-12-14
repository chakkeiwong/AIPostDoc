# WP1 Closure Update

Date: 2026-07-30

Status: `PARTIAL_WITH_TECHNICAL_DIRECT_COMPARATOR_AND_HMC_TARGET_BOUND`

The bounded closure pass added six role-distinct rows to the corpus. Two
sources have public local PDFs and PI technical notes: Judd--Maliar--Maliar
(2011) and Winberry (2018). Three additional identities were checked through
Crossref/OpenAlex: Aruoba et al. (2006), Maliar--Maliar (2015), Judd et al.
(2017), and Azinovic et al. (2022). Azinovic's publisher PDF returned `403`,
and the Maliar (2015) repository response was a landing page without a direct
file, so those rows remain source-blocked for technical claims.

The ResearchAssistant variance canary completed but returned broad metadata
matches. It was rejected for technical family selection and retained only as
provider evidence. No improvement family is literature-selected yet.

On 2026-07-29, three additional narrow campaigns were run with absolute output
paths so that ResearchAssistant evidence was durably captured in the canonical
DynareMCP corpus. The adaptive-coverage, derivative-downstream, and
neural-competitor reports all returned `blocked_all_providers_unavailable`
with zero candidates and recorded Crossref/OpenAlex/Semantic Scholar as
`not_available`. This is an external-access blocker, not a zero-literature
result.

Forward citation coverage remains `PROVIDER_LIMITED_NOT_ZERO`; the ledger does
not claim no successors exist.

## Decision

The corpus now supports a bounded baseline rationale and two source-grounded
motives: integration/variance accuracy and downstream estimation fidelity. It
still does not support a complete literature survey, a final three-family
improvement selection, or publication prose.

Next required source work: inspect the closest neural comparator or record a
durable access blocker, then add one bounded downstream differentiable
filtering/HMC source and explicit source-anchored claim rows.

## Policy Correction: 2026-07-29

The provider-blocked wording above is historical campaign state and must not be
read as a finding that Crossref, OpenAlex, Semantic Scholar, or arXiv were
unavailable. A trusted read-only canary reached all four public services. The
Maliar DOI resolved in Crossref, OpenAlex, and Semantic Scholar; arXiv returned
HTTP 200 with zero results because the published article is not an arXiv
record. Semantic Scholar broad search returned HTTP 429 while exact DOI lookup
returned HTTP 200.

The initial all-provider `URLError` rows therefore classify the restricted
execution context plus ResearchAssistant's coarse transport diagnostics, not
provider absence or zero literature. WP1 remains incomplete because the
formal campaign must be rerun after network-enabled escalation, but the next
campaign may and should perform that public search. See
`10_orchestration/provider_canary_result_2026_07_29.md` and the formal campaign
network-access gate in the program plan.

## Repaired Campaign And Queue Inspection: 2026-07-30

The repaired v3 ResearchAssistant campaign retained the Maliar DOI as seed
authority and produced a bounded nomination queue. Exact public-source
retrieval then inspected four queued records. Raw Crossref/OpenAlex/Semantic
Scholar records, hashes, delivery attempts, and bounded code-location searches
are recorded under `02_citation_closure/source_attempts/queued_20260730/`.

Kase, Melosi, and Rottner (2022) passed the technical-reading gate through a
56-page EconStor PDF. It extends the Maliar residual-learning approach by
conditioning policy networks on parameters, refreshing states by simulation,
screening parameter regions through a learned residual map, and approximating
particle-filter likelihoods with a second neural network before RWMH. These are
source-grounded candidate mechanisms, not selected improvements.

Frenzel and Ferrari Minesso is a newer direct neural-DSGE solver nomination,
but the current full-text route is blocked by SSRN HTTP 403. The canonical
DEQN comparator by Azinovic, Gaegauf, and Scheidegger is now technically
inspected from a public working-paper PDF and author-linked repository with
analytic, benchmark, continuum-agent, and trained-weight artifacts. The
working-paper/code snapshot is not asserted identical to the 2022 journal
version. Shiono remains an estimation-architecture nomination without
technical text. The separate Scheidegger 2026 script remains a survey/tutorial
nomination.

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept Kase as technically inspected downstream source | Full paper sections and appendices inspected | No source-access veto | local target and code are not mapped | use its mechanisms as hypotheses in a later evidence plan | superiority, transfer, or HMC validity |
| Accept DEQN as direct comparator | Passed with version boundary | journal-version identity and local target mapping remain open | working-paper/code snapshot may differ from journal release | map DEQN mechanisms against Maliar under a target-specific evidence plan | ranking, superiority, or default readiness |
| Accept Frenzel as newer direct comparator | Failed: technical text unavailable | full-text access veto for technical claims | equations, loss, diagnostics, and code unknown | retrieve a public/official copy when available | technical relevance or improvement |
| Select improvement families | Failed closed | target-specific comparison and downstream HMC evidence still open | local target mapping and stochastic uncertainty | write comparison plan before any implementation | literature completeness or default readiness |
| Treat likelihood network as exact likelihood | Rejected | computed quantity differs: learned interpolation versus particle-filter evaluation | downstream approximation error and posterior distortion | require held-out likelihood and posterior-fidelity tests before any use | exact Bayesian inference |

WP1 is now
`PARTIAL_WITH_TECHNICAL_DIRECT_COMPARATOR_AND_HMC_TARGET_BOUND`.
The direct comparator gate is satisfied by the DEQN working-paper/code snapshot
with an explicit journal-version boundary. The differentiable-filter/HMC target
boundary is source-grounded, but no local estimator has passed its exact target
contract. The next action is the source-grounded comparison plan at
`docs/plans/maliar_target_specific_comparison_plan_2026_07_30.md`; training and
`dsge_hmc` changes remain closed.
