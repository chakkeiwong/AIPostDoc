# Maliar Method Critical Literature Survey Reconstruction Plan

Date: 2026-07-30

Status: `EXECUTED_CRITICAL_SURVEY_CANDIDATE_HUMAN_READER_PENDING`

Scope: literature, mathematical exposition, and critical synthesis only. This
plan does not authorize solver implementation, training, GPU work, filtering,
likelihood construction, HMC, posterior computation, a default change, commit,
push, or publication.

## Why Reconstruction Is Required

The 28-page candidate at
`10_synthesis/maliar_method_literature_survey_2026_07_30.pdf` is rejected as a
literature survey. It is a useful source-led tutorial of Maliar, Maliar, and
Winant (2021), followed by compressed thematic summaries and search-accounting
material. It does not provide the sustained paper-level readings, intellectual
development, common method comparison, critical adjudication, or cumulative
synthesis expected of a technical literature survey.

The rejected document remains an immutable baseline. Reconstruction will use a
new TeX/PDF name and will reuse correct teaching or mathematical material only
where it advances the new survey argument.

## Research Question

How did methods for solving nonlinear and high-dimensional dynamic economic
models develop from projection and parameterized-expectations traditions into
simulation-based and neural residual methods; what exactly does the 2021
Maliar--Maliar--Winant method add; how does it compare with contemporary and
subsequent neural approaches; and which improvements follow from unresolved
weaknesses in the published evidence?

## Reader Contract

The target reader is a macroeconomist who knows optimization, conditional
expectation, and basic dynamic programming but has not read the central papers.
From the survey alone, that reader must be able to:

1. explain the numerical object that each method family approximates;
2. reconstruct the main algorithm, assumptions, and evidence of every central
   paper;
3. explain why each methodological turn followed from a limitation of an
   earlier method;
4. compare methods on a stable set of mathematical and computational
   dimensions;
5. distinguish published demonstrations, mathematical consequences, local
   interpretations, and unchecked questions;
6. identify conflicts or non-comparabilities in the reported evidence;
7. state what is known about integration, state coverage, constraints,
   representation, optimization, scaling, and validation;
8. derive the proposed Maliar improvements from named unresolved findings; and
9. identify screened but irrelevant families without mistaking screening
   volume for scholarly contribution.

## Evidence Contract

### Exact baseline

The baseline is the published Maliar, Maliar, and Winant (2021) article, DOI
`10.1016/j.jmoneco.2021.07.004`, read alongside its captured notebook as an
implementation witness. Classical and successor methods are compared to the
published mathematical target, not to a local `dsge_hmc` implementation.

### Primary pass criterion

One rendered report must contain, in its main reader path:

- a self-contained statement of the economic and numerical problem;
- an explanatory historical development rather than a chronological list;
- sustained technical readings of every central source;
- a common-dimension comparison grounded in those readings;
- critical evaluation of baselines, accuracy measures, model differences,
  computational budgets, and theoretical support;
- cumulative conclusions after every method family;
- a research agenda derived from unresolved literature findings; and
- a compact search-method section with exhaustive dispositions outside the
  main intellectual argument.

### Vetoes

- a central source is represented from metadata, abstract, introduction, or
  conclusion alone;
- a paper is named without teaching its problem, target, algorithm, evidence,
  contribution, limitation, and relationship to adjacent work;
- a table introduces a method before prose and equations teach it;
- the main text becomes either a paper catalogue or a thematic essay whose
  judgments lack paper-level evidence;
- training loss, citation count, source count, or page count becomes evidence
  of solution quality or survey quality;
- unequal models, tolerances, hardware, or compute budgets are treated as a
  controlled ranking;
- implementation claims are inferred from mathematics or mathematics from
  official code without checking the relation;
- the survey proposes an improvement without a named literature finding,
  mechanism, test, and falsifier;
- blocked or technically unread sources support substantive claims;
- search accounting or irrelevant records displace the literature discussion;
  or
- compilation or author self-review is described as human-reader acceptance.

### Explanatory-only diagnostics

Word count, page count, citation count, search-hit count, equation count,
section count, compile status, and automated structure checks diagnose omissions
or rendering defects. None establishes scholarly adequacy or reader
comprehension.

### What passing will not establish

The survey will not establish a globally convergent solver, a superior method,
an implemented improvement, target-model accuracy, downstream likelihood or
posterior validity, universal literature completeness, or publication
readiness.

## Central Source Matrix

A central source must receive a PI-style reading note before it carries an
important conclusion. The note must cover problem/model, assumptions and
timing, mathematical target, approximation, integration, state sampling,
constraint treatment, optimizer or iteration, experiments and comparators,
reported findings, limitations, relation to Maliar, and exact inspected
sections or appendices.

| Family | Central sources | Required function in the survey |
| --- | --- | --- |
| Parameterized expectations | Den Haan and Marcet (1990) | Show how an expectation function becomes the approximation target and how simulation closes the fixed point |
| Projection and validation | Judd (1992); Judd, Maliar, and Maliar (2011); Judd et al. (2014); Judd, Maliar, and Maliar (2017) where accessible | Teach residual projection, simulation-based grids, adaptive domains, and independent error assessment |
| Seed neural method | Maliar, Maliar, and Winant (2021) | Reconstruct the three objectives, AiO identity, state generation, experiments, and source-level limitations |
| Direct neural competitors | Azinovic, Gaegauf, and Scheidegger (2022); Han, Yang, and E (DeepHAM); Valaitis and Villa; Eftekhari and Scheidegger | Compare equilibrium residual learning, actor-critic/value-policy learning, projection, and high-dimensional representation |
| Neural successors and stabilizers | Azinovic and Zemlicka; Deep-MacroFin | Evaluate economic architecture, homotopy, continuous-time residuals, constraints, and reported scalability without pretending the targets are identical |
| Integration | Rainforth et al.; Pascal | Distinguish nested Monte Carlo bias, AiO, and general off-diagonal bias correction |
| Constraints and objectives | Fischer--Burmeister sources as available; Sobolev training; GradNorm; PCGrad | Separate direct economic-solver evidence from conditional cross-domain transfer proposals |
| Downstream context | Kase, Melosi, and Rottner; Winberry | Explain why repeated parameter-conditioned solution is relevant while keeping estimation evidence separate from solver-quality evidence |

The central matrix may expand when technical reading reveals a necessary
predecessor or comparator. It may contract only with an explicit technical
irrelevance or access reason.

## Common Comparison Protocol

Every central method will be examined on the same dimensions:

1. economic model and equilibrium concept;
2. object approximated: value, policy, conditional expectation, residual, or
   entire equilibrium map;
3. function class and treatment of dimensionality;
4. state-domain construction and sampling distribution;
5. expectation/integration estimator;
6. equality, inequality, complementarity, and identity enforcement;
7. numerical iteration or optimizer;
8. accuracy criterion independent of the fitted objective;
9. comparator, model identity, tolerance, and compute-budget fairness;
10. theoretical result, if any;
11. empirical or numerical evidence actually reported; and
12. contribution, limitation, and relation to adjacent work.

No cross-paper ranking is permitted unless these dimensions make the evidence
commensurable. Otherwise the survey will state what each demonstration shows
and why the results cannot establish a ranking.

## Reader-Facing Architecture

### Part I: The problem that created the literature

Teach the dynamic solution object, a running consumption-saving example,
conditional expectations, dimensionality, occasionally binding constraints,
and the distinction between fitting and independent verification.

### Part II: Before neural networks

Develop parameterized expectations, projection/collocation, simulation-based
grids, sparse/adaptive domains, and value-function methods as responses to
specific numerical obstacles. Treat the major papers in technical depth and
finish with what these traditions already solved and what remained difficult.

### Part III: Maliar--Maliar--Winant in full

Reconstruct lifetime-reward, Euler, and Bellman routes; derive AiO; explain
state simulation and SGD; inspect both experiments; preserve the Fischer--
Burmeister differentiability and Bellman return-factor findings; then state
exactly what the paper demonstrates and leaves open.

### Part IV: Competing neural designs

Teach Deep Equilibrium Nets, DeepHAM, machine-learning projection, learned
high-dimensional representations, homotopy-stabilized networks, and
Deep-MacroFin. Each major paper receives a sustained treatment before a
family-level comparison.

### Part V: Five unresolved design questions

Synthesize integration, state coverage, constraint enforcement,
representation/optimization, and validation. Each question begins from a
failure exposed in Parts II--IV, examines the relevant papers, and ends with a
cumulative verdict and remaining uncertainty.

### Part VI: What should be improved, and why

Derive a ranked but untested agenda. For every proposal give the diagnosed
weakness, source support, proposed mechanism, target preserved or changed,
fair comparator, outcome criterion, veto, and falsifier.

### Supporting material

Put search strategy, disposition definitions, irrelevant families, blocked
sources, and the exhaustive ledger route after the scholarly conclusion. They
support coverage but do not carry the argument.

## Gap-To-Repair Audit

| Rejected-survey gap | Required repair | Acceptance question |
| --- | --- | --- |
| No genuine scientific opening | Part I defines the problem, stakes, and questions | Can the reader explain why a dynamic solution is hard and what evidence would count? |
| No intellectual history | Part II uses limitation-to-response transitions | Can the reader explain why PEA, projection, simulation, sparse domains, and neural methods appeared? |
| Thin individual-paper discussion | Central-source reading notes and sustained treatments | Can the reader reconstruct every central paper without opening it? |
| Methods compared before being taught | Method exposition precedes comparison | Can the reader state the target and algorithm before seeing the comparison? |
| No stable comparison dimensions | Twelve-dimension protocol | Are judgments traceable to like-for-like dimensions or explicitly non-comparable? |
| Weak critical evaluation | Evidence, limitation, and fairness paragraphs for every paper | Does the survey separate reported results from what they establish? |
| No cumulative synthesis | End-of-family belief updates and remaining questions | Does each Part change what the reader should believe and necessitate the next Part? |
| Generic improvement agenda | Literature-finding-to-hypothesis chains | Does each proposal have sources, mechanism, test, veto, and falsifier? |
| Equations without enough teaching | Running example, motivation, term reading, limiting case | Can the reader explain why each important equation appears and what it means? |
| Search accounting substituted for review | Compact post-conclusion methods appendix | Could search details be removed without destroying the substantive argument? |

## Skeptical Plan Audit

### Wrong baselines

The rejected plan effectively used “can the reader reconstruct Maliar et al.?”
as its primary baseline. That is a tutorial baseline, not a survey baseline.
This plan instead compares the literature against the dynamic-solution problem
and compares the seed paper against classical and neural alternatives.

### Proxy promotion

Source coverage, technical-note count, page count, compilation, and author
inspection are explicitly explanatory only. The primary criterion is a
reader-reconstructible, source-grounded comparison and cumulative synthesis.

### Missing stop conditions

Drafting stops for a central family if its important source has not been
technically inspected. The source is retrieved and read, demoted with a reason,
or marked unavailable. Prose may continue only with the remaining supported
boundary.

### Unfair comparisons

The common protocol requires model identity, target, error measure, comparator,
and compute conditions. Incommensurable numerical results are described, not
ranked.

### Hidden assumptions

The reader prerequisites, source version boundary, central-source definition,
and distinction between solver evidence and downstream estimation are stated.
Cross-domain ML ideas remain conditional transfers unless economic-solver
evidence exists.

### Stale context

The 2026-07-30 human verdict overrides the earlier author-side
`SELF_CONTAINED_LINEAR_TEACHING_CANDIDATE` status. The new artifact will not
inherit that status.

### Environment and artifact fitness

This is a document reconstruction using local public papers and bounded public
retrieval. No GPU, solver environment, or numerical experiment can answer the
survey question. The output is a separately named TeX/PDF plus reading notes
and a source/comparison audit.

### Preflight verdict

`PASS_AFTER_MATERIAL_REVISION`. The plan is fit to execute only because the
tutorial baseline was replaced, sustained paper treatments were restored, and
common-comparison and cumulative-synthesis tests were made primary.

## Execution Order

1. Freeze hashes and structure of the rejected baseline.
2. Build a central-source coverage matrix and close technical-reading gaps.
3. Write or expand PI-style reading notes before using a paper substantively.
4. Draft one new survey in the architecture above, reusing verified teaching
   material but not the old argument structure.
5. Audit every central paper against the twelve comparison dimensions.
6. Audit every Part for a taught method, evidence judgment, belief update, and
   necessary next question.
7. Compile and inspect the rendered PDF continuously.
8. Record source, mathematics, comparison, teaching, and typography verdicts.
9. Present the new PDF as a critical-survey candidate pending the PI's actual
   reader verdict.

## Completion Rule

Execution is complete when all planned central papers are technically read or
explicitly bounded; every gap-to-repair row has reader-facing evidence in the
new PDF; the source and comparison audits pass; and the PDF compiles and has
been inspected. The final status must remain
`CRITICAL_SURVEY_CANDIDATE_HUMAN_READER_PENDING` until the PI reads it.

## Execution Result

Execution completed on 2026-07-30. The separately named 40-page reconstruction
is bound at:

`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_synthesis/maliar_method_critical_literature_survey_2026_07_30.pdf`

The PDF SHA-256 is
`0ede887d493624143811f89a081cc81aacfbc4ea8bdebfb74f083000e03d8e8c`.
It compiles without undefined citations, undefined references, or overfull
boxes. All 40 pages were read in ordered segments, and the repaired comparison
tables now precede the synthesis and improvement program.

The source, mathematics, readability, typography, access limitations, and
decision record is:

`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/09_reviews/maliar_method_critical_literature_survey_final_audit_2026_07_30.md`

The whole-document and hierarchy ledgers validate as complete process evidence
against the final hashes. They do not certify human readability or R1. The
remaining action is the PI's continuous read and explicit verdict.
