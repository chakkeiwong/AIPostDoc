# Maliar Method Literature Survey: Source, Mathematics, And Readability Audit

Date: 2026-07-30

Status:
`SELF_CONTAINED_LINEAR_TEACHING_CANDIDATE_HUMAN_READER_PENDING`

## Outcome

The survey is a 28-page source-led teaching report. It begins from the
Maliar--Maliar--Winant household's timing, budget, borrowing constraint,
Euler/Kuhn--Tucker conditions, and Bellman equation; derives the lifetime,
Euler, Bellman, and constrained-AiO learning objectives; explains neural
parameterization, artificial state/shock data, stochastic-gradient training,
and the source experiments; and only then separates four principal failure
mechanisms and synthesizes the surrounding literature. No solver
implementation, training, filtering, likelihood, HMC, posterior run, or
default promotion was performed.

Canonical files:

- `10_synthesis/maliar_method_literature_survey_2026_07_30.tex`
- `10_synthesis/maliar_method_literature_survey_self_contained_core_2026_07_30.tex`
- `10_synthesis/maliar_method_literature_survey_2026_07_30.pdf`
- `10_synthesis/maliar_method_literature_survey_references_2026_07_30.bib`

## Survey Question And Evidence Contract

Question: What does the Maliar--Maliar--Winant residual-learning framework
contribute, where can it fail, and which improvements receive the strongest
support from the literature?

Baseline: the published 2021 article, DOI
`10.1016/j.jmoneco.2021.07.004`, not the companion-notebook shock-order defect
or any local solver implementation.

Primary pass criterion: one readable report contains every premise needed to
reconstruct the source household, all three learning routes, the constrained
AiO objective, training loop, source evidence, failure mechanisms, and research
agenda without opening the source paper; it must also restrict technical prose
to inspected sources and account for every screened record.

Vetoes: metadata promoted to technical evidence; blocked access treated as
irrelevance; implementation used as survey evidence; AiO applied outside its
conditional identity; proxy training loss used as solution accuracy; or
irrelevant cross-domain work silently omitted.

Explanatory diagnostics: citation counts, metadata rank, provider agreement,
compile warnings, page count, and automated structural validators. None can
certify source truth or reader comprehension.

The report does not establish an implemented improvement, universal search
completeness, solver convergence, derivative accuracy, likelihood correctness,
posterior validity, or publication readiness.

## Exhaustive Screening Result

The declared closure is complete:

- 39 of 39 seed-paper references are present in the ledger;
- 102 of 102 exact OpenAlex citing works are present;
- 14 successful ResearchAssistant campaign reports are included;
- six additional depth-2 equation/mechanism sources are included;
- 986 unique ledger rows have exactly one primary disposition;
- 661 rows are `IRRELEVANT_TO_SURVEY`, each with a nonempty reason;
- 17 source/version rows have `technical_claim_support=true`;
- three potentially important rows are `BLOCKED_UNAVAILABLE`; and
- 22 rows are `UNRESOLVED_IDENTITY`, including the quarantined misfiled PDF.

The complete machine surface is:

`02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.jsonl`

The complete readable seed and citing-work tables are:

`02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.md`

Examples explicitly irrelevant include fluid mechanics, traffic equilibrium,
nuclear Monte Carlo, chemical kinetics, epidemiology, forestry, empirical
forecasting, programming-language comparisons, option pricing without a solver
connection, and simulated-VAR estimation. *Neural Network Learning for
Nonlinear Economies* was corrected from a false direct-comparator nomination:
it models economic agents learning expectations and equilibrium selection, not
a researcher's numerical policy-function solver.

The exact boundary remains important. This is exhaustive within the recorded
seed, citing, provider-campaign, and depth-2 closure. It does not cover private,
unindexed, future, unsupported-Google-Scholar-only, or inaccessible paywalled
literature.

## Technical Source Gate

Positive method claims rely on inspected technical text, not titles or
abstracts. The retained technical sources cover:

- the published Maliar method and its Sections 2--5;
- the Deep Equilibrium Nets working paper and author-linked repository, with a
  journal-version boundary;
- DeepHAM, Deep-MacroFin, machine-learning projection, high-dimensional dynamic
  stochastic representation, and economics-inspired homotopies;
- Pascal's bc-MC working-paper revision and Rainforth et al.'s nested-Monte-
  Carlo analysis;
- Judd, Maliar, and Maliar (2011) for integration and independent evaluation;
- Kase, Melosi, and Rottner and Winberry for downstream context; and
- Sobolev training, GradNorm, and PCGrad as conditional cross-domain mechanisms.

The published DEQN PDF remained HTTP 403; claims use the inspected author
working paper with that boundary. The sequential neural DSGE paper and the 2026
Scheidegger tutorial remain metadata nominations after SSRN HTTP 403. The main
Judd et al. (2017) lower-bounds article was not technically inspected.

## Mathematical Audit

### AiO Identity

Claimed target:

`(E[f(epsilon) | s])^2`.

Quantity computed by AiO:

`E[f(epsilon_1) f(epsilon_2) | s]`.

Verdict: `correct` under conditional IID shock draws, a common current state
and parameter vector, measurability, integrability, and linear entry of the
conditional expectation before squaring. It is `unsupported` outside this form
without a separate derivation.

Source anchor: Maliar et al. (2021), equation (11) and Definition 2.7; survey
equations (12)--(17).

### Squared Sample Mean And bc-MC

Claimed target: the square of a conditional residual mean.

Ordinary squared sample mean computes the target plus conditional variance
divided by the number of shock draws. Verdict: `wrong relative to the stated
target` at finite shock count unless the conditional variance is zero.

The off-diagonal/bc-MC estimator averages products with unequal shock indices.
Verdict: `correct` and unbiased under the conditional-IID and moment conditions.
Finite samples can be negative. Pascal's stronger MVUE statement requires the
paper's additional distributional/covariance assumptions and is not generalized
in the survey.

Source anchors: Pascal (2024), Propositions 1--3 and Appendices B--D;
Rainforth et al. (2018), reformulation discussion; survey equations (30)--(34).

### Fischer--Burmeister Correction

Claimed target: exact complementarity for nonnegative slack and multiplier.

Exact quantity displayed: `sqrt(a^2+b^2)-a-b`.

Zero-set verdict: `correct` under the stated sign convention.

Differentiability verdict: the source's statement that its sign-reversed exact
FB formula is differentiable is `wrong`. The Euclidean norm is not classically
differentiable at the origin. Along `(t,0)`, the survey convention becomes
`abs(t)-t`, whose one-sided derivatives differ. The exact FB function is
semismooth and differentiable away from the origin.

Smooth-variant verdict: adding positive `2*mu` inside the square root produces
a differentiable function, but its zero equation implies `a*b=mu`, not exact
complementarity `a*b=0`. A limiting or continuation argument is required.

The report and consolidated technical note were repaired to state this directly.
This correction does not reject FB; it separates exact semismooth
complementarity from a smooth modified target.

### Bellman First-Order Return Factor

Claimed target: the first-order condition for the policy maximizing the
household Bellman equation under source equation (21),
`w'=R(w-c)+exp(y)`.

Quantity implied by the chain rule:

`u'(c) - beta R E[V_w(s') | s]`.

Quantity displayed in the paper's Section 4.1 prose and equations (31)--(32):

`u'(c) - beta E[V_w(s') | s]`.

Verdict: the displayed paper quantity is `wrong relative to the stated
transition` unless `R=1` or `V_w` is redefined to absorb `R`. Neither condition
is stated, and the source calibration uses `R=1.04`. The rewritten survey
retains `R` in equation (22) and explains the correction on page 8. The
captured companion notebook implements only the Euler route, so whether the
omission entered separate Bellman code is `not checked`.

Source anchors: Maliar et al. (2021), equations (21), (26), and (31)--(32);
rendered source pages 11--14; survey equations (21)--(23).

## Readability And Rendering Audit

The final report was compiled with:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  maliar_method_literature_survey_2026_07_30.tex
```

Result: success, 28 pages, resolved citations and references. The remaining log
message is a 1.6-point overfull `Rank` header; visual inspection shows no
clipping.

All 28 pages were read at normal resolution in four ordered slices:

- pages 1--7: title, contents, household problem and timing, constraint kink,
  Bellman equation, lifetime route, Euler route, AiO derivation, and constrained
  Euler objective;
- pages 8--14: Bellman route and source correction, route comparison, neural
  outputs, stochastic-gradient loop, general Markov mapping, source
  experiments, integration extension, and entry into state coverage;
- pages 15--21: coverage, complementarity, representation, derivative and
  multi-equation candidates, evaluation ladder, search closure, and explicit
  irrelevance; and
- pages 22--28: ranked agenda, conclusion, dispositions, cold-reader questions,
  and version-qualified bibliography.

Rendered pages are retained under:

`09_reviews/maliar_method_literature_survey_self_contained_render_2026_07_30/`

The earlier whole-document and hierarchy manifests describe the rejected
23-page baseline and are superseded for this artifact:

`09_reviews/maliar_method_literature_survey_whole_document_ledger_2026_07_30.json`
`09_reviews/maliar_method_literature_survey_hierarchy_2026_07_30.json`

They must not be presented as validation of the rewritten PDF. The rewritten
self-contained core contains 18 section/subsection units and 27 displayed
equation/figure/table environments, and the full PDF contains 10,619 extracted
words. Those counts are descriptive only. The author read cannot satisfy the
independent-reader boundary.

## Four-Ledger Decision

| Ledger | Verdict |
| --- | --- |
| Reader comprehension | The rejected baseline's missing household/model premises are now in the main report. Author sequential review finds the household-to-objective-to-evidence chain reconstructible. Independent human reader remains pending. |
| Mathematical integrity | AiO and bc-MC identities are correctly qualified. The exact-FB differentiability defect and the missing gross-return factor in the source Bellman first-order ratio were found and repaired explicitly. No full-paper theorem audit is claimed. |
| Source fidelity | Positive claims are technical-source gated; version and access boundaries are explicit; blocked and irrelevant sources remain distinct. |
| Typography and rendering | 28 pages compile; all pages were inspected at normal resolution; no clipping or broken citation/reference remains. The 1.6-point agenda-table header warning is visually benign. |

## Decision Table

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Treat the survey as a self-contained linear-teaching candidate within its recorded closure | passed on author-side named-defect and rendering checks | no unresolved source, citation, or rendering veto in substantive prose; source Bellman and FB errors are corrected rather than hidden | a human macroeconomist may still find a missing premise, pacing problem, or opaque derivation | obtain an independent whole-report reader verdict on PDF hash `011efc81...3305` without the source paper open | accepted survey, universal completeness, or publication readiness |
| Rank integration, coverage, constraints, representation, parameter conditioning, and cross-domain optimization as research hypotheses | passed for literature support and ordering | every item retains a falsifier and target boundary | no target-specific experiment has tested any candidate | stop at survey; only formulate a later comparison if the PI separately authorizes it | implemented or empirically validated improvement |
| Resume notebook, adapter, training, filtering, likelihood, HMC, or posterior work | failed closed | outside the survey scope and existing no-build boundary | none relevant to the current deliverable | do not implement | solver, inference, or default promotion |

## Final Status

```text
SELF_CONTAINED_LINEAR_TEACHING_CANDIDATE_HUMAN_READER_PENDING
```

The earlier 23-page candidate is rejected as insufficiently self-contained.
The replacement report, screening surface, source corrections, and rendering
have been completed to the new author-candidate boundary. What remains is
exactly the judgment an author cannot supply for their own document: whether a
prepared human reader can reconstruct the method and literature argument from
this exact 28-page PDF without opening the primary paper.
