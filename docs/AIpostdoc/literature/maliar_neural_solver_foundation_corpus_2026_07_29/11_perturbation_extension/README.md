# Perturbation Extension Corpus

This subtree supports the perturbation-method extension of the critical Maliar,
Maliar, and Winant survey.  It preserves public search evidence, central source
texts, technical reading notes, and the comparison with the perturbation and
neural-solver facilities at `dsge_hmc` commit
`4da47bb027d6b019d607b4c2f40af8ff8aef3d36`.

The frozen reader-facing baseline is:

- TeX: `../10_synthesis/maliar_method_critical_literature_survey_2026_07_30.tex`
- TeX SHA-256: `a5d144951cc7e5e8c97bb2f7ff5c661e65aa91604e78a79b73963e60649f615d`
- PDF: `../10_synthesis/maliar_method_critical_literature_survey_2026_07_30.pdf`
- PDF SHA-256: `0ede887d493624143811f89a081cc81aacfbc4ea8bdebfb74f083000e03d8e8c`
- Rendered baseline: 40 pages
- Baseline status: `CRITICAL_SURVEY_CANDIDATE_HUMAN_READER_PENDING`

The extension asks what perturbation approximates, how the literature widens
its useful domain, what the local `dsge_hmc` stack already implements, and how
several admissible local approximations might inform neural training without
being mislabeled a global solution.

The final author-reviewed candidate is:

- TeX: `../10_synthesis/maliar_method_critical_literature_survey_2026_07_30.tex`
- TeX SHA-256: `aeb3260415300c7b362b6bff13e903931556d7a37d557d0d37694cf91227770f`
- perturbation Part SHA-256: `532afcd1579ed3d5ada847e35e862642a9cebaf95f33507f3fea8275b78260cf`
- PDF: `../10_synthesis/maliar_method_critical_literature_survey_2026_07_30.pdf`
- PDF SHA-256: `76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`
- rendered length: 56 pages
- status: `PERTURBATION_EXTENDED_CRITICAL_SURVEY_HUMAN_READER_PENDING`

The frozen 40-page files above remain the pre-extension comparison baseline,
not the current survey candidate.

## Search Boundary

Three completed ResearchAssistant campaigns are preserved byte for byte under
`00_search_campaigns`: foundations, heterogeneous-agent methods, and regimes.
Together they contain 93 metadata requests, 994 provider rows, and 654 unique
provider records before cross-campaign deduplication.  Crossref and OpenAlex
returned capped results.  Semantic Scholar was available for the
heterogeneous-agent campaign and unavailable for the other two.  Later
OpenAlex anonymous-budget exhaustion and Semantic Scholar HTTP 429 responses
are provider limits, not evidence that no additional literature exists.

The intended semi-global campaign did not produce a bundle.  Its exact status
is recorded in `00_search_campaigns/campaign_semiglobal_failed_record.md`.
Semi-global sources are therefore resolved by exact-title and citation-led
retrieval, not by pretending that an empty campaign is a negative search
result.

Broad search false positives are retained in the provider bundles and grouped
in the relevance ledger.  Perturbation theory in chemistry, fluid mechanics,
structural engineering, control, genetics, and generic numerical analysis is
irrelevant to this survey unless an inspected source supplies a specific
method used in recursive economic equilibrium.  Generic Markov-switching,
filtering, neural distillation, mixture-of-experts, PINN, polynomial-chaos,
and Volterra-series records are likewise irrelevant or supporting only unless
a concrete bridge is established.

## Claim Boundary

Search records nominate sources; they do not establish technical claims.
Author or official code is a useful implementation witness, not a mathematical
oracle.  The proposed perturbation atlas and neural correction is an untested
cross-literature synthesis.  Nothing in this subtree establishes a global
solution, a superior neural solver, a valid likelihood or posterior, a new
default, implementation readiness, publication readiness, or human reader
acceptance.
