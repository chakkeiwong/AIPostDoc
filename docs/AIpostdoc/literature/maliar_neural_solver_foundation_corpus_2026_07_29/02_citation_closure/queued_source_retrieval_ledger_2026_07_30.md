# Queued Source Retrieval Ledger

Date: 2026-07-30

This is a bounded exact-source pass over four ResearchAssistant nominations,
followed by the closest canonical neural-solver comparator and the downstream
filter/HMC target sources. Metadata is used for identity and routing only. A
direct solver/comparator classification requires technical text inspection.

| Record | Exact identity evidence | Full-text result | Technical classification | Claim boundary |
| --- | --- | --- | --- | --- |
| Frenzel and Ferrari Minesso, *Sequential solution for DSGE models with deep neural networks*, DOI `10.2139/ssrn.6835726` | Crossref, OpenAlex, and Semantic Scholar agree on title/DOI/authors; Crossref and Semantic Scholar index 2026; an earlier campaign reported 2024, retained as a version/date discrepancy | SSRN delivery HTTP 403; no PDF URL from Crossref/OpenAlex/Semantic Scholar; bounded GitHub and RePEc searches found no official code | Direct neural DSGE solver nomination, metadata-only | Abstract suggests four-phase sequential training, but equations, objective, diagnostics, and code are not inspected |
| Shiono, *Combining a DSGE Model with Variational Bayesian Neural Networks*, DOI `10.2139/ssrn.3857010` | Crossref/OpenAlex/Semantic Scholar exact DOI identity; 2021 | SSRN delivery HTTP 403; no public full text in bounded exact route | Neural Bayesian-estimation architecture nomination, not accepted as a solver comparator | No abstract in Semantic Scholar; title alone cannot establish solution target or relationship to Maliar |
| Kase, Melosi, Rottner, *Estimating Nonlinear Heterogeneous Agents Models with Neural Networks*, DOI `10.21033/wp-2022-26` | Crossref/OpenAlex/Semantic Scholar exact DOI identity; 2022 | EconStor PDF retrieved, 56 pages; PDF SHA-256 `6f0b3614e0048c6167bed0690eace0294a19d2f45f62bc202c04fced0198ec17` | Technically inspected neural solver plus downstream likelihood-network method | Source supports parameter-conditioned policy maps, simulation-refresh training, residual screening, and likelihood amortization; no local transfer or superiority claim |
| Scheidegger, *Deep Learning for Solving and Estimating Dynamic Models in Economics and Finance*, DOI `10.2139/ssrn.6758340` | Crossref/OpenAlex exact DOI identity; 2026; Crossref abstract labels it an implementation-oriented script | SSRN delivery HTTP 403; no PDF URL; bounded GitHub search found no repository | Survey/tutorial nomination, metadata-only | Abstract supports broad method coverage only; it cannot serve as a technical comparator or foundation |

Additional technical sources:

| Record | Access | Role | Boundary |
| --- | --- | --- | --- |
| Azinovic, Gaegauf, Scheidegger, *Deep Equilibrium Nets*, DOI `10.1111/iere.12575` | 2019 working paper and author-linked GitHub repository retrieved; journal PDF HTTP 403 | Direct neural-solver comparator | Working-paper/code snapshot is not asserted identical to the 2022 journal version |
| Corenflos et al. (2021), *Differentiable Particle Filtering via Entropy-Regularized Optimal Transport* | Existing full technical/code audit reused | Differentiable-filter candidate and veto source | Finite-epsilon likelihood is biased; audited code has batch/state/gradient gaps |
| Alenlov, Doucet, Lindsten (2019), *Pseudo-Marginal Hamiltonian Monte Carlo*, arXiv `1607.02516v2` | 34-page PDF retrieved and technically inspected | HMC target-preservation source | Exact marginal targeting requires a nonnegative unbiased likelihood estimator and differentiable auxiliary parameterization |

## Durable Access Evidence

Raw exact records are stored under
`02_citation_closure/source_attempts/queued_20260730/` with SHA-256 values in
`retrieval_manifest.json`. Primary source and role rows are also recorded in
the corpus manifest. The three SSRN 403 HTML responses are retained as access
attempts. HTTP 403 is an access blocker for this pass, not evidence that the
papers do not exist or have no public copy.

## Decision

Kase et al. (2022), DEQN, Corenflos et al. (2021), and PM-HMC now pass the
technical-reading gate for their distinct roles. Frenzel remains a newer direct
solver nomination requiring a public copy. Shiono and the 2026 Scheidegger
script remain unresolved metadata rows. The next action is a target-specific
comparison plan, not implementation or default selection.
