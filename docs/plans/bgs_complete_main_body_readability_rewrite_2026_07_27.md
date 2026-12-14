# BGS Complete Main-Body Readability Rewrite

Date: 2026-07-27

Status: `complete_body_rewrite_independent_reader_pending`

## Objective

Rewrite the complete BGS report through the committee verdict so that a
technically trained reader who knows no macroeconomics or DSGE can follow the
economic problem, model construction, source-led derivations, reconstruction
ambiguities, computational evidence, and final scientific conclusion without
mistaking an introduction, roadmap, glossary, audit ledger, or archive for the
argument itself.

The two-page Introduction is frozen. Part I's conceptual model is the reader's
prerequisite layer. The active rewrite target is the actual body of Parts
II--VI, including the interiors of the GK, SW, OccBin, efficient-OBC, BGS,
software, numerical-evidence, and verdict chapters. Parts VII--VIII remain
retained evidence and provenance; they may receive navigation and duplication
repairs but cannot displace the main reader path.

## Frozen Baseline

- TeX:
  `docs/AIpostdoc/finalBGS/bgs_concept_first_reader_edition_2026_07_25/bgs_concept_first_reader_edition.tex`
- TeX SHA256:
  `d6c285de8ea680ee1c1bc17c8839bcd8155a05f73bce79ed9a3b4ae3573b8ca3`
- PDF:
  `docs/AIpostdoc/finalBGS/bgs_concept_first_reader_edition_2026_07_25/bgs_concept_first_reader_edition.pdf`
- PDF SHA256:
  `5e2a18198bded27c5a8249b796869ab074a567b44f2fe083f47523082ec919f5`
- Extent: 359 pages.
- Preserved inventory: 640 unique labels, 27 figures, 8 numbered Parts, 15
  numbered chapters, and 950 displayed-equation nodes in the whole-document
  inventory.

The baseline is copied before body editing. The working candidate remains in a
new sibling directory. The current candidate is not overwritten as the only
evidence of the pre-rewrite state.

## Reader And Claim Contract

The primary reader knows algebra, calculus, probability, and scientific
modelling. The reader does not know representative-agent macroeconomics,
optimization jargon, DSGE timing conventions, New Keynesian notation, bank
incentive constraints, OBC solution methods, Bayesian DSGE estimation, pydsge,
Dynare, or the BGS development history.

By the end of Part VI, that reader must be able to explain:

1. why an asset swap can matter only when holders are not interchangeable;
2. how scarce bank net worth creates a spread and how QE can alter it;
3. how that spread reaches investment, productive capacity, marginal cost,
   inflation, and consumption;
4. why the lower bound is a path-consistency problem rather than a clipped
   interest rate;
5. which BGS source ambiguities change economic objects and how those changes
   propagate;
6. why executable agreement, author-output replay, posterior exploration, and
   exact OBC validation answer different questions; and
7. what the current evidence establishes, what it does not establish, and what
   evidence would change the verdict.

The editorial mandate may change exposition, ordering within explanatory
blocks, local examples, transitions, headings, tables, equation annotation,
and duplication. It may not silently change the economic model, source
equations, calibration, numerical evidence, source authority, or scientific
claim class.

## Authoring Standard

Every mechanism-bearing unit follows this sequence when applicable:

```text
reader's current belief
-> concrete question created by the preceding result
-> why the preceding object is insufficient
-> smallest new economic or mathematical object in words
-> notation and timing
-> staged derivation or source-compressed fill-in
-> physical and economic meaning
-> sign, limiting case, or numerical example
-> what the equation establishes and cannot establish
-> return to the QE chain
-> next earned question
```

An important equation does not pass because it is correct or cited. It must
have a reader need, defined symbols and timing, equality status, assumptions,
plain-language meaning, relevant limiting case or sign, source boundary, and
downstream connection. A derivation may remain source-led; source order does
not excuse missing intermediate reasoning.

Humor and human tone are welcome when they clarify an object or ease a real
cognitive burden. They must not trivialize evidence or replace an explanation.
Qualifications remain only where they alter interpretation, and each retained
nonclaim must say why it matters.

## Body-Delta Gates

The following are necessary but never sufficient: compilation, clean logs,
page count, preserved labels, changed Part guides, transition boxes, completed
ledgers, or author self-review.

A Part counts as repaired only when all of the following hold:

- every numbered chapter in the Part has internal body edits below its opening
  roadmap;
- at least one important equation family in each numbered chapter receives a
  substantive motivation/derivation/interpretation repair;
- the Part's source diff contains changed explanatory paragraphs distributed
  across its beginning, middle, and end;
- the Part exit pays off its entry question and earns the next Part;
- the rendered Part is read in order after rebuilding;
- a Part-specific body-delta note names changed page ranges and remaining
  failures.

No minimum line count can establish readability. As an anti-corner-cutting
veto, however, a Part with fewer than 100 changed internal body lines, or with
more than 70 percent of its changed lines confined to guides/openings/exits,
cannot be called a complete Part repair without a section-by-section written
justification. The final body comparison is recomputed from the frozen TeX.

## Ordered Execution

### Stage 0: Baseline and diagnosis

1. Copy the hash-bound 359-page baseline to a new working directory.
2. Initialize whole-document and hierarchical inventories for the working
   artifact.
3. Extract the rendered PDF and read the main path in ordered segments of no
   more than six pages, carrying each segment's exit question into the next.
4. Record confusion at exact page/section/equation anchors. The diagnosis must
   distinguish missing motivation, prerequisite, notation, derivation,
   intuition, transition, evidence interpretation, and navigation.

### Stage 1: Part II, the economic mechanism

Repair the interiors of both numbered chapters.

- GK: household pricing, banker timeline, balance sheet, diversion choice,
  continuation value, multiplier, excess-return FOCs, leverage, aggregation,
  QE asset reallocation, household arbitrage, long-bond yields, and macro
  closure.
- SW: why a medium-scale carrier is needed, primitive optimization problems,
  consumption/habit, investment and Tobin's q, installed capital and
  utilization, marginal cost, price and wage setting, policy, observables, and
  the SW-to-GK/BGS interface.

The exit must let the reader narrate the full bank-spread-to-inflation chain
and state which links are GK, SW, and still missing from BGS.

### Stage 2: Part III, the lower-bound solution

Repair the interiors of both numbered chapters.

- OccBin: create the path-consistency problem before matrices; derive the
  two-regime system from a small example; write the guess-solve-verify loop;
  explain duration and why a max operator is insufficient.
- Efficient OBC: motivate state-control form as a computational re-expression
  of the same economic problem; stage the spell solution and inequalities;
  give a scalar check and failure cases before the full notation.

The exit must let the reader distinguish an imposed mask, a finite fallback
path, and an exact equilibrium spell.

### Stage 3: Part IV, the BGS reconstruction

Repair the interiors of all three numbered chapters.

- Applied bridge: explain why nonlinear filtering appears only after the
  regime-dependent transition; separate economic primitives from inference
  machinery.
- Appendix C reconstruction: organize source rows by causal dependency while
  retaining source anchors; introduce each equation family through the object
  it supplies; stage compressed FOCs and transformations; explain physical
  meaning and the first downstream consequence.
- Candidate construction: turn each ambiguity into competing model objects,
  propagate them through the QE chain, and show what evidence can discriminate
  them.
- Scientific cross-checks: make computation answer predeclared scientific
  questions rather than appear as a chronology of runs.

Long row ladders must not remain catalogues. Each family needs an arrival
question, derivation role, interpretation, and exit object.

### Stage 4: Part V, computational evidence

Repair the interiors of both numbered chapters and the two unnumbered evidence
chapters.

- Replace bug-diary sequencing with model-object sequencing.
- Explain pydsge failures as compatibility, mathematical, model-design,
  posterior-geometry, or runtime evidence before naming incidents.
- Explain what a Dynare comparator must hold fixed and what limited-B16 can and
  cannot witness.
- Present numerical evidence in the order: surface identity, posterior
  geometry, author-output reproduction, regime validity, scientific verdict.
- Explain diagnostics before reporting values and state why each nonclaim
  affects the scientific interpretation.

### Stage 5: Part VI and archive boundary

- Answer the opening QE puzzle directly and narratively.
- State the strongest positive finding before qualifications.
- Attach each qualification to the exact inference it blocks.
- Explain what evidence would overturn or strengthen the verdict.
- Ensure Parts VII--VIII are visibly optional evidence/provenance and do not
  create a rival executive summary or second conclusion.
- Remove or demote duplicated verdict prose from the main navigation when it
  can be retained in the archive without scientific loss.

### Stage 6: Whole-document regression

1. Audit notation, capitalization, terminology, units, timing, and claim
   language across Parts I--VI.
2. Audit every Part boundary and every numbered chapter entry using the local
   interruption test.
3. Audit important equation families using the exposition rubric and deeply
   recheck only mathematically decisive or suspicious equations.
4. Rebuild and inspect the rendered Introduction, contents, all Part guides,
   representative dense equations, figures, conclusion, and archive boundary.
5. Recompute TeX/PDF hashes, body delta, label/citation/figure preservation,
   and build warnings.
6. Record separate reader-comprehension, mathematical-integrity,
   source-fidelity, and rendering verdicts.

## Skeptical Preflight Audit

The first candidate plan was rejected because it treated a better opening and
Part handoffs as a whole-report rewrite. This replacement plan has been audited
against the same failure.

- **Baseline:** the actual current 359-page candidate is hash-bound above. The
  rejected 36-page synopsis, 119-page literature survey, and earlier 363-page
  candidate are not substituted.
- **Wrong baseline risk:** final deltas are computed against the frozen
  359-page TeX, not against D447 or an earlier reader edition.
- **Proxy risk:** compilation, page count, inventory preservation, ledger
  validation, and clean rendering are veto diagnostics only.
- **Local-optimization risk:** every Part II--VI numbered chapter requires
  internal equation-family repair; guide-only edits fail.
- **Summary-regression risk:** no content deletion or short-route substitution
  is authorized. The main reader path may be layered, but the technical content
  remains available.
- **Source-fidelity risk:** the canonical source sequence controls derivations;
  locally supplied steps are labelled as source-compressed or source-omitted
  fill-ins.
- **Mathematical-drift risk:** editorial prose does not change equations or
  scientific targets without a separately checked derivation and source basis.
- **Governance-game risk:** a plan, ledger, review, or audit without body edits
  cannot complete any Stage.
- **Environment:** builds run from `docs/AIpostdoc/finalBGS` so retained figure
  paths resolve. No new model run, calibration, estimation, or publication
  action is authorized.
- **Stop conditions:** stop only for a discovered source/math conflict that
  cannot be repaired editorially, a shared-worktree collision, a build-invalid
  artifact that cannot be localized, or a genuine user decision boundary.
- **Completion boundary:** author completion ends at
  `complete_body_rewrite_independent_reader_pending`. Human acceptance requires
  a real non-DSGE reader and PI verdict.

The plan survives preflight because it cannot be satisfied by another
front-matter pass and because every claimed Part completion requires a
distributed internal body delta plus rendered regression.

## Stage 0 Whole-Body Confusion Map

The baseline PDF was read continuously through Parts II--VI in rendered-page
order.  The following is the authoring map for execution, not a substitute for
the TeX repair.

| Rendered anchor | Reader state at entry | Failure in the current path | Required body repair |
| --- | --- | --- | --- |
| Part II, pp. 37--69, GK chapter | The reader knows that scarce bank capacity may make QE non-neutral. | Useful dictionaries and derivations exist, but source labels often arrive before the economic decision they solve; the chapter can feel like an annotated equation list. | Put the household pricing need, banker timeline, financing decision, QE experiment, arbitrage limit, yield question, and macro handoff inside the relevant sections before their first important display. |
| Part II, pp. 70--89, SW chapter | The reader has a bank spread but not a complete macro propagation mechanism. | Primitive problems and later derivations are good, yet the need for each household, investment, production, price, wage, policy, and measurement object is not always locally earned. | Recompose each interior opening around the unresolved link in the bank-spread-to-inflation chain; end by narrating the complete chain and the remaining lower-bound question. |
| Part III, pp. 82--89, OccBin | The reader knows that a pointwise maximum cannot discover a forward-looking regime path. | The scalar example is strong, but the New Keynesian example suddenly imports discount-factor, household-budget, and Calvo objects without first explaining why a richer example is needed or deriving their role. | Motivate the three-equation NK core before the full source model, stage household demand and inflation propagation, then show exactly which policy row changes across regimes. |
| Part III, pp. 90--96, efficient OBC | The reader understands guess--solve--verify and asks how it can be made computationally cheaper. | The generic max system precedes the roadmap; state-control and QL recursion introduce several burdens at once and call dense algebra simple. | State the computational bottleneck and a scalar affine-spell example first; introduce state/control partition, closed-form map, inequalities, then preprocessing and failure cases. |
| Part IV, pp. 99--106, applied lower-bound bridge | The reader asks how hidden states can be inferred once the transition is regime dependent. | The EnKF update appears before the need for filtering; the explanation follows retrospectively. | Move the latent-state problem and a scalar predict--observe--correct example before the ensemble update; explicitly separate economic transition from inference machinery. |
| Part IV, pp. 108--166, Appendix C reconstruction | The reader needs the BGS-specific mechanism assembled from the foundations. | Substantial correct derivations coexist with delayed orientation, repeated source-first and specialist ladders, and long stretches whose contribution to the QE chain is only explained later. | Give every equation family an arrival question, timing/units contract, staged source-compressed fill-in, physical meaning, limiting case, and named handoff; distinguish first-pass learner route from retained audit-depth derivations without deleting either. |
| Part IV, pp. 167--185, candidate construction | The reader knows several source tensions but needs to understand what makes them different models. | Branch labels and coherence rules are repeated more often than the causal consequences are narrated. | Organize each ambiguity as source statement -> competing economic objects -> first changed equation -> propagation through bank capacity/QE/measurement -> discriminating evidence. |
| Part IV, pp. 186--200, scientific cross-checks | The reader asks which candidate, if any, survives computation. | A useful evidence hierarchy exists, but software terminology and claim-class repetition can obscure the experiment each check performs. | Present each check as a scientific experiment with a comparator, observable outcome, interpretation, and exact inference it blocks or supports; reserve the full claim taxonomy for the chapter exit. |
| Part V, pp. 203--214, software chapters | The reader understands the candidate-model question, not pydsge or Dynare internals. | The chapters remain partly organized by runtime incidents, file families, and implementation nouns. | Reorder interiors by failure class and scientific object: environment compatibility, model surface, likelihood/prior accounting, posterior geometry, OBC validity, and independent translation. Explain software only when it answers one of those questions. |
| Part V, pp. 215--220, numerical evidence and dossier | The reader asks what was actually reproduced and whether it validates the headline result. | The evidence is correctly separated, but dense boundary language competes with the positive and negative findings. | Lead with the experiment and observed result, explain the diagnostic in ordinary scientific language, attach each qualification only to the inference it blocks, and return after every rung to the three-sign QE puzzle. |
| Part VI, pp. 222--225, verdict | The reader can now distinguish mechanism coherence, public-object replay, posterior evidence, and exact structural validation. | The conclusion is clear but table-led and brief; the scientific narrative lands less fully than the preceding technical work earns. | Expand the spoken verdict: answer the economic puzzle, explain what was positively reproduced, explain why exact OBC failure changes interpretation, distinguish paper defect from unsupported strength, and state the next decisive evidence in prose before the summary table. |

### Cross-Part structural diagnosis

The report's main failure is not missing technical volume. It is the order in
which existing technical material reaches the learner.  Good derivations often
appear after their equations, after a roadmap, or a second time in a specialist
ladder.  The execution rule is therefore: preserve the mathematics, move the
reader's need and physical interpretation to first encounter, and make every
later repetition visibly serve either deeper derivation or provenance rather
than pretending that the story has advanced.

## Execution And Final-Candidate Audit

### Bound artifact

- Candidate TeX:
  `docs/AIpostdoc/finalBGS/bgs_complete_body_reader_edition_2026_07_27/bgs_complete_body_reader_edition.tex`
- Candidate TeX SHA256:
  `e0cd4e6281a8d2811e4e34065293d40b40fb2a5c1c92dc454e472568a8c48e31`
- Candidate PDF:
  `docs/AIpostdoc/finalBGS/bgs_complete_body_reader_edition.pdf`
- Candidate PDF SHA256:
  `82f4dd53cd557e1e0556cdc968664f45c5679ffd28577593841a35dfb757b696`
- Extent: 371 pages, compared with the frozen 359-page baseline.
- Source delta: 878 added and 41 removed lines. The replaced lines are short
  abrupt prose, changed include paths and headings, and corrected mathematical
  lines; no technical equation family, label, figure, Part, or numbered chapter
  was deleted.
- Distributed explanatory additions: Part II 214 lines, Part III 154, Part IV
  198, Part V 166, and Part VI 110. The remaining 36 additions are outside
  those Part intervals, primarily title/include-path and cross-document
  connective changes.
- Preserved inventory: 640 unique labels, 27 figures, 8 numbered Parts, and 15
  numbered chapters. Displayed-equation nodes increased from 950 to 951 because
  the New Keynesian lower-bound motivation now includes one explanatory causal
  loop.

### Body execution

- Part II now stages the household pricing problem, banker timeline and
  constrained optimization, QE holder-composition experiment, household
  arbitrage limit, long-yield bridge, habit Euler derivation,
  investment--Tobin's-q--capital chain, installed-capital timing, marginal-cost
  and price-setting link, and complete Part handoff inside the chapters.
- Part III now explains date-varying decision rules, backward recursion, the
  duration example, the New Keynesian consumption--pricing--policy loop, the
  efficient-spell bottleneck, state/control representation, inequalities, QL
  preprocessing, and why both methods enforce the same path-consistency test.
- Part IV now motivates latent-state filtering before EnKF notation, separates
  actual, notional, and observed rates, supplies a continuous learner route
  through the retained source-led derivations, organizes BGS equation families
  by the causal QE mechanism, turns ambiguities into changed mathematical
  objects and discriminating experiments, and makes computation answer named
  scientific questions.
- Part V now distinguishes compatibility, model-surface, likelihood,
  posterior-geometry, and exact-regime questions; explains YAML and Dynare as
  scientific interfaces; states what the multipoint bridge changes in the
  reader's belief; distinguishes modes, covariances, and short chains; explains
  the live ridge; states invalid synthetic contracts directly; and returns
  author-output and OBC evidence to the three-sign puzzle.
- Part VI now narrates the full mechanism in time, states the positive
  author-output result before limitations, identifies the mathematical and
  computational defects that actually matter, gives a direct committee
  decision, names evidence that would change it, and ends the general-reader
  path before the technical archive.

### Four-ledger verdict

| Ledger | Author-audit result | Boundary |
| --- | --- | --- |
| Reader comprehension | Substantial pass for the repaired main-body transitions. Rendered regression confirms that the banker problem precedes its FOCs, the SW and NK objects are earned by open questions, filtering is motivated by the hidden-state problem, candidate branches are tracked through changed objects, numerical checks retain distinct scientific verbs, and the verdict answers the opening puzzle. | Chapter 7 remains dense, the retained archive remains long, and author inspection cannot certify comprehension or pleasure for a chemist/physicist. Independent reader and PI verdicts are pending. |
| Mathematical integrity | Two linked missing-plus transcription errors in the two-period OccBin scalar recursion were repaired: the collected recursion and the numerator of the resulting closed form now agree. Timing and object checks were repeated for actual/notional rates, installed capital/effective services, bank-held/total assets, and level/GDP-scaled liquidity. | This was a selective integrity regression of decisive and changed mathematics, not an independent rederivation of all 951 displayed nodes. |
| Source fidelity | The rewrite preserves the source-led derivation sequence, source anchors, candidate branches, numerical values, and technical inventory. Explanatory additions distinguish source statements from local unpacking and do not promote executable code to source authority. | Readability repair does not resolve the source ambiguities or upgrade the restricted BGS surface to a unique full model. |
| Typography and rendering | The 371-page PDF builds successfully. There are no duplicate labels, missing reference targets, undefined reference/citation warnings, overfull boxes, or PDF destination warnings. Visual checks at the corrected OccBin page, dense Chapter 7 and candidate-tree pages, evidence tables, complete verdict, committee decision, and archive boundary show no clipping or overflow. | Eighteen underfull-box warnings remain in narrow tables and are visually benign in the inspected pages; compilation and clean layout are veto checks, not readability evidence. |

### Tool-bound evidence boundary

The hash-bound whole-document and hierarchical tools initialize 330 structural
units, 951 equation nodes, and 22 density candidates for this exact artifact.
Their claim scope remains `not_reviewed`. Validation correctly rejects them as
completion ledgers because no boilerplate was inserted to impersonate a
371-page sequential read or 951 unit-specific equation judgments. They are
frontier inventories only and supply no readability verdict.

### Remaining opacity and next justified loop

The authoring loop has completed the planned Parts II--VI body pass and its
targeted rendered regression. It has not completed the human boundary. The
next pass must be evidence-driven rather than another unguided rewrite:

1. Give the 371-page candidate to a technically trained reader who does not
   know DSGE, pydsge, Dynare, or BGS.
2. Ask the frozen cold-reader questions from the Reader And Claim Contract and
   require page-anchored confusion, especially in Chapter 7 and the
   evidence-to-verdict path.
3. Convert each failed answer into a same-location TeX repair; do not add a new
   front guide, shorten the document, or edit the archive as a substitute for
   the failed main-body location.
4. Rebuild and reread the complete affected Part plus the cumulative path to
   Part VI.
5. Repeat until the independent reader can narrate the mechanism, identify the
   mathematical defects, distinguish the evidence classes, and explain the
   committee verdict without reading the archive or relying on later repair.

Final author status:
`complete_body_rewrite_independent_reader_pending`. This is a real
reader-facing body delta, but it is not yet human-readable acceptance.
