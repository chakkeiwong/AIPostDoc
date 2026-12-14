# Maliar Method Literature Survey Completion Plan

Date: 2026-07-30

Status: `SELF_CONTAINED_LINEAR_TEACHING_CANDIDATE_HUMAN_READER_PENDING`

Scope: standalone Maliar literature-survey lane, separate from industry DSGE.

## Self-Contained Linear-Teaching Rewrite

The PI's 2026-07-30 reader verdict rejects the first 23-page candidate as a
self-contained explanation. Its literature synthesis and search closure remain
useful, but the report assumes too much knowledge of the primary paper at the
point where the method is introduced. The hash-bound baseline is:

```text
TeX  f828ffc3e88bb2c4b6374fde4e5967f7ebb1b53de5b9a323acc05e2e92278b32
PDF  a7b61124662229f63890ad443799f392db8f9cf935b9ed29f78ca2ddee0e7670
```

The concrete comprehension defects are:

- the opening begins from an abstract residual before defining a dynamic
  economy, its timing, or the household's decision;
- the consumption-saving budget, shock law, borrowing constraint, and kink are
  never written in the report;
- the Euler and Kuhn--Tucker conditions are not derived from the household's
  saving choice;
- the lifetime-reward, Euler, and Bellman routes are compressed into prose and
  an early comparison table instead of being taught on one common example;
- the auxiliary expectation function used in the paper's constrained Euler
  objective is omitted, hiding where AiO actually enters; and
- neural parameterization, stochastic-gradient training, the general Markov
  mapping, and the source experiments are summarized too briefly for a reader
  to reconstruct the method without the paper.

The revised reader contract is stricter. A macroeconomist familiar with utility
maximization and conditional expectation, but who has not opened Maliar et al.
(2021), must be able to derive and explain from the report alone:

1. the household's information, timing, budget transition, borrowing limit,
   policy, and value function;
2. the interior Euler equation, the binding-constraint inequality, and their
   complementarity representation;
3. what each of the three source objectives optimizes and why their numerical
   errors differ;
4. why the constrained Euler route introduces a separate approximation to the
   expected marginal-return ratio;
5. why two conditionally independent shock draws estimate the square of a
   conditional mean whereas reusing one draw estimates a different target;
6. how the neural outputs, state draws, minibatches, and stochastic-gradient
   update fit together;
7. what the consumption-saving and Krusell--Smith experiments actually show;
8. why the four main failure mechanisms remain after successful training; and
9. how each retained or rejected literature family changes the final research
   agenda.

The source claim boundary remains frozen to the published paper, DOI
`10.1016/j.jmoneco.2021.07.004`, local source SHA-256
`6ea6f95d3aa00d1a5dc4ffed26c5aa93e2dc1f7f037264f828830eb6f174a081`.
The rewrite may correct notation and source-level mathematical errors only when
the correction is shown explicitly. In particular, it will distinguish the
paper's auxiliary ratio network from the normalized Kuhn--Tucker multiplier,
retain the checked Fischer--Burmeister differentiability correction, and retain
the gross-return factor required by the chain rule in the household Bellman
first-order condition even though the paper's Section 4.1 and equations
(31)--(32) omit it.

Pass criterion: the revised main PDF contains every premise required by the
nine reader outcomes in one continuous argument. Vetoes are unexplained
equations, a paper-by-paper middle, a technical appendix carrying a premise
missing from the main text, source/notation drift, or implementation material
presented as literature evidence. Compilation, page count, and author review
remain diagnostic only. Final acceptance still belongs to the human reader.

## Purpose

Produce a source-grounded, readable literature survey of Maliar, Maliar, and
Winant (2021), its foundations, direct competitors, successors, and plausible
improvement methods. The survey will explain what the method computes, why its
All-in-One (AiO) construction matters, what evidence supports it, where its
limits lie, and which improvements the surrounding literature actually
motivates.

This is a literature and synthesis campaign. It does not authorize a Maliar
adapter, solver training, GPU work, filtering, likelihood construction, HMC,
posterior computation, default changes, or publication.

## Reader And Claim Contract

The primary reader is a macroeconomist or computational economist who
understands dynamic programming and Euler equations but need not know neural
solver implementation details.

After reading the report, the reader should be able to:

1. explain the lifetime-reward, Bellman-residual, and Euler-residual routes in
   the paper and the role of stochastic-gradient training;
2. derive the independent-two-draw AiO identity and state its independence and
   integrability requirements;
3. distinguish the paper's mathematical method, its reported numerical
   evidence, and the captured notebook implementation;
4. place the method relative to simulation-based projection, parameterized
   expectations, value iteration, Deep Equilibrium Nets, neural estimation,
   adaptive-domain methods, and relevant constrained or derivative-aware work;
5. explain which proposed improvements preserve the target and which would
   instead define a different method;
6. understand why the companion notebook's permanent/transitory shock swap is
   a source-code defect but not evidence of a current `dsge_hmc` bug; and
7. identify a ranked future validation agenda without confusing it with work
   already executed.

The report may conclude that a method family is relevant, conditionally
relevant, background, or irrelevant to a specified mechanism. It may not claim
empirical superiority, global convergence, exact replication, posterior
validity, or production readiness without evidence outside this campaign.

## Survey Question And Argument

The central question is:

```text
What does the Maliar--Maliar--Winant residual-learning framework contribute,
where can it fail, and which improvements are best supported by the literature?
```

The report will follow this argument rather than source order:

```text
large dynamic models create approximation and integration bottlenecks
-> Maliar et al. turn economic conditions into trainable expectation losses
-> the AiO operator reduces nested-integration cost but imposes exact
   independence and target-fidelity obligations
-> neural approximation does not remove state coverage, constraint,
   derivative, or validation problems
-> predecessor and competing methods expose distinct possible repairs
-> only improvements that preserve the economic target and improve an
   independent solution criterion deserve later testing
-> the literature supports a ranked future agenda, not a current superiority
   claim
```

## Exhaustive-Within-Scope Search Contract

"Exhaustive" means that every record inside the declared closure surface is
accounted for. It does not mean that private, unindexed, unpublished, future,
or inaccessible literature has been proved absent.

The closure surface is:

1. the complete bibliography of Maliar et al. (2021), with one disposition per
   reference;
2. all technically relevant depth-1 references cited by the seed paper for its
   method, approximation, integration, state sampling, constraints, model
   reduction, and comparisons;
3. bounded depth-2 sources needed to justify an imported equation, estimator,
   improvement mechanism, or evaluation principle;
4. a bounded citing/successor search through OpenAlex, Crossref, Semantic
   Scholar, and arXiv where supported;
5. targeted concept searches for direct neural dynamic-model solvers, AiO or
   nested-expectation variance reduction, simulation-refreshed/adaptive state
   domains, parameter-conditioned solution maps, derivative-aware training,
   complementarity/occasionally-binding constraints, high-dimensional model
   reduction, and solution validation; and
6. official or author-linked code, supplements, working-paper versions, and
   errata for sources that materially affect the survey.

Google Scholar is not an automated provider in this campaign. Its absence is a
coverage limitation, not a zero-result statement. Paywalled sources may be
identified and classified but will not support technical claims unless an
authorized local or public copy is inspected.

## Mandatory Dispositions

Every bibliography row and every retrieved candidate must receive exactly one
primary disposition:

| Disposition | Meaning |
| --- | --- |
| `CORE_METHOD` | Directly establishes or analyzes the Maliar method or one of its defining mathematical objects |
| `DIRECT_COMPARATOR` | Solves materially similar dynamic models with a method that can illuminate a Maliar design choice |
| `IMPROVEMENT_EVIDENCE` | Supports a concrete target-preserving improvement hypothesis |
| `EVALUATION_STANDARD` | Supplies an independent accuracy, uncertainty, or validation principle |
| `DOWNSTREAM_CONTEXT_ONLY` | Relevant only to a possible later estimation use; not evidence about solver quality |
| `BACKGROUND_ONLY` | Teaches a prerequisite but does not discriminate among improvement methods |
| `DUPLICATE_OR_SUPERSEDED` | Same work/version or a weaker duplicate of a retained source |
| `IRRELEVANT_TO_SURVEY` | Does not bear on the method, its limitations, a proposed improvement, or the evaluation standard |
| `BLOCKED_UNAVAILABLE` | Potentially relevant but technical text could not be lawfully inspected |
| `UNRESOLVED_IDENTITY` | Metadata conflict prevents a reliable scholarly identity |

An `IRRELEVANT_TO_SURVEY` row must state why it does not apply. Allowed reason
families include different computational target, generic ML without a dynamic-
model connection, empirical forecasting rather than structural solution,
different inference problem with no transferable method, background economic
application only, or no inspected mechanism linking it to the survey.

Silence, title-only exclusion, and phrases such as "not central" are not valid
irrelevance dispositions.

## Search And Reading Gate

Metadata nominates sources but cannot support technical prose. A source may
enter the report's substantive argument only after inspection of the relevant
method, equations, assumptions, evaluation sections, and appendices. Official
code is inspected when it materially informs an implementation claim, but it
is a witness rather than a mathematical oracle.

For each technically used source, record:

- stable identity and version;
- local PDF/source or access-blocker record and hash;
- exact technical sections and relevant appendix;
- method/assumption/equation/evaluation summary;
- relationship to Maliar et al.;
- what the source establishes;
- what follows only by local synthesis; and
- what remains unchecked.

## Improvement Taxonomy

The survey must inspect, rather than assume, the literature support for:

1. integration and AiO-valid variance reduction;
2. adaptive or simulation-refreshed state coverage, including boundary stress;
3. constraint and regime handling;
4. approximation architecture and model reduction;
5. objective scaling and multi-equation optimization;
6. parameter-conditioned solution maps;
7. derivative-aware accuracy when sensitivities are a downstream requirement;
8. independent accuracy evaluation, error bounds, and uncertainty; and
9. differentiable filtering or HMC only as downstream context.

Each family must be labeled `supported candidate`, `conditional candidate`,
`background only`, `irrelevant to the Maliar target`, or `not checked`.
Downstream relevance alone cannot promote a solver improvement.

## Skeptical Plan Audit

The plan passes preflight for literature work because:

- the baseline is the published paper and source equations, not the defective
  notebook call or current SmallNK code;
- metadata rank, citation counts, download availability, and document volume
  are nomination signals only;
- the seed bibliography and retrieved search set have explicit closure and
  stop rules;
- blocked full text remains blocked rather than being inferred from an
  abstract;
- implementation plans and numerical proxies cannot substitute for the
  reader-facing survey; and
- the final artifact is a LaTeX/PDF report, not merely a registry or review
  packet.

Material risks are stale post-2021 coverage, version mismatch, false
irrelevance classifications, source-order prose, and overemphasis on downstream
HMC. Early diagnostics are multi-provider search, row-level dispositions,
technical-reading gates, an argument-first outline, and a final whole-document
source/readability audit.

## Stop Rules

The search may stop when:

- every seed bibliography entry has a disposition;
- every retrieved candidate has a disposition and provenance row;
- every required facet has at least one technically inspected source or an
  explicit `BLOCKED_UNAVAILABLE`/`not checked` gap;
- depth-1 citation roles are closed and depth-2 expansion produces no new
  equation, mechanism, evaluation, or direct-comparator role within two
  consecutive bounded query/inspection rounds; and
- remaining candidates are duplicates, background, explicitly irrelevant, or
  blocked with recorded access attempts.

Provider caps, rate limits, and missing Google Scholar automation remain
coverage limitations. They do not permit a completeness claim beyond the
recorded surface.

## Reader-Facing Deliverables

The canonical report will be created under:

```text
docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/
  10_synthesis/maliar_method_literature_survey_2026_07_30.tex
  10_synthesis/maliar_method_literature_survey_2026_07_30.pdf
```

Supporting evidence will include:

```text
02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.md
02_citation_closure/search_campaign_manifest_2026_07_30.md
10_synthesis/maliar_method_literature_survey_references_2026_07_30.bib
09_reviews/maliar_method_literature_survey_source_audit_2026_07_30.md
```

The report must teach the method before comparing it, introduce equations only
after their need is clear, distinguish source result from local synthesis, and
integrate limitations where they matter. The exhaustive disposition ledger is
a sidecar; it must not become a paper-by-paper appendix that carries premises
missing from the report.

## Acceptance Boundary

Completion requires a compiled and visually inspected report, current source
and mathematical audits, complete declared disposition coverage, and a
whole-document cold-reader packet. Author self-review cannot provide final
human acceptance. The terminal status before that verdict is:

```text
SELF_CONTAINED_LINEAR_TEACHING_CANDIDATE_HUMAN_READER_PENDING
```

## Completion Record

The first author-candidate survey was completed on 2026-07-30 and then rejected
by the PI as insufficiently self-contained. It is preserved by the baseline
hashes above rather than treated as the final reader artifact. The replacement
canonical PDF is 28 pages and was compiled successfully and inspected in full.
Its declared
search surface contains 986 uniquely screened rows: all 39 seed-paper
references, all 102 exact OpenAlex citing works, 14 successful bounded
ResearchAssistant campaign reports, and the depth-2 sources needed for the
survey's equations and improvement mechanisms.

Every row has exactly one primary disposition. In particular, all 661
`IRRELEVANT_TO_SURVEY` rows have an explicit reason explaining why the work
does not apply to the Maliar method, its limitations, a target-preserving
improvement, or an independent evaluation standard. The ledger separately
retains three `BLOCKED_UNAVAILABLE` rows and 22 `UNRESOLVED_IDENTITY` rows; they
are not silently treated as irrelevant. Seventeen inspected source/version
rows are authorized to support technical claims.

The final disposition counts are:

| Disposition | Count |
| --- | ---: |
| `BACKGROUND_ONLY` | 209 |
| `BLOCKED_UNAVAILABLE` | 3 |
| `CORE_METHOD` | 1 |
| `DIRECT_COMPARATOR` | 28 |
| `DOWNSTREAM_CONTEXT_ONLY` | 4 |
| `DUPLICATE_OR_SUPERSEDED` | 12 |
| `EVALUATION_STANDARD` | 6 |
| `IMPROVEMENT_EVIDENCE` | 40 |
| `IRRELEVANT_TO_SURVEY` | 661 |
| `UNRESOLVED_IDENTITY` | 22 |

The authoritative row-level record is
`02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.jsonl`;
the readable ledger and summary explain the screening boundary. Exhaustive
coverage here means complete disposition of the recorded seed bibliography,
OpenAlex citing set, provider campaigns, and required depth-2 sources. It does
not assert coverage of private, inaccessible, unindexed, future, or unsupported
Google-Scholar-only literature.

The final report and evidence are:

- `10_synthesis/maliar_method_literature_survey_2026_07_30.tex`
- `10_synthesis/maliar_method_literature_survey_2026_07_30.pdf`
- `10_synthesis/maliar_method_literature_survey_references_2026_07_30.bib`
- `02_citation_closure/exhaustive_source_disposition_ledger_2026_07_30.md`
- `09_reviews/maliar_method_literature_survey_source_audit_2026_07_30.md`

No implementation, solver training, filtering, likelihood, HMC, posterior, or
default work was performed. The only remaining substantive gate is an
independent prepared reader's judgment on this exact PDF; neither author review
nor automated validation can accept the survey on the reader's behalf.

## Self-Contained Rewrite Completion Record

The replacement report now teaches the source method in one continuous order:

```text
household decision and timing
-> borrowing constraint and complementarity
-> Bellman representation
-> lifetime-reward, Euler, and Bellman learning routes
-> constrained AiO construction
-> neural outputs, artificial data, and stochastic-gradient update
-> source experiments
-> failure-mechanism literature
-> independent evaluation and ranked research agenda
```

The main report now contains the household objective, cash transition, income
law, borrowing limit, interior Euler condition, Kuhn--Tucker cases, exact
Fischer--Burmeister relation, Bellman equation, all three training objectives,
the auxiliary expected-return approximation, the two-draw AiO derivation and
worked numerical example, the Bellman derivative target, neural output
transformations, stochastic-gradient update, general Markov mapping, and the
consumption-saving and Krusell--Smith evidence. No premise in that chain is
delegated to the source paper or a sidecar.

The source-led reread also added two direct corrections:

- the exact Fischer--Burmeister expression has the correct complementarity
  zero set but is semismooth, not classically differentiable at the origin;
- the paper's Section 4.1 prose and equations (31)--(32) omit the gross return
  `R` from the Bellman-policy first-order ratio. Equation (21) implies
  `beta R E[V_w(s')]/u'(c)` by the chain rule. The displayed source quantity is
  wrong relative to that transition unless `R=1` or the derivative is
  redefined; neither is stated and the calibration uses `R=1.04`. The captured
  notebook implements only the Euler route, so whether the omission entered
  separate Bellman code is not checked.

Final artifact identity:

```text
Main TeX  5c4bf84ffa8bb12b499aba5de31a1969b3b5fe60b7304e60dc33f2ac08953d05
Core TeX  89e2a454d19a52b41c9c4d0f274f3b6cb7750f32c7b4c131e6ceb4badbf792c5
PDF       011efc81fa2079f4a31704ec74a1f7f5a23ad985f1035810bdc2940a1eb53305
Bib       a92a752fed5d006f723ad84b8aa72f4f6a6fc7371478e491215dcaf766ff20c5
```

The PDF has 28 pages. All pages were inspected in ordered normal-resolution
slices, with page 4 and page 8 separately re-inspected after the final timing
and Bellman corrections. Compilation has resolved references and citations.
The only remaining log warning is a visually benign 1.6-point overflow in the
`Rank` header of the already-inspected agenda table.

The terminal author-side status is:

```text
SELF_CONTAINED_LINEAR_TEACHING_CANDIDATE_HUMAN_READER_PENDING
```

This status does not certify comprehension. It means the earlier named
omissions have been repaired in the PDF and the artifact is ready for the PI's
continuous reading without the original paper open.
