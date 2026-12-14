# AI Junior PI Reader-State Transition Product Iteration

Date: 2026-07-19

Status: `REGRESSION_EXECUTED_AWAITING_PI_READER_VERDICT`

## Product Objective

Improve AI Junior PI's scholarly-authoring behavior, using the industry-DSGE
document as a regression test.  Completing or locally polishing the document is
not the objective.  The objective is to make the agent prevent a class of
reader failure that the M4 program missed:

```text
the global argument is visible
but a local section introduces a formal object before the reader knows
why the object is needed or how it grows from the preceding discussion
```

## Observed Product Failure

The M4 candidate passed its author-run reader questions and improved pages
7--16.  The PI then found that the first Part I section still arrived abruptly:
the document announced the global claim and moved directly into a $J$-industry
matrix, orientation convention, spectral-radius condition, inverse, and
Neumann series.  The reader could reconstruct the point after reading the
section but was not prepared for the formal object at entry.

This is product evidence because the prior program certified the path while the
actual reader still experienced an unanticipated transition failure.

## Skeptical Plan Audit

The plan passes after rejecting four misleading criteria:

- finishing M4 or M5 is not a success criterion;
- compilation, page count, and preserved equation counts are diagnostics only;
- adding one motivational paragraph would test local editing, not AI Junior PI;
- the author answering whole-slice questions cannot substitute for a local
  reader-state test.

Baseline: the hash-bound M4 candidate that the PI inspected.

Primary criterion: after the reusable behavior is changed and rerun, a reader
entering each bounded Part I mechanism section can explain why the section is
needed, what new object it introduces, how that object relates to the preceding
economic story, and what it still cannot answer before relying on later pages.

Vetoes:

- a document-only patch before the reusable lesson is installed;
- a new runtime, controller, database, or schema family;
- generic motivation detached from the equations;
- extra boxes or headings that leave the cognitive jump unchanged;
- scientific claims or source equations changed for narrative convenience;
- retrospective whole-slice comprehension used to certify local pacing;
- program closure before PI or independent-reader inspection.

## Which AI Junior PI Behaviors Failed

1. **Proposal-to-execution loss.** The proposal specified reader briefs,
   section-purpose records, and reader-friction records.  M3 retained the global
   argument state but dropped the local section-purpose and friction behavior.
2. **State granularity.** The program represented what the reader should believe
   before and after a source turn, but not what the reader actually knows at the
   first sentence of the next section.
3. **Missing prerequisite and burden accounting.** No step asked whether the
   opening simultaneously introduced a new economic object, indexing
   convention, matrix orientation, mathematical operator, and technical
   condition.
4. **Late evaluation.** Confusion was tested after the whole slice, when later
   explanation could repair an initially abrupt transition retrospectively.
5. **Self-evaluation leakage.** The authoring agent answered its own frozen
   questions using the argument state it had written.  The test favored intended
   structure over the reader's moment-by-moment experience.
6. **Learning retrieval failure.** After PI feedback, the first response again
   proposed a local paragraph repair even though the AI-PostDoc skill requires
   controller-lesson installation before another local repair.
7. **Premature closure.** M5 retained the skill and closed the program before
   actual PI inspection of the promoted candidate.

## Modified Authoring Program

Add a reusable `reader_state_transition_loop` for every mechanism-bearing
section or important displayed object.

### Before prose or formalism

Record ephemerally in the live document plan:

1. **Entry state:** what the reader can know from the immediately preceding
   page, not from later sections or repository history.
2. **Local question:** the concrete economic or scientific question now open.
3. **Prior-object insufficiency:** why the existing story, model, or evidence
   cannot answer it.
4. **Concrete bridge:** one example, case, or observable relation that makes
   the new object useful.
5. **Smallest new object:** describe it in words before assigning notation.
6. **Burden budget:** list simultaneous new burdens: mechanism, data object,
   indexing convention, notation, operator, assumption, or solution method.
   Stage them if more than one is essential.
7. **Formalization ladder:** concrete case -> verbal relation -> notation ->
   equation -> interpretation or limiting case.
8. **Exit state:** what the reader can now explain and why the next section is
   necessary.

### Local interruption test

Inspect the rendered transition using only:

- the preceding page or final preceding paragraph;
- the new heading;
- the opening prose through the first important display.

The transition fails unless a prepared reader can answer:

1. Why is this section appearing now?
2. What concrete problem is the new object solving?
3. What do the new symbols represent in the running example?
4. Which burden is being introduced now, and which burdens are deferred?
5. What can the displayed object establish, and what can it not establish?

The next action after failure is to revise the authoring policy or the same
artifact as appropriate.  Passing the end-of-section or end-of-chapter retell
does not override a failed transition test.

## Product Surfaces To Change

- `docs/AIpostdoc/skills/ai_postdoc/SKILL.md`
- `/home/chakwong/.codex/skills/repair-scholarly-readability/SKILL.md`
- `/home/chakwong/.codex/skills/repair-scholarly-readability/references/reader_comprehension_contract.md`

No new runtime or structured record format will be created.  The state is an
authoring discipline carried in the existing plan or working note.

## Regression Application

After the reusable change validates, create a separate candidate from the M4
baseline and rerun the modified program across the bounded Part I path:

- Part I entrance and network accounting;
- transition into BCRM;
- transition into Nakamura--Steinsson;
- transition into Rubbo;
- transition into Pasten--Schoenle--Weber.

Do not patch only the PI-named paragraph.  Inspect each transition for the same
failure class.  Preserve all scientific equations, results, assumptions,
source boundaries, later parts, and nonclaims.

## Regression Reader-State Map

| Transition | Entry knowledge | Missing local need in M4 | Simultaneous burdens in M4 | Modified-program repair |
| --- | --- | --- | --- | --- |
| Part I to network accounting | The public-order story has a recipient, suppliers, customers, and ambiguous signs. | The reader is not shown why direct and indirect exposure need a compact bookkeeping object before behavior can be studied. | Industry indices, matrix orientation, elasticity meaning, spectral radius, inverse, and infinite series. | Use a three-industry purchase path and a numerical two-link example; introduce a row as one user's supplier exposures; only then generalize to `Omega`, powers, convergence, and the inverse. |
| Accounting to BCRM | The network records paths but not prices, quantities, capital, or choices. | The reader is not told why final demand is the first behavioral margin to add. | A six-sector model, CES aggregator, elasticity, weights, relative prices, and sectoral demand. | Pose the public-order quantity question; explain that relative-price-sensitive final demand is the first missing choice rule; introduce the consumption equation as that rule before adding production, inputs, and capital. |
| BCRM to Nakamura--Steinsson | A complete model produces heterogeneity but bundles many real and nominal margins. | The reader is not prepared for a production equation that deliberately discards bilateral industry structure. | New sector meaning, continuum of firms, production technology, roundabout inputs, menu costs, and endogenous adjustment. | State the isolation strategy first: hold input structure common so selection into price adjustment becomes the moving object; interpret the production function as the simplification that makes this experiment possible. |
| Nakamura--Steinsson to Rubbo | Mean frequency is insufficient, but the source uses common input structure. | The reader is not shown how price adjustment changes the weight of each network path before seeing `(I-Omega Theta)^{-1}`. | 405 industries, wage sector, Calvo probabilities, transformed rigidity, diagonal matrix, and adjusted inverse. | Return to the supplier path: each link now carries both an input exposure and a price-adjustment term; introduce `Theta` as the diagonal collection of those terms, then explain why repeated nominal paths use `Omega Theta`. |
| Rubbo to Pasten--Schoenle--Weber | Rigidity and network position interact in propagation. | The reader is not given a plain object for the new origin-ranking question before the multiplier vector. | Sectoral shocks, monetary rule, matrix orientation, `Lambda`, final shares, input share, multiplier vector, inverse, and norm. | Define effective origin importance in words: size, price response, and downstream reach compressed into one weight per origin; then introduce `chi` as that vector and the norm as the aggregate amplification summary. |

The common failure is not lack of transition prose.  It is missing local
problem formation before formalization.  The regression therefore changes the
order of explanation, not merely the amount of explanation.

## Evidence And Stop Condition

The consolidated result must compare M4 with the revised candidate and state:

- which product behavior changed;
- which transition failures the revised program detected without another PI
  paragraph-level instruction;
- what reader-facing changes followed;
- whether source, mathematics, and rendering were preserved;
- what still requires PI or independent-reader evaluation.

Stop automatic work after the bounded regression.  Do not claim the product
gap closed until the PI inspects the revised candidate.
