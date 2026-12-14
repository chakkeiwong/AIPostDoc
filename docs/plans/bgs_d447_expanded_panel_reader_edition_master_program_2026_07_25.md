# BGS D447 Expanded Panel Reader Edition

Date: 2026-07-25

Status: `plan_reviewed_ready_for_execution`

## 1. Objective

Produce a substantially expanded, source-faithful reader edition of the D447
committee report for a mixed scientific panel whose members may know little or
nothing about macroeconomics, DSGE models, quantitative easing, or occasionally
binding constraints.

The edition must let that reader understand, in order:

1. why quantitative easing is an important and intellectually interesting
   macroeconomic problem;
2. what a macroeconomic model is trying to do;
3. what `dynamic`, `stochastic`, and `general equilibrium` mean in this case;
4. how the relevant model is built from established literature;
5. how the proposed QE mechanism works economically and mathematically;
6. why the BGS paper's published equations, code, and outputs do not yet
   determine one unambiguous structural object; and
7. what the available evidence supports, what it cannot support, and why.

The document is an explanation of the BGS scientific problem. It is not a
short audit summary, a list of paper defects, a governance record, or a
replacement for the retained technical evidence.

The expected output is materially more expansive than the 311-page D447
baseline. No artificial upper page target is imposed, but a candidate that is
substantially shorter, denser, or less derivational than D447 fails the intent
of this program unless every removed unit has a documented scholarly reason.
Teaching, staged algebra, examples, interpretation, and transitions are
expected to increase length.

## 2. Governing Baseline And Boundaries

### Baseline

- TeX: `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex`
- PDF: `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf`
- Baseline TeX SHA256:
  `c5cfc66061ce90b053cf7e1df6eb770bababfcda85aa54c26546437037da0690`
- Baseline PDF SHA256:
  `e38dfcbdc65f93fa1d20c4326b5c73c7573856517f8346d4874a3672a5b5a7b7`
- Baseline length: 311 rendered pages.

The existing full-content reader edition is diagnostic evidence and a useful
source of repairs, but it is not the new baseline and does not define the new
target. In particular, it still assumes too much macroeconomic background and
its source-led derivations remain uneven.

The rejected 36-page synopsis is permanently excluded as a readability
baseline or target. Its existence is a preservation warning, not a model for
the new edition.

### Scientific and editorial boundaries

- Preserve the scientific conclusions unless a checked source, derivation, or
  artifact requires a correction.
- Preserve the complete D447 technical corpus: equations, figures, tables,
  citations, examples, source qualifications, implementation details, and
  negative results.
- Do not claim final full-BGS model recovery, publication-grade posterior
  convergence, exact structural OBC/QE/CBL effect-size validation, exact
  Appendix I--L same-object replication, or proof that the paper is wrong.
- Do not author a new Dynare/pydsge model, calibrate, estimate, simulate, or
  promote a scientific default under this editorial program.
- A missing scientific fact remains marked as unresolved; prose may not fill
  a source or model gap by invention.

## 3. Target Reader And Reader Promise

### Primary reader

A chemist, physicist, engineer, or other technically trained committee member
who is comfortable with equations and mechanistic reasoning but does not know
macroeconomic vocabulary, DSGE conventions, the BGS paper, or the repository
history.

### Reader promise

After reading the main route, the reader should be able to explain without a
paper, repository, or oral rescue:

- what QE is and why it was used when short-term rates reached a lower bound;
- why the BGS result (investment up, inflation down, consumption down) is
  surprising;
- why a model is needed instead of a simple correlation or before/after plot;
- what each actor in the model does and what each major equation means
  physically;
- how the literature supplies the model's components;
- how the mechanism produces the reported sign pattern;
- why the public BGS materials leave several different structural readings;
- how each reading changes a downstream economic object;
- why output replay, cross-software agreement, posterior diagnostics, and exact
  lower-bound solution are different tests; and
- what conclusion the committee can responsibly draw.

### Reader starting-state rule

No section may rely on a reader already knowing DSGE, Euler equations, FOCs,
Lagrange multipliers, steady states, log-linearization, stochastic discount
factors, occasionally binding constraints, or Bayesian posterior diagnostics.
Each term may be introduced using ordinary language first, then defined in the
smallest formal setting needed, then reused consistently.

## 4. Core Story Spine

The main route must follow this intellectual journey, not the order of the
source files:

```text
QE became necessary when the short-term rate could not be cut further
-> asset purchases might work through more than one channel
-> the BGS result has a surprising sign pattern
-> a mechanistic model is needed to separate competing explanations
-> a simple economy teaches the model grammar
-> the literature supplies household, firm, bank, and lower-bound components
-> the combined mechanism explains how investment can rise while inflation and
   consumption fall
-> attempting to reconstruct the BGS object reveals several consequential
   source/code/model branches
-> each branch is derived, propagated, and tested rather than merely listed
-> the evidence supports a restricted reconstruction and author-output result,
   but not a unique full structural model or every stronger claim
```

The story must create curiosity through a scientific puzzle. The reader should
want to know how an apparently expansionary intervention can lower inflation
and consumption, and then want to know whether the model actually supports the
explanation. Sections enter as answers to those questions.

## 5. Main-Route Architecture

The following is a planned route, subject to source-grounded refinement after
the complete baseline diagnosis.

### Part I. Why QE Is A Macroeconomic Problem

Begin with the financial crisis, the lower bound on short-term interest rates,
and the practical reason central banks purchased longer-term or risky assets.
Explain QE without assuming a macro background. Use a simple balance-sheet
cartoon or table before any DSGE notation.

Introduce the BGS surprise only after QE is concrete:

> purchases raise investment while inflation and consumption fall.

Explain why the three movements are not an obvious demand-stimulus story and
what a committee would learn if the mechanism were understood.

### Part II. How Economists Build A Mechanistic Model

Explain why correlation is insufficient and why the research needs a controlled
counterfactual. Introduce a two-period toy economy with households, firms,
banks, a central bank, a budget constraint, and an asset market.

Only then introduce `dynamic`, `stochastic`, and `general equilibrium`, with
the physical-science analogy carefully qualified: the model has accounting and
behavioral equations, but expectations are part of the system and agents react
to anticipated future policy.

Explain an optimization problem, a constraint, a first-order condition, a
steady state, and a linear approximation in the toy economy. This is the
reader's mathematical toolkit, not a glossary.

### Part III. The Literature Builds The Model

Present the literature as a sequence of solved problems:

- a standard macro block for consumption, labor, investment, capital,
  production, inflation, and wages (Smets--Wouters and related sources);
- a constrained-bank block for scarce net worth, asset returns, and portfolio
  balance (Gertler--Karadi and predecessors);
- a lower-bound solution block for a policy rate that may hit zero (OccBin,
  efficient OBC, and related sources);
- the BGS additions: QE purchases, liquidity, measurement, policy rules, and
  the assembled system.

For each component, answer:

1. What concrete problem did this component solve?
2. What is the smallest model object it adds?
3. What assumptions does it require?
4. What does it make possible in the next component?

### Part IV. Deriving The QE Mechanism

Build the causal chain in ordinary language and then in equations:

```text
QE changes who holds assets
-> constrained bank balance sheets change
-> the required return on risky capital changes
-> investment changes
-> installed capital and productive services change
-> marginal cost and inflation change
-> the lower-bound real-rate channel changes consumption
```

This Part must contain the full staged derivations needed by a non-specialist
reader, including household pricing, firm investment and capital, bank
balance-sheet and incentive constraints, central-bank purchases, portfolio
reallocation, production and marginal cost, inflation, the Fisher relation,
and the lower-bound real-rate effect.

### Part V. Reconstructing What BGS Actually Specified

Now invite the reader to inspect the paper. Explain that a printed appendix is
often a compact record of a model, not an executable specification by itself.
Build the BGS system from the literature-derived pieces and identify where the
paper adds or changes them.

Introduce each problem as a question a reader naturally asks:

- Which capital stock is producing today? (C.59/C.62.)
- What does a new bank inherit? (C.77.)
- How is future bank net worth valued? (C.75.)
- What is the long-bond payoff convention? (C.79.)
- Can a zero-steady-state liquidity stock be logged? (C.71/C.81/C.96.)
- What objects complete the system after the printed appendix ends?

For every issue, show two plausible readings, derive the first downstream
equation affected by each, describe the physical/economic difference, identify
source or code evidence, and state what remains unresolved.

### Part VI. The Lower Bound Is A Path, Not A Max Operator

Use a two-period numerical or symbolic example before the full BGS regime
notation. Explain why today's expectations depend on which future periods bind,
why a pointwise `max(0, shadow rate)` is not by itself an equilibrium solution,
and why fixed published masks answer a different question from an endogenous
regime solution.

### Part VII. What The Computational Evidence Can And Cannot Tell Us

Introduce the evidence ladder as a sequence of experiments:

1. Does the declared reconstructed object run?
2. Do pydsge and Dynare evaluate that same declared object?
3. Can stored author outputs be replayed?
4. Are posterior chains exploring one coherent distribution?
5. Does the reconstructed model itself select the lower-bound path?

Use physical-science language of controlled comparisons and instrument
calibration, but explain the differences rather than presenting a scorecard.

### Part VIII. Committee Conclusion

Return to the opening QE puzzle. State the positive conclusion first: the
economic mechanism is coherent and the reported author-output pattern is
reproducible on a declared restricted surface. Then explain why the remaining
model branches, posterior evidence, and lower-bound validation prevent a
stronger full-replication claim.

The conclusion must tell the reader what evidence would change the verdict,
not merely repeat limitations.

### Technical appendices and provenance

Retain the complete D447 technical material, source maps, equation families,
implementation records, Appendix I--L reconstructions, detailed diagnostics,
and development history after the main route or through explicit specialist
exits. Every appendix must state the main-route question it deepens and where
the reader should return.

## 6. Derivation And Equation Teaching Contract

### No orphan equation rule

Every displayed equation in the main reader route must have nearby prose that
answers:

1. Why do we need this equation now?
2. What physical or economic object does each symbol represent?
3. What choices, constraints, identities, or source equations produced it?
4. What assumptions and timing conventions make it valid?
5. What does it establish in the current story?
6. What useful sign, limiting case, or small example makes its meaning vivid?
7. What does it not establish?
8. Why is the next equation or section now necessary?

An appendix display may use a shorter version of this explanation, but it may
not be unexplained if the main conclusion depends on it.

### Staged derivation protocol

For each load-bearing FOC or derived relation, write in this order:

```text
concrete decision or puzzle
-> verbal economic rule
-> level problem and variables
-> objective, constraint, and timing
-> Lagrangian or equilibrium condition
-> derivative term by term
-> first-order condition
-> steady-state evaluation or normalization
-> linearization/log transformation, if used
-> final source-comparable equation
-> physical interpretation and limiting case
-> downstream use in the BGS mechanism
```

Do not jump directly from an objective to a compact FOC. Do not ask the panel
to supply omitted algebra. When a source compresses a derivation, label the
added steps as source-compressed fill-ins or local derivations and preserve the
source equation order and notation unless a reader-facing reason for deviation
is stated.

### Required derivation families

At minimum, the reader route must derive and explain:

- household marginal utility and the Euler equation;
- labor supply and the efficient wage;
- firm production, marginal product, marginal cost, and pricing;
- investment adjustment costs, Tobin's q, and capital accumulation;
- installed capital versus effective capital services;
- bank balance sheets, banker continuation value, and the incentive
  constraint;
- the shadow value of bank net worth and the spread equations;
- central-bank purchases, direct household holdings, and portfolio clearing;
- long-bond pricing and the return/yield mapping;
- liquidity as a zero-steady-state level object and its measurement conversion;
- the BGS nonfinancial and financial linear blocks;
- the lower-bound shadow-rate and regime-path equations; and
- measurement equations connecting model objects to observed series.

### Derivation sufficiency test

For each family, a closed-book reader should be able to answer:

- What was optimized or equated?
- What was held fixed?
- What does the multiplier mean physically?
- Why does the sign have that direction?
- What limiting case makes the mechanism disappear or reverse?
- Which later BGS equation receives the result?

If the answer requires the original paper, an unintroduced source convention,
or a later chapter, the derivation is not complete in the current location.

## 7. Narrative And Human-Teaching Contract

The authorial voice is a patient, curious senior scientist speaking to
technically capable colleagues outside macroeconomics. The prose should be
exact, candid, and lively without becoming informal or theatrical.

Every chapter should contain:

- a concrete opening scene, question, or surprising observation;
- a reason the reader should care about the next object;
- one running example or physical interpretation;
- a visible transition from intuition to formalism;
- a return from formalism to the economic story; and
- a final paragraph explaining what has changed and why the next chapter is
  needed.

Use analogies to chemistry and physics only to open a concept, then state the
economic difference precisely. A model is not a physical law; expectations,
institutions, and counterfactual policy rules are part of the modeled system.

Humor is optional and sparse. It may relieve a dense derivation or expose a
category mistake, but never replaces a definition, mocks the authors, or turns
an uncertainty into a punchline.

Avoid:

- “we now present” openings with no question;
- source-number headings as the main narrative;
- repeated nonclaim catalogues;
- institutional process language in the main prose;
- unexplained acronyms and symbol tables before reader need; and
- boilerplate assurances that the reader can only understand retrospectively.

## 8. Minimal Backstage Records

This program deliberately keeps the process small. Use only:

1. `story_map.md`: the opening puzzle, literature ladder, mechanism chain,
   reconstruction questions, and final verdict;
2. `derivation_map.md`: each load-bearing result, its source anchor, staged
   derivation obligations, notation, and destination in the TeX body;
3. `continuity_map.md`: section entry question, answer, physical interpretation,
   and next question;
4. `preservation_map.md`: disposition of every D447 substantive unit; and
5. `author_read_journal.md`: actual reader confusion, curiosity, repairs, and
   unresolved opacity.

Existing repository validators and rendering tools may refresh structural
diagnostics, but no new controller, schema family, score, approval ladder, or
governance runtime is authorized by this plan.

## 9. Execution Loop

The loop is an authoring loop, not a governance ladder:

```text
read and preserve the complete D447 baseline
-> write and repair the zero-prerequisite panel opening
-> write the toy model and DSGE introduction
-> derive one literature foundation family in full
-> render and read that same chapter
-> repair prose, examples, notation, and omitted algebra
-> continue through the mechanism chain
-> expose and derive one BGS ambiguity at a time
-> complete-Part regression
-> cumulative regression after every two Parts
-> final whole-document reader regression
-> independent panel-reader test
```

Every failed reader test returns to the same TeX chapter. Do not answer a
reader failure by adding a review memo, a new closure chapter, or another
governance section.

The first executable authoring slice is the opening through the first complete
QE mechanism chapter. It must be long enough to teach the panel why QE matters,
what a model is, what DSGE means, and how the first household/bank equations
are derived. A short synopsis cannot pass this slice.

## 10. Preservation And Expansion Checks

Before any prose rewrite, bind a literal copy of D447 outside the source tree.
For the candidate:

- retain every substantive source equation, figure, table, citation, example,
  qualification, implementation result, and negative result;
- allow reordering, consolidation, and relocation only with a row-level reason;
- compare body content, not only metadata or page count;
- record all newly added explanatory paragraphs, worked examples, derivation
  steps, and reader-facing figures/tables;
- reject any candidate that is materially shorter without a complete semantic
  disposition; and
- reject a candidate that merely adds headings, boxes, or route labels without
  new explanation in the TeX body.

Expansion is judged by reader work made possible, not by raw words. A valid
expansion should add actual derivation steps, physical interpretation, simple
examples, motivation, or source-to-model bridges.

## 11. Evidence Contract And Skeptical Preflight

### Primary question

Can a mixed scientific panel understand both the QE mechanism and the precise
reasons the BGS paper cannot yet support a unique full structural claim?

### Exact baseline

The hash-bound 311-page D447 TeX/PDF above. The 346-page reader edition is a
diagnostic comparator only.

### Promotion criterion

Promote only a complete rendered candidate in which a zero-DSGE panel reader
can explain the opening motivation, model construction, staged mechanism,
load-bearing derivations, consequential BGS ambiguities, and evidence-based
verdict without oral rescue.

### Hard vetoes

- candidate is a synopsis or materially shrinks the D447 intellectual corpus;
- the opening assumes DSGE or macro terminology;
- an FOC or mechanism equation appears without staged derivation and physical
  interpretation;
- an ambiguity is listed without showing a changed downstream object;
- the main story is replaced by paper chronology, source inventory, or process
  vocabulary;
- an author-output replay is described as structural validation;
- a source/code mismatch is called a paper error without sufficient support;
- a clean build, equation count, or validator is used as a readability verdict.

### Continuation vetoes

- protected baseline is altered;
- required source/figure/code artifacts are unavailable and cannot be responsibly
  described;
- a central scientific correction is needed but cannot be decided from the
  inspected evidence;
- the manuscript cannot compile or render reliably after repair.

### Explanatory diagnostics only

Page count, word count, equation count, warning count, inventory completion,
contact sheets, and automated style flags are diagnostics. They never promote
the candidate.

### Pre-mortem

The strongest failure mode is an even longer document that still feels like an
AI-generated textbook: more equations, tables, definitions, and caveats, but no
curiosity or causal tension. The earliest discriminating test is the first
reader slice. A panel reader should be able to say why QE is interesting, what
the model is for, and why the first equation is needed before the first
mechanism chapter ends. If not, stop expansion and rewrite the narrative and
teaching sequence.

Other failure modes are:

- expanding the technical archive while leaving the panel route unchanged;
- using physics analogies that conceal rather than clarify economic assumptions;
- deriving algebra correctly but failing to state what the object means;
- replacing paper problems with generic DSGE textbook material;
- adding caveats so frequently that the positive scientific result disappears;
- calling every source ambiguity an error without tracing its consequence; and
- preserving content by copying paragraphs rather than preserving intellectual
  function.

## 12. Author And Independent Reader Tests

The complete candidate requires separate reads, not one combined checklist:

1. **Panel invitation read:** Can a non-macroeconomist state why QE is an
   important problem and what BGS found?
2. **Model-construction read:** Can the reader explain what a model does and
   what DSGE means without relying on the glossary?
3. **Teaching read:** Can the reader follow the toy economy and each staged
   derivation from choices to equations?
4. **Mechanism read:** Can the reader explain the sign pattern investment up,
   inflation down, consumption down?
5. **Forensic read:** Can the reader explain why C.59/C.62, C.75, C.77, C.79,
   and the liquidity convention produce different candidate models?
6. **Evidence read:** Can the reader distinguish replay, same-surface parity,
   posterior diagnostics, and endogenous OBC validation?
7. **Voice and payoff read:** Does the report sound like a thoughtful scientist
   teaching an exciting problem rather than a compliance report?

Each read records actual points of curiosity, confusion, rereading, and loss of
interest. If a body repair occurs after the last read, perform another complete
read. An author read does not satisfy independent panel review.

The independent test should give panel readers only the rendered PDF and ask
for an unaided explanation of the problem, model, mechanism, three paper
problems, and verdict. Do not give them this plan, the source archive, or the
author journal.

## 13. Completion States

```text
plan_created_pending_execution_review
baseline_bound_and_preserved
panel_opening_written
toy_model_and_dsge_foundation_written
literature_foundation_derivations_written
qe_mechanism_derivations_written
bgs_reconstruction_and_ambiguity_derivations_written
computational_evidence_and_verdict_written
author_repaired_and_regressed_independent_panel_reader_pending
independent_panel_review_in_progress
human_accepted_expanded_reader_edition
```

`author_repaired_and_regressed_independent_panel_reader_pending` is the
strongest author-only state. It is not committee acceptance, mathematical truth,
full replication, or product-capability evidence.

## 14. Plan Review Verdict

This plan passes the skeptical preflight with the following explicit reasons:

- It uses the complete 311-page D447 report as baseline, so another 36-page
  regression is structurally disallowed.
- It makes the panel's lack of DSGE background the first reader constraint.
- It requires a toy model and staged derivations before BGS notation and source
  ambiguities.
- It requires physical meaning and motivation for every main-route equation,
  not merely equation presence or prose surrounding existing displays.
- It makes each BGS problem earn attention by propagating alternative readings
  into different economic objects.
- It keeps technical evidence and source fidelity while moving chronology and
  process records backstage.
- It uses one authoring loop and a small set of working records, avoiding a new
  governance runtime or score.
- It defines hard vetoes, continuation vetoes, and non-promoting diagnostics
  before execution.

Execution is not authorized by this plan alone for new model authoring,
simulation, estimation, publication, or claim promotion. The next action is to
review the panel opening and toy-model slice against the frozen reader promise,
then begin the same-artifact TeX authoring loop.
