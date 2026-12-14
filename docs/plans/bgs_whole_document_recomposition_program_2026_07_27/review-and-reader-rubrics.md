# Review and Reader Rubrics

These rubrics test the rendered proposal, not the completeness of the authoring
program. A real read follows the document from opening to conclusion and records
the reader's experience before the author explains intent or begins editing.

Six meaningful author reads are the normal floor for a new full proposal. They
are not six proofreading passes. Each uses a different reader position and can
force changes to the argument, evidence, ordering, examples, mathematics, or
request. An existing-draft repair may reuse current review evidence and select
the smallest fresh set that covers every affected position, with a written
reason.

## Shared Read Protocol

For every complete read:

1. bind the proposal source/PDF version and put prior review notes aside;
2. read continuously in normal page order and at normal resolution;
3. mark curiosity, confusion, false inference, rereading, and skimming before
   editing;
4. test important section entries using only the preceding page and new
   opening, not a later retrospective explanation;
5. repair the reader-facing proposal, not only the review journal;
6. recheck affected claims, sources, equations, examples, cross-references, and
   downstream promises;
7. rebuild before the next reader position; and
8. if the last scheduled read changes the body, add one further complete read.

After every author or independent-reader repair, ask:

- Is useful material from the preserved corpus still missing, stranded in a
  sidecar, or excluded without a reason?
- What additional source, example, diagram, derivation, counterexample,
  empirical fact, explanation, or implementation detail would make the story
  easier to follow or the proposal more persuasive?

An addition needs a named reader or scholarly purpose. More material is not an
automatic repair.

For `section_reconstruction` and `whole_document_recomposition`, every reader
also receives the declared transformation class and the affected rendered
artifact, but not the author's desired verdict. Readability and transformation
integrity are separate questions: first judge whether the text teaches; then
judge whether the inspected body change supports the class being claimed.
Neither answer substitutes for source or mathematical review.

## Author Reads

### Read 1: Story, Stakes, and Persuasion

Read as an informed colleague encountering the project for the first time.

Ask:

- Does a concrete situation create a question before the method appears?
- Why does the problem matter, and what changes if the familiar account is
  wrong?
- Can I state the main proposition, principal rival, and requested decision?
- Does each section change what I believe or merely report another topic?
- Can I explain why each chapter follows the preceding one, including across
  Part boundaries?
- Does the conclusion answer the opening and pay every important promise?
- Where did I want to continue, and where did the prose become a process report?

Repair triggers: abstract-first openings, method-first motivation, source-order
structure, scattered main claims, defensive nonclaim catalogues, and conclusions
that summarize without resolving. Also repair chapter endings that close a
topic without opening the next question, and chapter openings that announce a
subject without inheriting the reader's prior state.

### Read 2: Teaching and Cognitive Load

Read as a capable learner who lacks the author's repository history.

Ask:

- Does the running example concern the actual research decision?
- Do I feel the need for each new concept before it is named?
- Is one conceptual burden introduced at a time?
- Are symbols defined at first need, and do they retain one meaning?
- Does each important equation move from example to words to notation to
  interpretation?
- Does a simple case lead honestly to the general case, with every dropped
  complication restored or bounded?
- Has a page limit or desire for brevity compressed several teaching steps into
  one dense passage?
- Can I understand a section when I arrive, rather than only after later repair?
- Is every difficult object motivated before its name, notation, first-order
  condition, discount factor, likelihood, regime, or software representation
  is used?
- For each mechanism-bearing equation, can I reconstruct why it is needed,
  where it comes from, what each term means physically or economically, and
  what sign, limiting case, or example checks my understanding?
- Does a technical detour return explicitly to the concrete problem that made
  it necessary and leave one earned next question?

Repair triggers: notation before need, unexplained changes of index or timing,
toy examples that become governing models, dense theorem-style entrances,
multiple new mechanisms in one paragraph, and transitions that only announce a
topic.

Treat “the reader can derive it” as a missing-exposition finding whenever the
derivation carries the mechanism, a sign, a timing convention, an ambiguity, or
the later verdict. A cited equation may be source-grounded and still be
unreadable.

### Read 3: Scholarship and Rivals

Read as a domain scholar trying to decide whether the proposal has earned its
place in the literature.

Ask:

- Are the closest and strongest competitors treated fairly in their own terms?
- Are material claims anchored to inspected technical sources or local
  derivations?
- Is novelty a precise difference in question, mechanism, evidence, or
  capability rather than an adjective?
- Are source results, transfers, local inferences, and project hypotheses
  visibly distinct?
- Which famous, recent, negative, or direct competitor would a skeptical panel
  say is missing?
- Did the literature change the argument, or was it appended after the story?

Repair triggers: decorative citations, abstract-level technical claims,
straw-person baselines, unexamined transfer, prestige as evidence, and omission
registers that never change the proposal.

### Read 4: Mathematics, Measurement, and Identification

Read as the quantitative reviewer responsible for whether the claimed target is
defined and learnable.

Ask:

- Are actors, timing, information, states, actions, laws, normalizations,
  support, and units explicit where the claim requires them?
- Is the quantity actually computed equal to the claimed target?
- How do latent objects become observed records, including missingness,
  censoring, selection, aggregation, and structural nulls?
- What variation and restrictions identify each decision-relevant output?
- Can observationally equivalent mechanisms disagree on the target?
- Are estimator, uncertainty, and comparator claims supported at the evidence
  level stated?
- What decisive equation is wrong, unsupported, heuristic, or not checked?
- If synthetic closure is proposed, does the generator or solver target the
  current model rather than a legacy neighbor?
- Does an exact or independently scored small case precede optimization, and
  does identification determine which coordinates may enter recovery?
- Is a static DGP distinguished from an MDP or dynamic game by explicit state,
  transition, reward, horizon, policy, and strategic-response objects?

Repair triggers: private information silently conditioned on, complete models
without observation laws, fitted uniqueness described as identification,
partial derivatives described as total effects, missing supports or measures,
and numerical success promoted to scientific validity.

### Read 5: Engineering, Feasibility, and Decision Use

Read as an empirical researcher, scientific engineer, and decision owner who
must determine whether the promised work can be carried out.

Ask:

- Can I trace one unit from eligibility and information through action, latent
  response, observation, inference, value, and counterfactual?
- Which scientific choices are frozen, deliberately deferred, or ordinary
  engineering choices?
- Would implementation require inventing an outcome, law, normalization,
  estimator, threshold, or evaluation target?
- Are data, permissions, expertise, compute, ethics review, and external
  dependencies available or merely hoped for?
- Do milestones produce evidence that changes a decision?
- Is the final request proportional to evidence maturity and residual risk?
- Which inherited code and results are exact scientific reuse, engineering-only
  reuse, target-changing adaptation, or non-transferable evidence?
- Can I separate generator correctness, likelihood/solution correctness,
  synthetic identification, recovery, candidate adequacy, and eventual
  empirical feasibility?
- Does each failed synthetic phase trigger the smallest relevant repair rather
  than automatic abandonment or a larger data run?

Repair triggers: module lists without scientific traceability, possible data
called available, timelines that assume away approvals, synthetic tests called
deployment feasibility, and deliverables disconnected from the research
question.

### Read 6: Whole-Document Voice, Rhythm, and Payoff

Read aloud where possible, especially the title, abstract, opening two pages,
section entries, major interpretations, and conclusion. Read as the colleague
deciding whether to recommend the proposal to someone else.

Ask:

- Does the voice sound like a thoughtful investigator or an institutional form?
- Is the prose concrete when teaching and exact when qualifying?
- Do examples, short synthesis passages, figures, and limiting cases give relief
  from dense reasoning without becoming filler?
- Are there memorable moments of insight, surprise, recognition, or payoff?
- Have repeated transitions, throat-clearing, nominalizations, and backstage
  vocabulary made the document lifeless?
- Does page texture support attention: useful headings, paragraphs, whitespace,
  equations, tables, figures, and appendices?
- Can I retell the complete argument as a causal or evidentiary journey rather
  than a table of contents?
- Does the document's length and pacing make sense relative to the concepts,
  evidence, and useful baseline material it promises to teach?
- Does qualification protect a real inference, and does the prose explain why
  that boundary matters to the scientific story or next decision?
- Has cautious language accumulated like a list of side effects, obscuring the
  useful positive result?
- Does gentle guidance, occasional humor, or a memorable analogy make difficult
  material human without weakening rigor?
- After every deep technical passage, can I still say how it changes the
  opening problem and why the next passage follows?

Repair triggers: monotonous paragraph length, repeated “this section” prose,
ceremonial caveats, abstract nouns replacing actors and actions, abrupt equation
walls, duplicated summaries, and a conclusion weaker than the opening promise.

### Read 7: Scaffolding Removal And Transformation Integrity

Use this read for any inherited-document transformation. It is mandatory for
`section_reconstruction` and `whole_document_recomposition`.

Ask:

- Is the reader being shown gates, ledgers, phases, dispositions, audit IDs,
  development history, or repeated reading routes instead of the subject?
- Are nonclaims stated only where a real inferential mistake is plausible, and
  is their relevance explained?
- Did opaque inherited paragraphs actually change where the confusion map said
  they must, or were new openings, transitions, summaries, and boxes wrapped
  around them?
- Is the inherited order still load-bearing despite a new reader architecture?
- Is material body change distributed across the declared scope rather than
  concentrated in front matter or exits?
- Does each exceptionally retained passage already perform the new reader job,
  with a recorded reason?
- Were protected claims, equations, derivations, sources, evidence, examples,
  ambiguity branches, and necessary boundaries preserved despite prose and
  structural change?

Use the warnings `addition_dominant_candidate`,
`front_matter_concentration`, `transition_only_repair`, and
`inherited_prose_survival_inconsistent_with_claim` when supported. These are
transformation verdicts, not aesthetic insults. A candidate may be improved yet
still belong to a weaker transformation class.

## Cold-Reader Questions

Freeze three to seven proposal-specific questions before the author loop. A
default set asks:

1. What concrete problem or decision opens the proposal, and why does it matter?
2. What tempting explanation is insufficient, and what is the main rival?
3. What does the proposal claim we can understand, test, or do?
4. How does the running example lead to the general mechanism?
5. What is one decisive equation or evidence object, and which assumption gives
   it force?
6. What observation would favor, reject, or redirect the proposed account?
7. What decision is the reader being asked to make now?

For a technical long document, add these questions before the pilot:

8. What did the author make me want to understand before introducing the first
   unfamiliar framework or equation?
9. Choose one decisive equation: what problem produced it, how is it derived,
   what does each term do, and what sign or limiting case checks it?
10. Where did an object arrive abruptly or acquire its meaning only later?
11. Which qualification changes my interpretation, and why is it relevant?
12. Can I retell the story after the technical middle without using the table
   of contents or the author's process vocabulary?

Answer from the rendered proposal alone. A missing answer is a repair trigger,
not permission for the author to explain orally.

### Reconstruction Forward-Test Protocol

Freeze the questions before selecting favorable prose. Test the representative
difficult unit first, repair the same unit, and retest it. Then test the
complete containing Part or equivalent multi-section unit with a fresh or
explicitly reset low-context read. Preserve failed answers and candidate
versions.

Record one outcome:

```text
method_qualified_for_scale
method_requires_revision
method_rejected_for_this_document
```

The first outcome authorizes only method scaling. It does not accept the Part,
whole document, scholarship, mathematics, or scientific conclusion.

## Independent Readers

Author role-playing is necessary and never independent evidence. Recruit a
coalition proportionate to the proposal's actual circulation. One person may
cover two positions when genuinely qualified, but do not let one sympathetic
reader stand in for every audience.

### Independent Colleague or Mixed-Panel Reader

Ask for an unaided retelling of the problem, stakes, main proposition, rival,
route, and requested decision. Ask where interest rose, attention fell, and
recommendation became more or less likely.

### Independent Domain Scholar

Ask for the strongest and weakest claims, closest competitor, missing or unfair
source, key assumption, novelty boundary, and evidence that would overturn the
proposal's preferred explanation.

### Independent Quantitative or Empirical Reviewer

Ask the reviewer to audit the decisive derivation, target-versus-computed
quantity, latent/observed distinction, measurement route, identification,
estimator, uncertainty, and discriminating evidence.

For synthetic-closure proposals, also ask the reviewer to trace the current
model into the frozen DGP or solver, compare inherited and current targets,
independently check a tractable likelihood/objective case, audit the
identification-to-recovery registry, and distinguish candidate rejection from
direction rejection. A simulator written by the same team as its validator is
not independent reconstruction by itself.

### Independent Engineer or Research Implementer

For implementation-bearing work, ask for a data-flow/module outline, parameter
and support registry, factor or objective sequence, diagnostics, and test plan.
Record every scientific choice the reviewer could not recover from the proposal.

### Decision Authority

Give the named PI, panel, funder, or owner the repaired proposal and unresolved
questions. Record the explicit decision, conditions, and requested revisions.
Silence, circulation, AI review, or author confidence is not acceptance.

## Review Evidence

For each reader preserve:

- reader position and relevant expertise;
- exact proposal version read;
- whether the read was author, independent, or decision-authority review;
- unaided answers and anchored findings;
- author classification of each finding;
- reader-facing repair or explicit non-use reason; and
- the version and complete read that regressed the repair.

For reconstruction also preserve the declared transformation class,
representative-unit selection made before drafting, baseline/candidate body
comparison, protected-object reconciliation, transformation warnings, and the
method outcome. Changed-word and paragraph statistics are explanatory
diagnostics; the reader's unaided comprehension remains a distinct record.

Classify findings as concrete supported defects, useful questions, disagreement
about a declared choice, duplicate/low-value comments, abstentions, or false
positives. Do not accept every comment mechanically, but do not dismiss a
reader's confusion by restating author intent outside the proposal.

## Acceptance Boundary

A clean build, complete checklist, favorable AI review, six author reads, or a
validated review record cannot prove that a proposal is readable, correct, or
accepted. The strongest honest author-only state is `author_repaired_draft`.

Independent review passes only when material findings have been repaired in the
proposal and regressed by a complete read. Human acceptance requires an
explicit decision from the named authority. Even then, state which mathematical,
empirical, source, feasibility, or implementation questions remain open.
