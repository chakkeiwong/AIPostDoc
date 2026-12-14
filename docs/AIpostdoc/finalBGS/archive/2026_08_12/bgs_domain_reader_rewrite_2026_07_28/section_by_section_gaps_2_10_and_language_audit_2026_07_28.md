# Section-by-Section Audit of Gaps 2-10 and Reader-Facing Language

Date: 2026-07-28

Status: `diagnosis_complete_repair_not_started_independent_reader_pending`

## Bound artifact and scope

This audit covers the current canonical report, not the earlier 450-page
candidate:

- TeX entry point: `bgs_domain_reader_rewrite.tex`
- TeX SHA-256: `c944fb9608ac6a7d7667701da1e091381ecb8e742df0691b01dfb6029b24ca31`
- PDF: `../bgs_domain_reader_rewrite.pdf`
- PDF SHA-256: `c1b914cc972547332e77cb55de5be83e08992a4109321b2380fa9bc03786de2b`
- PDF length: 452 physical pages, including front matter
- Extracted layout-text SHA-256: `b694296cd909773468900ade6b68f7964cec85292c14004a0bd26686ab89eb40`

A clean diagnostic build in `/tmp` produced the same 452 pages, file size, and
byte-identical extracted layout text. The rebuilt PDF bytes differ because PDF
metadata and object serialization are not stable across builds; the canonical
PDF hash above remains the binding.

The repository's earlier `final_whole_document_inventory.json`,
`final_hierarchical_inventory.json`, `.toc`, `.aux`, `.log`, and
`final_build_and_hash_manifest.md` describe a 450-page build. The old inventory
also includes headings inside disabled source. Those files are stale for the
current 452-page PDF and cannot establish current section or page coverage.
This audit uses the fresh compiled contents, the active TeX execution path, and
the current PDF text instead.

The unit of review is every reader-facing Part, chapter, section, subsection,
and subsubsection. Named paragraph headings are reviewed with their owning
section unless they introduce a separate derivation or scientific conclusion.
This rule prevents typographic fragments such as repeated `Annotation`
paragraphs from impersonating independent argument sections while retaining
their content in the section verdict.

## Coverage reconciliation

The fresh contents file contains 629 records: 9 Parts, 43 chapter-level units,
197 sections, 57 subsections, 66 subsubsections, and 257 paragraph headings.
The 372 non-paragraph contents records were reconciled against the audit below.
Seventeen titles initially appeared unmatched under a literal normalized-string
comparison. Each was then resolved manually: twelve retained a redundant source
prefix such as `GK2013 Section`, three retained `Experiment One/Two/Three`, one
retained `Reader Roadmap`, and one used the same Appendix I--L wording with a
minor grammatical difference. No non-paragraph contents unit remained
unaccounted for.

The contents file is not the complete coverage source. The conceptual-model
headings in the front matter are active but mostly excluded from the contents,
and 53 active chapter/section/subsection headings between the late Technical
Supplement and Part VIII are deliberately suppressed from it. Those headings
were checked from the active TeX execution path and the corresponding PDF text
and receive explicit entries below. The audit contains 507 reader-facing unit
entries from the front matter through the bibliography. Of these, 283 entries
explicitly contain `No findings` where the audit found no material G2--G7, G9,
or G10 defect; entries with a defect, a duplicate, or a global placement
problem state that disposition instead.

The 257 paragraph records were read inside their owning sections. A paragraph
that carries a distinct derivation or conclusion receives its own entry, for
example `The missing margin, written out`, `How the linear row is obtained`,
the Chapter 19 `What/Why/Where` sequences, and the post-verdict conclusions.
Repeated labels such as `Annotation`, source-equation captions, and short
bridge labels are covered by the owning section's verdict rather than listed as
independent sections. This paragraph treatment is a declared scope rule, not an
omission.

This reconciliation establishes structural coverage only. It does not close
G8, validate the mathematics or sources, or replace an unaided target-reader
test.

## Standard applied

The target reader has calculus but no prior DSGE, QE, BGS, pydsge, Dynare, or
OccBin knowledge. The report should let that reader reconstruct the problem,
the model, the derivations, the evidence, and the verdict without reading
ahead, opening the original paper, or reverse-engineering code.

The attached repair list defines the audit dimensions:

- **G2 - Uneven derivations:** every mechanism-bearing block follows the full
  teaching sequence from need and choice problem through algebra, limiting
  case, physical meaning, and next connection.
- **G3 - Required reasoning after the verdict or in an appendix:** every premise
  needed for the scientific verdict appears before the verdict. Appendices may
  retain exact source material, implementation details, commands, data records,
  exhaustive numerical output, and provenance.
- **G4 - Error-summary completeness:** Chapter 19 covers every consequential
  paper/code discrepancy and every verdict error, with accurate routes to the
  detailed explanation.
- **G5 - Equation exposition:** mechanism-bearing displays explain need,
  notation, timing, assumptions, derivation, interpretation, a useful limiting
  case, evidentiary meaning, and the next connection. Supporting displays still
  explain their role.
- **G6 - Notation consistency:** dates, levels, deviations, holders, returns,
  policy rates, likelihoods, and posterior objects use one main convention;
  source notation is translated where it first appears.
- **G7 - Typographical hygiene:** signs, hats, bars, lags, primes, references,
  names, terminology, repeated words, punctuation, and agreement are correct.
- **G8 - Rendered inspection:** every physical page must ultimately receive an
  ordered normal-resolution visual inspection. Text extraction and contact
  sheets do not clear this requirement.
- **G9 - Domain language:** ordinary exposition sounds like economics,
  finance, statistics, or the actual software topic. Internal authoring,
  orchestration, and project-control metaphors do not carry the argument.
- **G10 - Useful limitations:** each limitation states the positive result,
  the tempting stronger inference, why the evidence cannot support it, and the
  mistaken conclusion the warning prevents.

`No findings` below means that the ordered source/PDF read found no material
G2-G7, G9, or G10 defect in that unit. It is not a claim of mathematical truth,
source truth, human acceptance, or a completed normal-resolution G8 visual
inspection. G8 remains globally open because the previous record inspected
selected page ranges rather than all 452 physical pages.

## Whole-document findings

1. **The main verdict arrives before all of its premises.** Part VI gives the
   committee verdict on printed pages 289-291. The Technical Supplement then
   supplies more than one hundred pages of substantive numerical reasoning,
   replication analysis, source discrepancies, a second consolidated issue
   chapter, and another `Final Committee-Facing Verdict`. This is a direct G3
   failure. Material required to understand or defend the verdict must move
   into Parts V-VI; genuine implementation and exhaustive records can remain
   after it.
2. **Derivation quality is highly uneven rather than uniformly poor.** The
   conceptual opening, Chapters 3-4, the expanded bank choice problem, and the
   liquidity fixed point are strong teaching sequences. The main remaining G2
   failures are Chapter 6 wage setting and observables, Chapter 10 QL/state-
   control preprocessing, parts of C.1-C.21, C.69-C.85, post-C.96 closure, and
   parameter/likelihood transformations.
3. **The report repeatedly restarts.** Part II and Part III each contain a
   causal chapter, a page announcing return to original notation, a separate
   derivation-division title, another guide, and then a source-led chapter.
   Part V similarly presents a concise evidence route and then restarts it in
   the Technical Supplement. Repetition is useful when it changes
   representation; these wrappers often interrupt rather than deepen the
   reader's current question.
4. **Chapter 19 is valuable but not yet bidirectionally complete.** It has the
   requested section/subsection/subsubsection organization and explains most
   central paper and code errors. However, later sections introduce additional
   consequential discrepancies and sharper conclusions not mapped back into
   Chapter 19, including detailed transform/prior geometry, several Appendix
   I-L definition gaps, lower-bound comparator qualifications, and the later
   consolidated issue chapter. Several `Where the full derivation is` routes
   also use obsolete titles such as `Technical Evidence Archive` or titles that
   do not match the current contents.
5. **Equation exposition is strongest where an equation is rebuilt from a
   choice.** It becomes weakest in row inventories and transformation tables.
   The report still sometimes states a source row, gives a verbal gloss, and
   calls the transition derived without exposing the intervening derivative,
   substitution, coefficient collection, or unit conversion.
6. **Notation is locally careful but globally expensive.** The report often
   defines source-to-report translations well, yet the reader encounters GK,
   SW, OccBin, Boehl, BGS, pydsge, and Dynare notation in successive passes.
   Tables at pages 233-234 and the final reference guide help after the fact;
   several local sections still require the reader to remember a translation
   introduced much earlier.
7. **One visible contents defect is already confirmed.** The current PDF
   renders `14.13.3Why The Post-C.96 Rows Are Not Optional` without a space in
   the contents. The fresh build log has no overfull boxes, undefined
   references, or undefined citations, but it reports underfull text/table
   boxes around the conceptual table and pages 311-315. Those warnings are
   candidates for page inspection, not automatic defects.
8. **The prior rendered-page claim is insufficient.** The existing final audit
   says it inspected selected Part IV, verdict, and provenance transitions.
   That cannot clear G8 for 452 pages. This audit read the current PDF text in
   physical-page order and checked the build log, but it does not falsely label
   all pages visually accepted.
9. **Workflow vocabulary remains concentrated after Part VI.** A contextual
   scan finds 36 uses of `gate`, 58 of `nonclaim`, 11 of `ledger`, 53 of
   `artifact`, 30 of `status`, and many uses of `surface`, `route`, and
   `boundary`. Some are legitimate: posterior surfaces, parameter boundaries,
   software artifacts, and replication audits name real objects. Many later
   uses - `final-scientific gate`, `nonclaim ledger`, `lane certificate`,
   `surface of record`, and `gate closure` - are internal project language and
   fail G9.
10. **Limitations are good in Parts V-VI and poor in the retained historical
    material.** The best passages explain exactly why table reproduction is
    not posterior validation and why a finite lower-bound path is not an exact
    equilibrium. The historical sections repeatedly say `does not certify`,
    `nonclaim`, or `boundary` without always restating the tempting economic
    inference and the error prevented.

## Front matter and conceptual model (front matter i-ii; printed pages 3-19)

- **Introduction.** No findings. It states the QE puzzle, target reader, method,
  and claim boundary in domain language.
- **The puzzle: an asset purchase with unexpected consequences.** No findings.
- **When the usual interest-rate lever reaches its stop.** No findings. The
  balance-sheet example motivates QE before the acronym and gives the holder
  composition a physical meaning.
- **The BGS result gives us a scientific mystery.** No findings. The three-sign
  pattern creates the document's live question without prematurely claiming a
  mechanism.
- **Why a mechanistic model is needed.** No findings. It distinguishes a
  conditional model explanation from an observed sequence.
- **How to continue.** No findings locally. Globally, its promise that Parts
  V-VI contain the computational evidence is incomplete because decisive
  evidence and a second verdict remain after Part VI (G3).
- **Building the Conceptual Model.** No findings at chapter level. It is the
  strongest sustained teaching unit in the report.
- **One household, two dates, and the price of waiting.** No findings.
- **Begin with choices that are physically possible.** No findings. Feasibility
  precedes preferences and notation.
- **Feasibility does not select a plan.** No findings. Utility and `beta` are
  motivated before maximization.
- **Why a marginal experiment replaces a long table.** No findings. The FOC is
  obtained from the local perturbation and read in units.
- **Solving one household choice all the way through.** No findings. It carries
  the algebra to an actual optimum and treats the no-borrowing boundary.
- **What a multiplier is measuring.** No findings. Shadow value is introduced
  through a one-unit resource relaxation before the Lagrangian.
- **Uncertain tomorrows and the value of a payoff.** No findings.
- **Two assets with the same average payoff.** No findings. The good-state/bad-
  state example creates the need for state-dependent valuation.
- **Deriving the state-dependent discount.** No findings. The SDF is derived
  rather than named.
- **Pricing the two claims in numbers.** No findings. The numerical limiting
  comparison gives the SDF physical meaning.
- **A firm builds capacity before it can produce with it.** No findings.
- **Consumption and investment use goods for different purposes.** No findings.
- **A small installation calculation.** No findings.
- **From productive services to the cost of one more unit.** Minor G5 finding:
  the marginal-cost-to-inflation step is necessarily schematic here, but the
  text should point explicitly to the later Calvo derivation rather than let a
  non-macro reader infer that lower marginal cost mechanically equals lower
  inflation without a pricing rule.
- **A bank whose own funds are scarce.** No findings.
- **A balance sheet before a financial friction.** No findings.
- **Who holds the asset determines the spread.** No findings. It states the
  capacity equation, holder substitution, and limiting cases.
- **Solving the ownership response in numbers.** No findings.
- **When separate decisions have to fit together.** No findings.
- **One person's purchase is another person's sale.** No findings.
- **A clearing experiment with goods.** No findings.
- **The clock creates different kinds of variables.** No findings.
- **Now the acronym has something to name.** No findings. DSGE is introduced
  only after its components exist.
- **Why economists compare movements around a normal configuration.** No
  findings. Linearization is motivated by a local experiment and its scope is
  stated.
- **A weighted approximation in numbers.** No findings.
- **Why the lower bound is a path, not a clipped number.** No findings.
- **Inflation changes the real reward to waiting.** No findings.
- **Tomorrow's bound changes today's equation.** No findings. The two-period
  calculation makes expectations and regime duration concrete.
- **The complete hypothesis and the questions it earns.** No findings.
- **One chain, with a test at every arrow.** No findings.
- **The literature solves the component problems.** Minor G3/G9 finding: the
  compact foundation table is useful, but phrases such as `what the detailed
  chapter must establish` momentarily sound like an internal work plan. Rewrite
  the entries as the scientific contribution of each literature block.
- **Where the published construction becomes scientifically consequential.**
  No findings.
- **Five experiments, five different answers.** No findings. It correctly
  prevents runtime, cross-software agreement, replay, posterior exploration,
  and exact regime validation from collapsing into one claim.
- **How equations become evidence about data.** G2/G5 finding. The state,
  measurement, likelihood, posterior, and MCMC objects are well motivated but
  remain schematic. The later report never fully pays the promised derivation
  of parameter transformations, Jacobians/prior accounting, observation-unit
  transformations, or how the filter forms the likelihood contribution.
- **From the small economy to the published model.** G3 finding. The route says
  the Technical Supplement is for implementation and reproduction detail, but
  the supplement later contains premises and conclusions required for the
  scientific verdict.

## Part I - From the QE Puzzle to an Inspectable Model (printed pages 1-26)

- **Guide to Part I: Learn Each Object by Using It.** No findings.
- **Chapter 1: Follow an Equation Through the Economy.** No findings at chapter
  level. It deliberately consolidates rather than replaces the conceptual
  model.
- **1.1 Begin with the job, not the notation.** No findings.
- **1.2 Inherited, decided, learned, and measured.** No findings.
- **1.3 An accounting identity is not a choice condition.** No findings.
- **1.4 A worked timing error.** No findings.
- **1.5 Levels, local movements, and units.** No findings.
- **1.6 What a linearized row can and cannot establish.** No findings.
- **Chapter 2: What Exactly Are We Trying to Reconstruct?** No findings at
  chapter level.
- **2.1 Three verbs that must not be interchanged.** No findings. `Run`,
  `replay`, and `reconstruct` are scientific distinctions here, not workflow
  metaphors.
- **2.2 Why BGS must be reconstructed over its foundations.** No findings.
- **2.3 A candidate is a complete interpretation, not one repaired row.** No
  findings.
- **2.4 The six BGS questions to carry into the derivations.** No findings.
- **2.5 Why bank optimization must come next.** No findings. It creates a real
  causal need for Part II.

## Part II - Building the Economic Mechanism (printed pages 27-103)

- **Guide to Part II: Follow One Purchase, Not Two Papers.** No findings. It
  gives the Part one stable object and one question.
- **Chapter 3: Why Changing the Asset Holder Can Change Its Price.** No findings
  at chapter level. This is the best model for later derivation repair.
- **3.1 A spread needs a baseline.** No findings. The household margin and SDF
  establish the safe benchmark before the bank spread.
- **The missing margin, written out.** No findings.
- **3.2 Give the long asset a physical payoff and a clock.** No findings.
- **3.3 Build the bank before optimizing it.** No findings.
- **3.4 Derive the bank's excess-return conditions.** No findings. The balance-
  sheet substitution, recursive value, augmented discount factor, Lagrangian,
  derivatives, Kuhn-Tucker conditions, numerical example, and limiting cases
  form a complete teaching sequence.
- **3.5 Turn the constraint into carrying capacity.** No findings.
- **3.6 Follow one central-bank purchase through market clearing.** No findings.
- **3.7 From an excess return to an observed yield.** Minor G5 finding: the
  price-to-yield map is clear, but the section could state one explicit duration
  limiting case to connect it to the later lower-bound duration problem.
- **3.8 What the bank chapter has and has not explained.** No findings. The
  limitation identifies the missing macro propagation and why it matters.
- **Chapter 4: From the Financial Wedge to Macroeconomic Outcomes.** No findings
  at chapter level.
- **4.1 Begin with the goods that must go somewhere.** No findings.
- **4.2 Why the safe real return can lower current consumption.** No findings.
  The habit marginal utility and linear Euler row are derived in stages.
- **4.3 Why a lower required capital return raises investment.** No findings.
- **How the linear row is obtained.** No findings.
- **4.4 Investment is not productive capital yet.** No findings.
- **4.5 From productive services to marginal cost and inflation.** No findings.
  The reset-price recursion and limiting cases substantially close the earlier
  conceptual sketch.
- **4.6 Put the three signs into one equilibrium story.** No findings.
- **4.7 Why a lower bound now becomes unavoidable.** No findings.
- **Part II in the Original Source Notation.** G3/narrative finding. This title
  page interrupts the live question without adding an economic turn. Fold its
  explanation into the opening of Chapter 5.
- **Detailed Derivation Division: Building the Economic Mechanism.** G3/G9
  finding. `Division` is document-production vocabulary. Remove the standalone
  wrapper and continue directly from the causal derivation to the source-led
  reconstruction.
- **Guide to Part II: From Bank Net Worth to the Cost Channel.** G3 finding.
  This second guide restarts Part II after it has already been taught. Retain
  only source-notation orientation not already given by the first guide.
- **Chapter 5: Annotated Study Copy of Gertler-Karadi (2013).** G2/narrative
  finding at chapter level. The source-led fidelity is valuable, but the chapter
  often alternates source row, `Annotation`, and `Source-compressed fill-in` as
  a reference manual rather than one accumulating experiment. Preserve the
  source order while making the bank-capacity question visible at each major
  transition.
- **5.1 How To Read This Chapter.** Minor G9 finding. `Paper-closed reading
  standard` and `reader contract` are internal authoring terms. State directly
  what the reader will learn and what source notation is preserved.
- **A First-Year Reader Map Before The Equations.** No findings.
- **A Math Reader's Economic Dictionary.** No findings.
- **5.2 GK2013 Section 2.1: Households.** No findings. The objective, budget,
  labor condition, safe Euler condition, SDF bridge, and FOCs are present.
- **5.3 GK2013 Section 2.2: Banks.** No additional findings beyond its child
  sections.
- **5.3.1 The Bank's Maximization Problem.** No findings.
- **Notation and units legend for the bank block.** No findings.
- **5.3.2 Solution.** No findings. The inserted `What is being chosen?`,
  substituted objective, promise constraint, and one-asset derivatives repair
  the former jump to the five-line source summary.
- **The bank's constrained choice before the five-line summary.** No findings.
- **Bad-return sign table.** No findings.
- **5.3.3 Aggregation.** Minor G2 finding. The aggregate net-worth law is
  unpacked, but aggregation from heterogeneous individual balance sheets to the
  representative capacity equation is still mostly asserted. State the
  homogeneity/identical-coefficient assumption that permits the sum.
- **5.4 Central Bank Asset Purchases.** No findings.
- **Toy QE reallocation example.** No findings.
- **5.5 Direct Household Securities Holdings.** No findings.
- **5.6 Long-Term Bond Yields.** No findings.
- **Two-coupon arithmetic example.** No findings.
- **5.7 Production Sector, Government, and Equilibrium.** G2 finding at parent
  level. Five source blocks are compressed into six pages; several are
  explained by role but not fully derived.
- **5.7.1 Intermediate Goods Producers.** Minor G2/G5 finding. Factor prices and
  the capital payoff are stated together; show the profit derivative with
  respect to labor and capital before interpreting the return.
- **5.7.2 Capital Goods Producers.** No findings. The adjustment-cost FOC is
  exposed.
- **5.7.3 Retail Firms.** G2/G5 finding. The CES/Calvo module explains its job,
  but `Calvo pricing role` remains a compressed recursion rather than a staged
  reset-price derivation. Chapter 6 later derives it; add an explicit forward
  pointer and avoid implying self-containment here.
- **5.7.4 Government Policy.** Minor G2 finding. Fiscal budget, Taylor rule,
  Fisher relation, and LSAP shares arrive in one block. Separate the resource
  account, nominal/real rate translation, and purchase rule so a new reader
  does not absorb four distinct jobs at once.
- **5.7.5 Resource Constraint and Equilibrium.** No findings.
- **Equilibrium closure as answerability table.** Minor G9 finding. The table is
  scientifically useful, but `answerability` sounds like review machinery.
  Rename it as the equilibrium closure map.
- **5.8 Reader Self-Containment Check.** G9 finding. This is author-review
  language inside the report. Convert the questions into a short economic
  synthesis or move the self-test outside the reader-facing argument.
- **5.9 Applying the Foundation to BGS.** No findings.
- **Chapter 6: Smets-Wouters Medium-Scale Backbone.** G2/G5 finding at chapter
  level. Consumption, investment, capital, and price-setting are substantially
  developed; wage setting, observables, and some source-to-linear coefficient
  transformations remain too compressed.
- **6.1 Why This Chapter Comes After GK2013.** No findings.
- **6.2 Chapter Roadmap: How SW Becomes the Macro Carrier.** No findings.
- **6.3 Primitive Problems Behind the SW Equations.** G2 finding. The final-good
  and cost-minimization problems are staged, but the household primitive is
  summarized before the full intertemporal budget and all choice derivatives
  are displayed. Mark explicitly which later sections finish each primitive.
- **Final-good demand.** No findings.
- **Intermediate-good cost minimization.** No findings.
- **Household problem and multipliers.** G2/G5 finding. The multipliers are
  introduced, but the full household Lagrangian and derivatives behind labor,
  bonds, capital, utilization, and investment are not collected in one place.
- **From primitives to the log-linear SW block.** G2 finding. This subsection
  announces linearization rather than showing the general first-order expansion
  and coefficient normalization applied to the immediately preceding
  primitives.
- **6.4 SW Equation-by-Equation Reader Map into BGS.** No findings as a map, but
  it must remain a preview rather than evidence that the later rows have been
  derived.
- **SW equation (2): consumption, habit, and the risk-premium wedge.** No
  findings.
- **SW equations (3)-(4): investment and the value of capital.** No findings.
- **SW equations (5)-(8): production, services, utilization, and capital.** No
  findings.
- **SW equations (9)-(11): markup, marginal product, and rental rate.** No
  findings.
- **SW equations (12)-(13): wage markup and wage dynamics.** G2 finding. The
  preview names the efficient-wage gap but cannot substitute for the missing
  full union reset problem in Section 6.10.
- **SW equation (14): the policy rule and potential output.** Minor G5 finding.
  Potential output is named as a flexible counterfactual but not yet constructed
  from the flexible-price/flexible-wage system.
- **The SW-to-BGS receiving-row table.** No findings as a reference map.
- **Five SW-to-BGS coherence rules.** Minor G9 finding. `Rules` are legitimate
  mathematical consistency requirements, but `receiving-row` language is
  mechanical. Name the affected economic equation in each item.
- **6.5 Resource Constraint and Absorption.** No findings.
- **6.6 Habit Consumption Euler Equation.** No findings.
- **Risk-Premium Units and the BGS Deposit Wedge.** G2/G6 finding. The unit
  conversion is important, but it presents several possible code/source
  normalizations in quick succession. Give one worked conversion from the
  structural shock to the Euler-equation coefficient before listing variants.
- **The Investment-q Block as the Predecessor to BGS C.58-C.62.** No findings.
- **6.7 Investment and Tobin's q.** No findings.
- **6.8 Production, Utilization, and Capital Accumulation.** No findings.
- **6.9 Price Markup and Price Phillips Curve.** No findings. The reset-price
  recursion, aggregation, coefficient collection, sign conversion, and limiting
  cases form a complete derivation.
- **From SW Price Markup to BGS C.60 and C.67.** No findings.
- **6.10 Wage Markup and Wage Phillips Curve.** G2/G5 finding. The displayed
  infinite reset-wage recursion is called `schematic`, then the text jumps to
  the aggregate wage-index law and collection equation. The union's objective,
  labor demand faced by the union, derivative with respect to the reset wage,
  and the algebra from the infinite sum to the recursion are missing. This is
  one of the highest-priority derivation repairs.
- **From SW Wage Markup to BGS C.57 and C.68.** G2 finding. The sign conversion
  from markup to efficient-wage gap is clear, but it inherits the missing reset-
  wage derivation and therefore cannot by itself clear C.68.
- **6.11 Policy Rule, Output Gap, and Observables.** G2/G5/G6 finding. The
  measurement vector is stated rather than derived variable by variable. Show
  why log-level model variables become growth rates, where annualization and
  steady-state means enter, which observed rate is actual rather than notional,
  and how BGS balance-sheet observables extend this map. The flexible-output
  counterfactual also needs its construction, not only its definition.
- **6.12 SW-to-GK Interface.** No findings.

## Part III - Solving the Lower Bound Before Using It (printed pages 104-134)

- **Guide to Part III: The Constraint Is a Forecast About a Path.** No findings.
  It motivates matrices and spell maps only after the two-date path problem.
- **Chapter 7: Why a Maximum Operator Does Not Solve the Economy.** No findings
  at chapter level.
- **7.1 Two rates with two different jobs.** No findings.
- **7.2 Why tomorrow's regime changes today's choice.** No findings. The
  two-period derivation shows why different future regimes are different
  systems.
- **7.3 Guess, solve, verify.** No findings.
- **7.4 Return to consumption and inflation.** No findings.
- **Chapter 8: Represent the Same Spell Efficiently.** G2 finding at chapter
  level. The finite-duration map is well taught; the source-level
  state-control/QL preprocessing needed when the inverse is unavailable is
  deferred and remains opaque.
- **8.1 Name the spell before introducing the matrices.** No findings.
- **8.2 Derive the closed-form duration map.** No findings for the geometric
  iteration and terminal manifold. G2 finding at its ending: it points to the
  later QL preprocessing without explaining what rank or redundancy problem
  prevents the simple solve.
- **8.3 A faster representation must still satisfy the path inequalities.** No
  findings.
- **8.4 Applying the three rate concepts to BGS.** No findings.
- **Part III in the Original Solution Notation.** G3/narrative finding. This
  standalone title interrupts the path problem. Merge its useful explanation
  into the opening of Chapter 9.
- **Detailed Derivation Division: Solving the Lower Bound Before Using It.**
  G3/G9 finding. Remove the production-oriented wrapper.
- **Guide to Part III: A Regime Is a Path, Not a Label.** G3 finding. It repeats
  the first guide and contains stale chapter references (`Chapter 4`, `Chapter
  6`, `Chapter 7`) that no longer match the current numbering (G7).
- **Chapter 9: OccBin Baseline for Occasionally Binding Constraints.** No
  findings at chapter level.
- **9.1 Why OccBin Comes Before Efficient OBC.** No findings.
- **9.2 Reader Roadmap: From a Max Operator to a Regime Path.** No findings.
- **9.3 Piecewise Decision Rules.** Minor G5 finding. The matrices are explained
  by role, but the row dimensions and placement of predetermined variables,
  controls, constants, and innovations should be stated before the display.
- **9.4 Guess-and-Verify Logic.** No findings.
- **9.5 A Path Recursion Written Out.** No findings.
- **9.6 Scalar Asset-Price Example: Why Duration Matters.** No findings.
- **9.7 New Keynesian ZLB Example.** No findings.
- **9.8 Mapping the NK Example to the Two-Regime Matrices.** Minor G6 finding.
  The notation changes from economic variables to generic matrix blocks
  quickly; add a one-row mapping for each NK equation before stacking them.
- **9.9 What OccBin Does Not by Itself Prove.** No findings. The limitations
  explain the mistaken inference prevented.
- **9.10 OccBin as BGS Baseline.** No findings.
- **Chapter 10: Efficient OBC Representation.** G2/G5 finding at chapter level.
  It is the highest-priority Part III repair.
- **10.1 Generic Max-Constraint System.** Minor G5 finding. The generic system
  is source faithful, but the reader is asked to coordinate the max operator,
  selector, state vector, and coefficient matrices at once. Give one scalar row
  and its physical policy-rate interpretation before the block system.
- **10.2 Reader Roadmap: What Efficient OBC Changes and What It Does Not.** No
  findings.
- **10.3 State-Control Form.** G2/G5 finding. The partition into inherited
  states and current controls is described, but the actual elimination that
  turns the lead-lag model into that form is not worked through on a small
  matrix.
- **10.4 Closed-Form Spell Solution.** No findings for the finite-duration
  algebra.
- **10.5 Equilibrium Spell Conditions.** No findings.
- **10.6 Scalar Spell Check in Boehl Notation.** No findings.
- **10.7 Preprocessing When the Simple Inverse Is Not Available.** Major G2/G5
  finding. The QL decomposition, row/column permutations, rank decisions,
  transformed blocks, and recovery of economic variables are presented as a
  method description rather than a staged derivation. Work one singular or
  redundant two-equation example from the original equations through QL,
  identify the economic identity being removed, derive the solvable state-
  control blocks, and map the result back. Also explain why the transformation
  preserves the equilibrium set.
- **10.8 Equilibrium Selection and Failure Cases.** No findings.
- **10.9 Why This Matters for BGS.** No findings.

## Part IV - Reconstructing the BGS Object (printed pages 135-262)

- **Guide to Part IV: From Published Rows to Candidate Models.** No findings.
- **Chapter 11: From a Hidden Economy to the BGS Candidate.** G2 finding at
  chapter level. The causal sketch is lucid, but Sections 11.8-11.9 compress
  large row families and closure obligations into a few pages before the full
  source reconstruction begins.
- **11.1 Two Interest Rates with Two Different Jobs.** No findings.
- **11.2 A Lower Bound Is a Path, Not a Date Stamp.** No findings.
- **11.3 Why the Applied Model Needs a Filter.** G2/G5 finding. The scalar
  forecast/update analogy motivates filtering, but the move to the nonlinear
  ensemble filter is too quick. Explain what is hidden, what the prior state
  distribution is, how an observation updates it, and how the one-step
  predictive density becomes a likelihood contribution before naming EnKF.
- **11.4 What Households and Firms Supply to the Bank.** Minor G2 finding. The
  receiving objects are well identified, but the term `receiving rows` is
  mechanical (G9); name the household, production, and return equations.
- **11.5 Build the Bank Constraint from the Choice Problem.** No findings. The
  balance sheet, deposit substitution, value coefficients, Lagrangian, FOCs,
  and KKT conditions are explicit.
- **11.6 Follow One QE Purchase Through the Balance Sheets.** No findings.
- **11.7 Where the Three BGS Signs Come From.** No findings.
- **11.8 Reconstruct BGS as Receiving Blocks.** G2/G9 finding. This becomes a
  compact inventory rather than a derivation. It is useful as a roadmap, but
  `receiving blocks` should be expressed as connected economic mechanisms.
- **11.8.1 C.1-C.21: payoffs and propagation.** Minor G2 finding. The section
  states what the family supplies but postpones every derivation.
- **11.8.2 C.22-C.38: bank capacity and liquidity.** Minor G2 finding. Same
  issue; explicitly identify the new liquidity choice and shadow-value question
  that makes the full derivation necessary.
- **11.8.3 C.39-C.85: policy, clearing, and linear receivers.** G2 finding. This
  combines policy, fiscal accounting, asset clearing, linearization, and
  measurement in one short subsection.
- **11.8.4 C.86-C.96: disturbances with named receivers.** Minor G2 finding.
  `Named receivers` explains relevance, but shock innovation units and timing
  are not yet taught.
- **11.9 Why the Rows After C.96 Belong to the Model.** No findings locally. It
  correctly argues that closure is required, though the detailed closure later
  remains incomplete (G2).
- **11.10 The Finite Candidate Questions.** No findings.
- **11.11 What We Have Learned, and What Comes Next.** No findings.
- **Why the Full Source Reconstruction Comes Next.** Minor G3 finding. The
  explanation is necessary, but a standalone section plus a standalone chapter
  wrapper creates a stop-start handoff. Merge it with the opening of Chapter 14.
- **Chapter 12: Which BGS Model Do the Public Materials Define?** No findings at
  chapter level. This is a strong branch-by-consequence narrative.
- **12.1 Branch One: How Does a Bank Discount Future Net Worth?** No findings.
- **12.2 Branch Two: What Does a New Bank Inherit?** No findings.
- **12.3 Branch Three: How Strongly Does the Investment Shock Build Capital?**
  No findings.
- **12.4 Boundary Four: What Does the Long Bond Pay?** No findings. `Boundary`
  names a real unresolved source relation here, not governance.
- **12.5 Boundary Five: A Zero Stock Cannot Be Logged.** No findings.
- **12.6 Keep the Capital Return on Its Proper Clock.** No findings.
- **12.7 The Candidate Family Is Small.** No findings.
- **Chapter 13: Three Experiments, Three Different Answers.** No findings at
  chapter level.
- **13.1 Same Candidate, Two Likelihoods.** No findings.
- **13.2 Replay the Public Counterfactual.** No findings.
- **13.3 Do the Regime Labels Fit the Path?** No findings.
- **13.4 Why OccBin Does Not Erase the Difference.** No findings.
- **13.5 Active Liquidity Remains a Model Question.** No findings.
- **13.6 What Part IV Has Established.** No findings.
- **Derivations and Numerical Evidence behind Part IV.** G3 finding. The label
  announces an evidentiary appendix even though Chapters 14-16 remain in the
  main numbered Part and contain essential premises. Replace it with a normal
  transition into the complete equations.
- **From the Causal Sketch to the Complete BGS Equations.** G3 finding. Another
  wrapper page interrupts rather than advances the argument; fold its
  explanation into Chapter 14.
- **Chapter 14: Source-Led BGS Derivations.** Major G2/G5 finding at chapter
  level. It is comprehensive and often explanatory, but its 70 pages alternate
  derivation, row catalogue, diagnostic, and closure record. Several high-
  priority blocks remain statement-heavy.
- **14.1 Boehl-Strobel Applied Method.** G2 finding. It imports the applied
  filtering architecture rapidly and assumes the reader can connect the state-
  space form to the earlier scalar filter. Show the predictive density and
  update in the report's BGS notation.
- **14.2 Why an Applied Lower-Bound Model Needs Filtering.** No findings.
- **14.3 BGS Lower-Bound Spell Consistency.** No findings.
- **14.4 Worked Transmission Accounting at the Bound.** No findings.
- **14.5 Three Lower-Bound Candidate Diagnostics.** No findings.
- **14.6 BGS Composition Statement.** Minor G9 finding. `Composition statement`
  and layered component labels are useful internally but read like a software
  architecture diagram. Recast as inherited economic mechanisms and BGS
  extensions.
- **14.7 BGS Appendix C.1-C.2 in Source Order.** G2 finding at parent level.
  The source order is preserved, but several choices are stated in compressed
  source form.
- **14.7.1 Household Composition and Utility.** No findings.
- **14.7.2 Budget Constraint and Shadow Prices.** Minor G2 finding. The budget
  and multipliers are explained, but the complete household Lagrangian is not
  displayed before its FOCs are distributed across subsequent subsections.
- **14.7.3 Labor Supply and the Efficient Wage.** G2/G5 finding. The efficient
  wage condition is stated with a short annotation; derive it from the labor
  choice and marginal utilities before using it in C.57/C.68.
- **14.7.4 Direct Household Holdings.** No findings.
- **14.7.5 Intermediate-Goods Firms and Capital Returns.** Minor G2 finding.
  The profit and payoff relations need one explicit derivative and timing
  diagram rather than only source-order commentary.
- **14.7.6 Capital Producers and Investment Dynamics.** G2 finding. The capital
  producer FOC and investment-shock normalization still rely heavily on the SW
  chapter. Repeat the exact BGS substitution that creates the disputed factor.
- **14.7.7 Price Setting, Retailers, and the Price Phillips Curve.** Minor G2
  finding. It is source-faithful but relies on Chapter 6 for the reset-price
  derivation; state the dependency explicitly.
- **14.7.8 Wage Setting and Labor Packers.** Major G2/G5 finding. It inherits
  Chapter 6's missing union reset-wage derivation. The source row and physical
  role are not enough for the reader to reproduce C.68.
- **14.7.9 What C.1-C.21 Supply to the Bank Block.** No findings.
- **14.8 BGS Incentive Constraint and Liquidity.** No findings at parent level.
  The choice problem is substantially rebuilt.
- **14.8.1 The Liquidity Shadow Value Written Out.** No findings. The fixed
  point, term collection, closed form, derivatives, and limiting cases meet the
  teaching standard.
- **14.8.2 The Level Bank Block as a Bank Leverage Relation.** No findings.
- **14.9 BGS Policy, ZLB, QE, and Measurement Hooks.** G2/G9 finding. `Hooks`
  is software vocabulary in an economic heading. More importantly, policy
  choice, lower-bound logic, three policy tools, and measurements enter too
  densely. Split the structural policy equations from observation equations.
- **14.9.1 Fiscal Policy, Resource Use, and Asset Clearing: C.44-C.51.** Minor
  G2 finding. These are accounting/closure rows, but the fiscal authority's
  budget and each market-clearing condition should be read in units before the
  row list.
- **14.10 BGS Household and Direct-Holding Layer.** Minor G9 finding. `Layer`
  is architecture language; otherwise no substantive finding.
- **14.11 BGS Linearized Nonfinancial Block as SW Delta.** G2 finding at parent
  level. Calling it a delta is concise for specialists but asks the outsider to
  compare two large systems mentally.
- **14.11.1 Original-Paper First Guide to the Nonfinancial Linear Rows.** G2/G9
  finding. The guide is a row catalogue. Reorganize around household demand,
  capital formation, production cost, prices, and wages, with source row
  numbers as anchors rather than the story spine.
- **14.11.2 A Row-by-Row Ladder for C.52-C.68.** G2/G5 finding. Consumption,
  investment, capital, and price rows have useful derivation steps; wage C.68,
  observable conversions, and some coefficient collections still jump. A row-
  by-row order also weakens the cumulative mechanism.
- **14.12 BGS Linearized Financial Block.** G2 finding at parent level.
- **14.12.1 Original-Paper First Guide to the Financial Linear Rows.** G2/G9
  finding. It remains a source-row guide rather than a staged derivation of
  bank valuation, spreads, net worth, and leverage.
- **14.12.2 A Row-by-Row Ladder for C.69-C.77.** Major G2/G5 finding. The
  nonlinear bank problem is available earlier, but the linear shadow-value
  equations still move across coefficient expansions rapidly. For every row,
  show the level receiver, first-order perturbation, steady-state coefficient,
  collected linear form, and economic sign. C.75-C.77 are especially
  consequential.
- **14.12.3 A Local Test for Discount-Factor and Entrant-Net-Worth Choices.** No
  findings. It usefully exposes the consequences of the two branches.
- **14.12.4 A Row-by-Row Ladder for C.78-C.85.** Major G2/G5/G6 finding. Fiscal
  return, long-bond payoff, policy-rate roles, purchase residuals, and observed
  shares are different object classes. The current ladder needs separate level
  derivations and unit conversions, especially for C.79 and C.82-C.85.
- **14.13 BGS Shock Processes and Policy-Tool States.** G2 finding at parent
  level.
- **14.13.1 C.86-C.96 as a State-Role Map.** No findings as a map.
- **14.13.2 Process Mechanics behind C.86-C.96.** G2/G5 finding. Several AR/MA
  laws are described by purpose, but innovation scales, stationarity
  assumptions, initialization, and their exact receiver equations are not
  uniformly derived.
- **14.13.3 Why the Post-C.96 Rows Are Not Optional.** G7 finding: the current
  contents omits a space after `14.13.3`. Substantively, no finding: it correctly
  explains why flexible allocation, helpers, observables, OBC semantics, and
  steady-state constants are part of the empirical model.
- **14.13.4 Full-System Rows as Mathematical Commitments.** Major G2/G3 finding.
  This contains required closure, not optional archive material, but much of it
  is still a list of equations and constants. Derive the flexible-output,
  observation, steady-state, and lower-bound closure in the main sequence and
  move only exhaustive source rows to the supplement.
- **14.14 Endogenous QE Rule Extension.** No findings.
- **14.15 Applied Bridge.** Minor G9 finding. `Four layers` is architecture
  language; recast as four economic contributions. Otherwise the synthesis is
  useful.
- **Chapter 15: Alternative BGS Specifications.** G9 finding at chapter level.
  The science is meaningful, but `surface`, `guard`, `marker`, and `candidate
  tree` sometimes make a finite economic model family sound like an internal
  configuration system.
- **15.1 Why This Chapter Exists.** No findings.
- **15.2 How the Alternative Specifications Are Constructed.** No findings.
- **15.3 The Candidate Tree in Plain Language.** G9 finding. Replace
  `executable branch axes`, `source-boundary markers`, `mandatory coherence
  guards`, and `candidate surface` with `alternative economic assumptions`,
  `unresolved source relations`, `consistency conditions`, and `complete model
  specification`.
- **15.4 What Is Inherited.** G7 finding. The table cites current Chapters 3,
  4, 5, 6, and 7 for inherited blocks even though the detailed GK/SW/OccBin/
  Boehl chapters are 5, 6, 9, and 10. Update the routes.
- **15.5 Notation Harmonization for the Delta.** G6 finding. The table is
  necessary and good, but `delta` is not defined as a BGS extension until after
  multiple uses. Define it on first entry and avoid using `surface` for a model.
- **15.6 Coherence Rules That the Delta Must Preserve.** No substantive
  finding; these are real mathematical consistency conditions. Minor G9:
  `branch guard` is avoidable workflow language.
- **15.7 BGS-Specific Additions.** No findings.
- **15.8 Delta Equations.** No findings.
- **15.9 Ambiguities That Must Stay Visible.** No findings.
- **15.10 How Ambiguities Generate Economic Interpretations.** No findings.
- **15.10.1 Plain-Language Map of Live Economic Issues.** No findings.
- **15.11 Coherence Tests for Economic Interpretations.** No findings.
- **15.12 Issue Consequences Written as Equations.** G2/G5 finding. This long
  section carries alternatives into downstream equations, but several
  coefficient-level consequences are presented as result lines. Add the local
  substitution/linearization steps for each disputed sign, date, asset base,
  and unit.
- **15.13 What a Candidate Model Must Preserve.** Minor G9 finding. Replace
  `candidate`/`preserve` checklist language with the economic definition of a
  complete specification.
- **15.14 Where the Derivation Still Stops.** No findings. It names genuine
  scientific omissions and why they matter.
- **Chapter 16: Scientific Cross-Checks.** G9/G10 finding at chapter level. The
  underlying comparisons are scientific, but later sections increasingly use
  `claim classes`, `upgrade criteria`, `gate`, `surface`, and `nonclaim` instead
  of direct statistical and economic conclusions.
- **16.1 Why a Derivation Monograph Talks about Code.** No findings. Software is
  the actual subject.
- **16.2 Three Checks That Must Not Be Confused.** No findings.
- **16.3 What Would Count as Stronger Evidence.** No findings.
- **16.4 Why Computation Comes after the Derivation.** No findings.
- **16.5 What a Software Comparison Actually Compares.** No findings.
- **16.6 Same-Surface Likelihood Bridge.** G9 finding. `Same statistical model
  and parameter point` is clearer than `same surface`. Substantively, the
  likelihood/prior distinction is useful.
- **16.7 Author-Output Counterfactual Check.** No findings.
- **16.8 Exact OBC Validation of the Official Counterfactual Masks.** No
  findings. It states the positive replay, exact test, failure, alternatives,
  and mistaken inference prevented.
- **16.9 Why Active Liquidity Is Still a Model-Design Problem.** No substantive
  finding. Minor G10 wording: replace `boundary blocks` with the exact stronger
  quantitative inference that cannot be made.
- **16.10 Why the Author Method and OccBin Can Agree Yet Still Miss Exactness.**
  No findings.
- **16.11 Author Method versus OccBin.** No findings.
- **16.12 Why These Methods Must Be Inexact When the Regime Test Fails.** G2/G10
  finding. `Must be inexact` is stronger than the text establishes: finite
  search plus failed acceptance for the tested object does not prove every
  implementation must be inexact. State that the returned tested paths are
  inexact relative to the claimed exact regime because their inequalities
  fail.
- **16.13 Claim Classes and Upgrade Criteria.** Major G9/G10 finding. This is
  governance language carrying the scholarly argument. Rewrite as five direct
  scientific propositions: source lineage, restricted likelihood agreement,
  author-output replay, failed exact regime validation, and unresolved active
  liquidity. For each, state evidence, stronger inference not supported, and
  why the distinction matters.
- **16.14 What Can Be Concluded Now.** G9/G10 finding. The conclusions are
  scientifically sound but still use `surface`, `certified`, and `boundaries`.
  State the model, likelihood, replay, and unresolved-equation conclusions
  directly in economics/statistics language.

## Part V - From Equations to Computational Evidence (printed pages 264-273)

- **Guide to Part V: Make Every Computation Answer a Scientific Question.** No
  findings locally. Its promise that only implementation and complete numerical
  records follow after the verdict is broken by the substantive later evidence
  (G3).
- **Chapter 17: What Object Is the Computer Being Asked to Calculate?** G2
  finding at chapter level. It greatly improves the statistical bridge but does
  not yet derive the complete filter or parameter transformations.
- **17.1 From economic equations to observations.** G2/G5 finding. The scalar
  likelihood contribution is good, but the transition from it to filtering the
  latent state is one sentence. Derive the prediction mean/covariance,
  measurement prediction, innovation covariance, update, and sum of predictive
  log densities in a scalar or two-state example. State how the piecewise
  regime enters those steps.
- **17.2 Six objects that must be held fixed.** No findings substantively.
  Minor G9: `bind ... into one computed object` is software idiom; `define the
  same statistical model in both programs` is clearer.
- **17.3 The restricted matched-model experiment.** G2/G5 finding. The
  likelihood/prior arithmetic is clear, but the parameter coordinate
  transformations and prior normalizing constants that create the difference
  are not derived. Show one transformed parameter and its Jacobian/prior
  contribution rather than only reporting the decomposition.
- **17.4 A generated-data experiment and two instructive failures.** No
  findings. It directly classifies the claimed versus computed objects and the
  corrected result.
- **17.5 Why active liquidity is not one switch.** No findings. The fixed point,
  limiting cases, and economic reason for the qualification are explicit.
- **17.6 What this chapter establishes.** No findings.
- **Chapter 18: What Do the Computed Results Actually Teach Us?** No findings at
  chapter level; it is the strongest evidence-to-inference sequence in the
  report.
- **18.1 The posterior has a ridge, not a single clean summit.** No findings.
  The toy observational-equivalence relation makes the statistical geometry
  and economic attribution problem understandable.
- **18.2 The released author output reproduces the mystery.** No findings.
- **18.3 The exact lower-bound test fails.** No findings. It tests and rejects
  successive rescue explanations and explains why the failure matters near the
  headline dates.
- **18.4 The published tables and figures are not all the same object.** No
  findings. The object classes and remaining questions are explicit.
- **18.5 Best-available reconstruction of Appendices I-L.** G3 finding. The
  concise result is in the main body, but important premises for the Appendix
  I-L classifications first appear much later. Bring the defining missing
  equations/objects and decisive evidence into this section; leave exhaustive
  plots and numerical traces in the supplement.
- **18.6 The evidence state before judgment.** Minor G9 finding. `Evidence
  state` is internal review language. Rename it `What the evidence establishes
  before the verdict`. Substantively no finding.

## Part VI - What the Committee Can Conclude (printed pages 275-291)

- **Chapter 19: Errors, Ambiguities, and Missing Model Specifications.** Major
  G4 finding at chapter level. The organization and prose are a large
  improvement, but the mapping is not yet complete in both directions and some
  detailed routes use obsolete names.
- **19.1 Errors That Change the Physical Capital Clock.** No findings at parent
  level.
- **19.1.1 The investment shock has two incompatible normalizations.** No
  findings. Its three child sections are evaluated below.
- **What the problem is.** No findings.
- **Why it is an error rather than harmless notation.** No findings.
- **Where the full derivation is.** G7 finding. Verify all cited titles and
  equation labels against the current report; the current route uses a Chapter
  12 title (`A Timing Guard For The Capital Return`) that is not present in the
  current contents.
- **19.1.2 Installed capital and current capital services are different dates.**
  No findings.
- **What the problem is.** No findings.
- **Why the distinction changes the model.** No findings.
- **Where the full derivation is.** Same G7 route-verification finding.
- **19.2 Errors and Ambiguities in Bank Valuation.** No findings at parent
  level.
- **19.2.1 The C.75 intermediary discount factor has a sign and timing
  conflict.** No findings.
- **What the problem is.** No findings.
- **Why the sign and date matter.** No findings.
- **Where the full derivation is.** No findings after current-title check.
- **19.2.2 The C.77 entrant asset base conflicts with a total-asset code
  reading.** No findings.
- **What the problem is.** No findings.
- **Why a subscript changes QE persistence.** No findings.
- **Where the full derivation is.** No findings after current-title check.
- **19.2.3 The C.79 long-bond row has a sign and coefficient-name conflict.** No
  findings.
- **What the problem is.** No findings.
- **Why the error cannot be repaired in one row.** No findings.
- **Where the full derivation is.** No findings after current-title check.
- **19.3 Liquidity and Policy-Unit Errors.** No findings at parent level.
- **19.3.1 A zero-steady-state liquidity stock cannot be logged.** No findings.
- **What the problem is.** No findings.
- **Why this is a domain and unit error.** No findings.
- **Where the full derivation is.** No findings.
- **19.3.2 Setting one liquidity coefficient to zero does not remove
  liquidity.** No findings.
- **What the problem is.** No findings.
- **Why the labelled knob is not a master switch.** No findings.
- **Where the full derivation is.** No findings.
- **19.3.3 Notional, actual, and observed policy rates cannot be substituted.**
  No findings.
- **What the problem is.** No findings.
- **Why substitution breaks either choices or the regime test.** No findings.
- **Where the full derivation is.** No findings.
- **19.4 Missing Specifications in the Published Paper.** G4 finding at parent
  level. It should also enumerate the missing parameter transformations/prior
  conventions and the flexible-output/measurement definitions needed by the
  likelihood, not only Appendix C and I-L object routes.
- **19.4.1 Appendix C is not a self-executing model.** No findings.
- **What is missing.** G4 finding. The list is correct but too general. Name the
  missing flexible-output equations, helper definitions, observations,
  steady-state equations, shock units, and lower-bound solution conditions that
  Chapter 14 actually found.
- **Why the missing rows matter.** No findings.
- **Where the closure map is.** G3/G7/G9 finding. It directs the reader to a
  `Technical Evidence Archive`, which is not the current Part title, and says
  required closure is retained there. Required closure belongs before the
  verdict and the route must use current titles.
- **19.4.2 Appendices I-L lack complete same-object public routes.** No findings.
- **What the gap is.** No findings.
- **Why the four appendices must remain separate.** No findings.
- **Where the reconstructions are.** No findings after renaming `boundary` as
  the specific missing object.
- **19.4.3 The captured sampler does not match the appendix description.** No
  findings.
- **What the discrepancy is.** No findings.
- **Why exact table arithmetic does not establish posterior convergence.** No
  findings.
- **Where the evidence is.** G7/G9 finding. `Technical Evidence Archive` is a
  stale title; use the current Technical Supplement chapter/section.
- **19.4.4 A reproduced table or graph is not automatically a regenerated
  structural result.** No findings.
- **What the public-object routes establish.** No findings.
- **Why the object class still matters.** No findings.
- **Where the object-by-object classification is.** No findings after route
  title update.
- **19.5 Errors and Alignment Gaps in the pydsge-Based Reconstruction Code.**
  G4 finding at parent level. The ownership distinctions are careful, but the
  section omits or disperses several later consequential implementation issues:
  full parameter-transform/Jacobian parity, exact EnKF likelihood
  transformation, mode/covariance parameter ordering, and Appendix L
  measurement/aggregation definitions.
- **19.5.1 The shock-name lookup invalidated the first known-truth experiment.**
  No findings.
- **What the bug was.** No findings.
- **Why the conclusion was wrong relative to its target.** No findings.
- **Where the repair is documented.** No findings after current-title update.
- **19.5.2 The generated shock scale and declared truth vector disagreed.** No
  findings.
- **What the second bug was.** No findings.
- **What changed after repair.** No findings.
- **Where the full comparison is.** Minor G9 finding. `Detailed computational
  layer` is authoring vocabulary; cite the named scientific section.
- **19.5.3 Measurement covariance and prior accounting were not always
  matched.** G2/G4 finding. The summary identifies the mismatch, but it still
  lacks the actual covariance transformation and one explicit prior/Jacobian
  calculation. The chapter should route to those derivations once added.
- **What the comparison error was.** No findings.
- **What the matched decomposition establishes.** No findings.
- **Where the derivation and evidence are.** G2 finding. It points to a scalar
  conditional likelihood, not a complete derivation of the filter, covariance,
  and parameter transformation implicated by the error.
- **19.5.4 A stale default argument enforced an obsolete root-distance
  restriction.** No findings.
- **What the bug was.** No findings.
- **Why it changed the scientific classification.** No findings.
- **Where the repair and remaining gap are.** G9 finding. `Pre-sampler` and
  `guard policy` are engineering labels; state that a finite source-near
  candidate exists but has no stationary posterior mode/covariance suitable for
  sampling.
- **19.5.5 Derived parameters must be recomputed in both implementations.** G2
  finding. The chain rule is useful, but at least one actual BGS derived
  coefficient should be differentiated and carried into both implementations.
- **What the mismatch is.** No findings.
- **Why point agreement cannot repair this mismatch.** No findings.
- **Where the software mapping is explained.** G7/G9 finding. It cites the
  nonexistent `Technical Evidence Archive`; use current Chapter 20/21 or the
  named numerical section.
- **19.5.6 Historical compatibility failures were not economic failures.** No
  findings. Software vocabulary is legitimate here.
- **What failed.** No findings.
- **Why this is not a paper verdict.** No findings.
- **Where the environment boundary is.** G7 finding. Update the stale archive
  title.
- **19.5.7 Initial states and residual shocks were a closed alignment gap.** No
  findings.
- **What had not initially been demonstrated.** No findings.
- **What the later audit established.** No findings.
- **Why it remains useful in the error chapter.** No findings.
- **19.6 Validation Gaps That Limit the Strong Numerical Reading.** G4 finding
  at parent level. Add the accepted-amplitude versus full-amplitude synthetic
  validation limit and the absence of a reviewed recovery criterion, both of
  which are consequential in the later evidence.
- **19.6.1 The posterior has a live identification ridge.** No findings.
- **What the evidence shows.** No findings.
- **Why this is not merely a request for a longer chain.** No findings.
- **Where the argument is.** No findings.
- **19.6.2 The public replay does not validate an exact lower-bound
  equilibrium.** No findings.
- **What is positively reproduced.** No findings.
- **What fails.** No findings.
- **Where the exact tests are.** No findings after current-title update.
- **19.6.3 Cross-software agreement is narrower than model validation.** No
  findings.
- **What agreement establishes.** Minor G9 finding: replace `paper-shadow
  candidate` and `computational object` with the exact restricted equations and
  parameterization being compared.
- **What agreement cannot establish.** No findings.
- **Where the boundary is derived.** Minor G10 wording: rename to `Why agreement
  cannot identify the unique BGS specification`.
- **19.7 How the Errors Re-enter the QE Story.** G4/G9 finding. This synthesis
  is useful, but it again routes substantive calculations to a Technical
  Supplement after the verdict and closes with `scientific boundary`. State the
  positive mechanism, the exact unsupported numerical inference, and why the
  missing closure prevents it.
- **The BGS Paper Is Informative, but Its Strongest Numerical Reading Is Not Yet
  Defensible.** Major G3 finding at chapter level. This cannot be the final
  verdict while later chapters introduce material premises and another final
  verdict.
- **What we learned about QE.** No findings.
- **What is wrong relative to the strongest published reading.** No findings.
- **The affirmative result.** No findings.
- **Committee decision.** No findings locally. Globally premature under G3.
- **What evidence would move the decision.** No findings. The four falsifiers
  are concrete and scientific.

## Part VII - Technical Supplement (printed pages 292-423)

- **Part VII: Technical Supplement: Derivations, Computation, and Reproduction
  Evidence.** Major G3 finding. The title promises specialist support, but the
  Part contains reader-essential evidence and renewed verdicts. Recompose by
  scientific necessity, not chronology: move verdict premises forward; retain
  implementation, exhaustive numerical records, plots, commands, and source
  provenance here.
- **How To Check the Detailed Computational Evidence.** G3/G9 finding. It
  claims every answer is already in Part VI, but the later material sharpens or
  changes several answers. `Detailed divisions`, `claim you want to check`, and
  `worked computational details` also foreground document process. State which
  reproducibility questions the appendix answers after the main scientific
  result is genuinely complete.
- **Detailed Computational Division: From Equations to Computational
  Evidence.** G9 finding. Remove this wrapper; it adds no scientific object.
- **Guide to Part V: Make Each Check Answer Its Own Question.** G3 finding. A
  third Part V guide after the verdict restarts an already completed argument.
  Keep only appendix navigation that is genuinely needed.
- **Chapter 20: pydsge Bugs, Runtime Issues, and Their Mathematical Causes.**
  No G3 finding for actual software material. G9 finding at chapter level:
  `layers`, `surface`, and `boundary` repeatedly replace the specific YAML,
  likelihood, transform, posterior, or lower-bound object.
- **20.1 Why This Chapter Exists.** Minor G9 finding. Replace the four `layers`
  with source equations, YAML definitions, runtime environment, and stored
  numerical results. Substantively no finding.
- **20.2 Local Reconstruction Boundary.** G9/G10 finding. The ownership and
  preservation facts are useful, but `boundary`, `repair surface`, and
  `same-surface candidate` sound like internal process. State directly which
  files were unchanged, which local copies were translated, and what inference
  that prevents.
- **20.3 A Reader's Map of the pydsge Objects.** G2 finding. The six YAML blocks
  are well motivated, but parameter transforms and derived coefficients remain
  descriptions. Give one actual YAML coordinate-to-structural transform,
  Jacobian/prior effect, and derived-parameter recomputation example.
- **20.4 Compatibility Issues Are Not Model Equations.** No findings. Software
  vocabulary is the domain here and the mistaken inference is explicit.
- **20.5 Mathematical Issues That Appeared as pydsge Bugs.** G9 finding. The
  content is relevant, but `model-surface issue` and `stored output path` should
  be replaced by the exact parameter-dependent equations or numerical object.
- **20.6 The Active Liquidity Problem in Plain Language.** No substantive
  finding. Minor G9: replace three `interpretations` described as code surfaces
  with three explicit counterfactual definitions.
- **20.7 Prior, Transform, and Covariance Issues.** Major G2/G5 finding. It
  explains posterior geometry intuitively but does not derive the transformed
  posterior, Jacobian, Hessian/covariance mapping, or the actual BGS derived-
  parameter difference. This is a highest-priority computational derivation.
- **20.8 What a Fresh Student Should Do First.** No findings. The software
  workflow is the actual subject and the scientific reason for the order is
  stated.
- **20.9 Runtime Timing Evidence and Software Stack.** No findings. It correctly
  treats heterogeneous timing rows as descriptive rather than a method ranking.
- **Chapter 21: Dynare, YAML, and MOD Implementation Guide.** No G3 finding for
  implementation detail. G2/G6 finding at chapter level: several parameter,
  observable, and covariance translations still need algebra, not only file
  mapping.
- **21.1 Why a Dynare Chapter Is Needed.** No findings.
- **21.2 The Main Implementation Objects.** G9 finding. `Objects` is acceptable
  software language, but `substrate`, `bridge surface`, and similar inherited
  terms should name the `.mod`, data, parameter map, and mode files directly.
- **21.3 The Limited-B16 Implementation Substrate.** G9 finding. Rename as the
  `Limited-B16 Dynare specification`. G2 finding: state all economic omissions
  and parameter-coordinate transformations at first use.
- **21.4 How the YAML Becomes a Dynare MOD File.** G2/G5 finding. The mapping is
  useful but needs one complete example from a YAML equation through variable
  ordering, parameter substitution, lead/lag notation, and the resulting
  Dynare equation.
- **21.5 Observable and Data Mapping.** Major G2/G5/G6 finding. Work each
  transformation from model level/log deviation to the data series, including
  annualization, steady-state means, GDP scaling, sample dates, actual versus
  notional rate, and measurement covariance.
- **21.6 A Fresh-Student Dynare Reproduction Walkthrough.** No findings as
  software/reproducibility documentation.
- **21.7 What a Student Can and Cannot Conclude from the Limited-B16 Code.** No
  findings. The limitation gives the exact stronger inference prevented.
- **21.8 What the MOD File Means Economically.** No findings.
- **21.9 Mode Files, Covariance, and Short MCMC.** G2/G5 finding. Explain the
  parameter ordering and covariance transformation mathematically, and make
  clear why a short chain tests mechanics rather than posterior convergence.
- **21.10 What Has Not Been Implemented in Dynare.** No findings.
- **Current Numerical Evidence: What Each Check Establishes.** Major G3 finding
  at chapter level. It is a second concise Part V after the verdict. Reconcile
  any unique scientific result into Chapters 17-18 and remove the duplicate
  chapter from the final reader path.
- **One Evidence Ladder, Five Different Claims.** G9 finding. The distinctions
  are good, but a `ladder` is internal classification language. Teach the five
  questions linearly in Chapter 17 rather than re-tabulate them here.
- **The Declared Restricted Surface and Cross-Software Result.** G9/G10 finding.
  `Current report surface`, `active-lambda paper-shadow`, `predecessor evidence`,
  and `does not transfer automatically` require project history. State the
  actual active-liquidity equations and four tested parameter points.
- **Posterior Evidence: A Live Ridge, Not a Clean Peak.** G3 finding. This is a
  substantive premise already summarized in 18.1; merge any unique diagnostics
  into 18.1 and retain exhaustive traces here.
- **Synthetic Checks: Two Invalid Experimental Definitions and the Correct
  Result.** G3 finding. The corrected scientific result belongs in Chapter 17;
  exact run history can remain here.
- **Author Output Reproduces the Headline Path.** G3 finding. Duplicate of 18.2.
- **Why Exact Structural OBC Validation Does Not Follow.** G3 finding. Duplicate
  premise of 18.3; retain event records here, not a second argument.
- **Current Numerical Decision.** Major G3/G9 finding. A second decision after
  the verdict is structurally wrong and uses `surface`/`boundary` language.
- **Published-Object Dossier: Exact Matches, Replays, and Reconstructions.**
  Major G3 finding. The object-by-object evidence is scientifically important;
  its concise conclusions belong in 18.4-18.5 before the verdict, while exact
  tables/figures can remain here.
- **The Dossier in One View.** G9/G10 finding. The dense table uses `route`,
  `boundary`, and compact limitations. Teach each object in prose before any
  summary table.
- **Exact Table Reproduction and Its Posterior Limit.** No findings
  substantively; G3 requires its premise before the verdict.
- **What the Figure Evidence Shows.** No findings substantively; G3 requires
  the main inference before the verdict.
- **Best-Available Appendix I-L Reconstructions.** G3 finding. Move the defining
  missing relations and strongest result for each appendix into 18.5; retain
  plots and exhaustive values here.
- **Published-Object Decision.** Major G3 finding. Another post-verdict
  decision; merge it into Part VI.
- **How the Numerical Interpretation Changed as Evidence Accumulated.** Major
  G3/G9 finding. Historical interpretation is provenance, not a continuation of
  the scientific result. It should not precede a new 100-page argument and new
  verdict inside the Technical Supplement.
- **Preface.** Major narrative finding. It restarts the monograph after page 318
  with foundational GK/SW explanations already taught. Remove from the reader-
  facing PDF or recast as a short provenance note.
- **Earlier Technical Summary of the Same Evidence.** Major G3/G9 finding. The
  title admits duplication. Remove after unique content is reconciled.
- **Executive Summary for the Committee.** Major G3 finding. A committee
  summary after the committee verdict is misplaced.
- **Six Different Scientific Statements.** G9/G10 finding. `Claim levels`,
  `supporting rows`, and `blocked final row` turn epistemic distinctions into a
  governance grid. Express the actual propositions and evidence directly.
- **What the Evidence Does Not Establish.** Major G10 finding. It is a
  freestanding nonclaim list. Pair each limit locally with the positive result,
  tempting inference, reason, and error prevented.
- **How To Read the Document.** Major G3 finding. A reading guide on page 324 is
  too late and restarts navigation after the verdict.
- **Numerical Evidence, MCMC Diagnostics, and Replication Verdict.** Major G3
  finding. It contains decisive and sometimes more detailed scientific
  premises after the verdict. Recompose the essential result into Part V and
  keep only exhaustive numerical evidence here.
- **The Scientific Questions Must Remain Separate.** G9 finding. The scientific
  distinctions are valid; `layers`/`rungs`/`upgrade` language is not needed.
- **Same-Surface pydsge-Dynare Result.** G2/G9 finding. Replace `surface` with
  the declared state-space equations and derive transform/prior parity.
- **MCMC and Mechanics Evidence.** G3 finding. The chain diagnostics are verdict
  premises and must be summarized before Part VI.
- **Limited-B16 Posterior Interpretation.** G3/G6 finding. It supplies an
  extensive economic posterior reading after the verdict, while the main Part
  V discusses a later active-liquidity candidate. The relationship between
  Limited-B16 and active-lambda must be explicit before any posterior
  interpretation, or the reader cannot know which model the moments describe.
- **Synthetic-Data and Known-Truth Evidence.** Major G2/G3/G9 finding. This long
  section contains a valuable scientific sequence, including two invalid
  definitions and their repairs, but it is chronological and saturated with
  `blocker`, `gate`, `frontier`, `artifact`, and D-number language. Recompose
  the current valid experiment in Part V; move superseded trials and exact run
  records to a concise historical appendix.
- **Author-Output Counterfactual Replay.** G3 finding. Essential positive
  premise; Part V's concise version should absorb any unique definition and
  result.
- **Official-Mask OBC Validation Result.** G3 finding. Essential negative
  premise; Part V's exact-test section should absorb every decisive rescue test.
- **Replication and Non-Replication Verdict.** Major G3/G9/G10 finding. Another
  verdict after the verdict, organized through `gates`, `nonclaims`, and
  `claim levels`. Remove after reconciliation.
- **The Restricted Active-Lambda Model and What a Full BGS Model Still Needs.**
  G3/G9 finding. The model definition and missing equations belong before the
  verdict; `committee blocker`/`surface`/`scope boundary` do not.
- **The Remaining Scientific Questions in Plain Language.** No finding in
  intent, but G3 requires it earlier and G9 requires removal of surrounding
  status language.
- **What Would Upgrade the Evidence.** G9 finding. Rename as the experiments or
  source evidence that would decide each scientific question. Remove `upgrade`,
  `gate`, `certificate`, and `frontier` metaphors.
- **Replication Results from the Published RES Objects.** G3 finding at chapter
  level. This is substantive evidence needed for the verdict. Integrate the
  object-class conclusions before Part VI; retain figures and detailed
  comparisons here.
- **What Is Being Replicated.** No findings substantively. G3 placement failure.
- **Official Source Objects.** No findings. Source provenance may remain in the
  supplement, but conclusions that rely on it must cite it before the verdict.
- **Appendix Object Triage.** G9 finding. `Triage` is project-management idiom;
  use `Which appendix objects are publicly reconstructible`.
- **Official Rendered-Figure Comparison.** No findings.
- **Figure 1: Balance-Sheet Measures.** No findings.
- **Figures 2 and 3: Counterfactual Simulations.** No findings locally. G3
  requires the exact-regime qualification before the verdict.
- **The Lower-Bound Qualification.** No findings substantively; G3 placement
  failure.
- **Tables 1 and 2: Posterior Estimates.** No findings locally.
- **Figures 4 and 5: Impulse Responses.** No findings locally.
- **Appendix Table D.1 and Appendix N.** No findings locally.
- **Appendix Mechanism IRFs and Comparison Figures.** G3 finding. The status of
  which mechanism figures are only bounded reconstructions should be stated in
  18.4-18.5.
- **What Has Not Yet Been Replicated.** G10 finding. Avoid a freestanding list;
  place each limitation after its corresponding positive reconstruction and
  explain the inference prevented.
- **Implication for the Current Verdict.** Major G3 finding. Another verdict
  contribution after Part VI; merge it earlier.
- **Consolidated Paper, Code, and Replication Issues.** Major G3/G4 finding. It
  is a second error-summary chapter after Chapter 19 and includes issues and
  conclusions not fully mapped to Chapter 19. Reconcile bidirectionally, then
  retain only specialist detail.
- **Why This Final Chapter Is Needed.** Major G3 finding. A `final chapter`
  after the final verdict proves the structure is not final.
- **The Main Scientific Finding.** Major G3 finding. Move before the verdict and
  eliminate duplication.
- **Declared Candidate Surface for This Committee Package.** Major G9 finding.
  `Declared`, `surface`, and `package` are process terms. Define the equations,
  parameters, data, and unresolved alternatives directly.
- **Final Scientific Surface Gate.** Critical G9 finding. This heading is
  explicitly prohibited governance metaphor in ordinary scholarly exposition.
  Replace the entire gate/portfolio/closure discussion with direct evidence
  and verdicts or remove it as duplicated history.
- **Paper and Appendix Issues.** G4 finding. Its child issues overlap Chapter 19
  but include sharper or additional details. Reconcile them into Chapter 19.
- **The appendix is compressed rather than self-executing.** No findings
  substantively; duplicate of 19.4.1.
- **C.52-C.68: nonfinancial rows.** G4 finding. Chapter 19 does not currently
  give these rows their own complete error/derivation summary.
- **C.71: liquidity and zero steady state.** Duplicate of 19.3.1; no new
  substantive finding.
- **C.75: intermediary discount factor.** Duplicate of 19.2.1.
- **C.77: new-bank asset base.** Duplicate of 19.2.2.
- **C.79: long-bond return.** Duplicate of 19.2.3.
- **Post-C.96: missing full-system commitments.** Duplicate of 19.4.1 but with
  more specificity; move the specifics into Chapter 19.
- **Code and Runtime Issues.** G4 finding. Reconcile all consequential children
  with 19.5.
- **The pydsge work is local reconstruction, not an upstream patch.** No
  findings substantively; actual software scope.
- **Compatibility failures are different from model failures.** No findings.
- **Active liquidity is a model-design issue.** Duplicate of 19.3.2/20.6.
- **Mode and covariance issues are posterior-geometry evidence.** G4 finding.
  Chapter 19 should explicitly include the transform/covariance derivation gap.
- **Dynare is a bridge, not the original source package.** No findings.
- **Replication Evidence and Its Limits.** G3/G10 finding. Required conclusions
  belong before the verdict and limitations must be local.
- **Evidence Needed for Stronger Replication Conclusions.** G9 finding. Replace
  `target classes`, `close`, and `upgrade paths` with the exact experiments and
  source objects that would decide the claims.
- **What the Committee Can Rely On.** Major G3 finding. The committee cannot be
  asked to return for a second reliance statement after its verdict.
- **Final Committee-Facing Verdict.** Critical G3 finding. This is a second
  final verdict. There must be one verdict, after all required premises and the
  complete error summary.

## Part VIII - Provenance of the Scientific Interpretation (printed pages 424-431)

- **Part VIII: Provenance of the Scientific Interpretation.** Provenance may
  follow the verdict, but the current section still repeats scientific
  conclusions and open-gap classifications. Retain only the history needed to
  understand how evidence changed interpretation; do not let it supply a
  premise missing from Parts V-VI (G3).
- **How New Evidence Changed the Interpretation.** G9 finding. D-number history
  is acceptable as provenance coordinates only. The chapter must not use
  `closure`, `gate`, `status`, `blocker`, or `surface` as its explanatory
  vocabulary.
- **What D379-D381 Established.** G9 finding. Translate the D-number results
  into named source, likelihood, posterior, or counterfactual evidence before
  using the identifiers.
- **Which Questions the Existing Evidence Answers.** No findings in intent;
  verify that every answer already appears before the verdict (G3).
- **What D445 Changed in the Verdict.** G3 finding. A verdict should not change
  in provenance after the final verdict. State the historical change without
  issuing the current conclusion again.
- **Seven Scientific Conclusions.** G3 finding. If current, move before the
  verdict; if historical, label the date-specific former interpretation.
- **Why Each Conclusion Follows.** G3 finding. Derivations/evidence needed for
  the current verdict cannot first appear here.
- **Clean Remaining Gap List after D445 Closure.** Major G9/G10 finding. `Clean`,
  `gap list`, and `closure` are workflow terms. Convert to dated unresolved
  scientific questions and explain their consequences.
- **Evidence Exhaustion Standard.** Major G9 finding. This is internal review
  policy, not reader-facing economics. Remove from the report or retain in a
  repository record.
- **D446 Remaining-Gap Closure Upgrade.** Critical G9 finding. The heading is
  entirely governance language; remove from reader-facing prose.
- **D446 Decisions in Plain Language.** G3/G9 finding. If the decisions are
  scientifically current, they belong before the verdict and should be stated
  without D-number/control vocabulary.
- **What D446 Removes from the Open-Blocker List.** Critical G9/G10 finding.
  `Open blocker`, `claim class`, `positive closure`, `true blocker`, `future
  gates`, and `report can end` are orchestration language. Remove.
- **Current Final Verdict after D446.** Critical G3 finding. This is a third
  final verdict. Reconcile its positive/negative substance into the single Part
  VI verdict and delete this repetition.

## Reference Guide and bibliography (printed pages 433-441)

- **Reference Guide.** No findings.
- **Reader's Notation and Equation Guide.** Minor G9 finding. `Reference layer`
  can simply be `reference guide`. Substantively useful.
- **Core Household and Macro Objects.** No findings.
- **Capital, Production, and Return Objects.** No findings.
- **Bank Balance-Sheet and Shadow-Value Objects.** No findings.
- **Policy, QE, Liquidity, and Observables.** G6 finding. The table usefully
  separates level liquidity and its scaled observable, but it should add units
  for each policy/QE series and explicitly distinguish purchases, stocks, and
  residuals.
- **Live Ambiguity Map.** No findings. It summarizes rather than introduces the
  main ambiguities.
- **Equation Family Map.** Minor G10 wording: replace `does not certify` with
  the direct explanation that C.1-C.96 omit the flexible-output, observation,
  steady-state, and lower-bound equations required to compute the estimated
  model.
- **Bibliography.** G7 finding. Entry 14, `BGS project source fixture`, is not a
  conventional scholarly source. Replace it with precise public/local source
  citations or a clearly labelled repository-data provenance note. Verify that
  all manuscript/repository citations provide enough bibliographic information
  for an external committee reader.

## Required global checks before repair can be declared complete

### G4 bidirectional error-summary reconciliation

Chapter 19 must be compared against every error or consequential discrepancy
in Chapters 12, 14-18, 20-21, the long numerical chapter, the published-object
chapter, and the later consolidated-issues chapter. At minimum, decide and
record a Chapter 19 entry or explicit exclusion reason for:

- the incomplete wage-setting derivation behind C.68;
- the incomplete observation/annualization/flexible-output mapping;
- QL/state-control preprocessing assumptions and rank failures;
- full parameter-transform, prior-Jacobian, and derived-parameter parity;
- accepted-amplitude versus full-amplitude synthetic validation and the
  recovery criterion;
- Appendix J endpoint ambiguity;
- Appendix K ridge/posterior object gap;
- Appendix L private-loan scale, household aggregation, debt stabilizer, and
  BAA/private-loan measurement/covariance gaps;
- source-row versus code naming for every C.52-C.85 receiver;
- current versus superseded candidate specification in every posterior and
  counterfactual result.

The backstage mapping should be exhaustive; the reader-facing Chapter 19
should remain prose, not become a dense matrix.

### G6 notation reconciliation

Adopt and enforce one main-report convention for:

- installed capital versus current effective capital services;
- level versus log deviation versus absolute deviation;
- bank-held, household-held, central-bank-held, and total assets;
- gross level returns, net rates, and log deviations;
- notional, actual, real deposit, and observed policy rates;
- structural liquidity, its state process, and its GDP-scaled observable;
- primitive parameters, sampler coordinates, transformed parameters, and
  derived steady-state coefficients;
- likelihood, prior density, posterior kernel, posterior distribution, and
  stored author-output summaries.

Every source-notation excursion must translate at entry and return to the main
notation at exit. The final glossary is a reference, not permission to define a
symbol after its first use.

### G7 typo and route checks

Confirmed or high-priority candidates:

- insert the missing contents space in `14.13.3 Why The Post-C.96 Rows Are Not
  Optional`;
- correct stale chapter numbers in the second Part III guide;
- update Chapter 15's inherited-source chapter routes;
- replace all obsolete `Technical Evidence Archive` references with current,
  exact section titles or move the required content before the verdict;
- verify the absent/current title `A Timing Guard For The Capital Return` in
  Chapter 19 routes;
- check title capitalization consistency (`To`, `The`, `And`) across headings;
- proofread all C.52-C.85 signs, hats, bars, lags, and coefficient names against
  their level equations;
- verify author names and source dates in the bibliography;
- inspect generated PDF text for broken symbols/control characters after
  extraction is not enough; the rendered glyphs must be checked visually.

### G8 rendered-page inspection

The clean diagnostic build reports no overfull boxes, undefined references, or
undefined citations. It reports underfull boxes around the conceptual object
table and the dense numerical/dossier tables near printed pages 311-315. These
are candidates, not verdicts.

G8 remains open for every page because no current record demonstrates an
ordered normal-resolution visual inspection of all 452 physical pages. The
next audit pass must inspect physical pages 1-452 in order and record, at
minimum:

- headings separated from their opening explanation;
- equations separated from need or interpretation;
- tables with compressed or visibly poor line breaks;
- clipped or unreadable equations and figures;
- captions or footnotes stranded from their object;
- excessive blank pages or wrapper/title pages interrupting the argument;
- sudden notation changes visible on the rendered page;
- bibliography and final-page layout.

Contact sheets and the build log cannot clear this check.

## Repair order implied by the findings

1. Recompose the complete evidence and verdict boundary: move every necessary
   premise from Part VII into Parts V-VI, reconcile Chapter 19 bidirectionally,
   and leave one final verdict.
2. Repair the high-priority derivation gaps in document order: Chapter 6 wage
   setting and observations; Chapter 10 QL preprocessing; Chapter 11/14
   filtering; C.1-C.21; C.69-C.85; post-C.96 closure; parameter, prior,
   likelihood, and covariance transformations.
3. Remove duplicate wrapper pages and repeated guides while preserving all
   scientific content. This is narrative recomposition, not shortening.
4. Rewrite workflow language contextually, concentrating first on Chapters
   15-16, the post-verdict numerical material, the consolidated-issues chapter,
   and provenance.
5. Rewrite limitations locally using positive result, tempting inference,
   reason it fails, mistaken conclusion prevented, and evidence that would
   decide it.
6. Complete the notation, route, typography, and page-by-page rendered audit.
7. Only after author-side repairs, seek an unaided chemist/physicist reader.

## Audit verdict

The report is genuinely readable through large parts of the opening, economic
mechanism, branch analysis, and main evidence sequence. It has not yet achieved
the agreed standard. The largest remaining defect is structural, not cosmetic:
the document reaches a verdict before all required reasoning and then restarts
the scientific argument, error summary, and verdict inside a Technical
Supplement. The largest local mathematical-pedagogy defects are the uneven
derivations identified above. The largest language defect is the concentration
of internal project-control vocabulary after Part VI.

This file is a diagnosis only. It does not change the report and does not claim
reader acceptance. The strongest current status remains:

```text
complete_body_rewrite_independent_reader_pending
```

with the more precise repair state:

```text
gaps_2_10_and_language_diagnosed_repair_required
```
