# First-Year Self-Contained Foundation Close

Target:

```text
first_year_self_contained_foundation_close_review
```

Authority boundary:

```text
chapter_reader_facing_close_only
no_snapshot_finality
no_thesis_progress_claim
no_executable_or_empirical_validation
no_product_capability_claim
```

## Reader Standard

Intended reader:

```text
first-year macro/finance PhD student
```

Pass condition:

```text
the reader can learn the selected benchmark mechanism from the chapter itself
without keeping the primary paper open
```

## Required Same-Chapter Scaffolding

| scaffold | must appear in reader-facing chapter? | pass/fail |
| --- | --- | --- |
| recurring notation table | yes |  |
| mechanism map | yes |  |
| equation dependency map | yes |  |
| remaining compressed derivation/timing repairs | yes |  |
| source question-answer coverage table | yes |  |

Sidecar-only scaffolding is a failure.

## Source Question-Answer Coverage Rule

The reviewer should play the following game before passing the artifact:

```text
Ask any reasonable derivation question a math-strong first-year reader could
ask about an equation or transition displayed in the chapter. The chapter must
contain the answer at an exact reader-facing location. If answering requires
opening the primary paper, a sidecar, a source registry, or agent-private
context, the row blocks.
```

High-level mechanism summaries, review acceptance, and statements that a step
is "standard" do not answer local derivation questions. Copying the selected
source's mathematical sequence, notation, and derivation order with attribution
is expected for this stage. Copying source prose verbatim into final
reader-facing exposition remains forbidden except for short attributed
quotations.

## Preemptive Source-Math Derivation Package

Before the adversarial Q&A game runs, the close must create or cite a
source-math derivation package. The package is required because a friendly
question list can miss derivation gaps that are obvious only after walking the
source equation sequence row by row.

| required artifact | path or exact citation | pass/fail |
| --- | --- | --- |
| canonical equation sequence ledger |  |  |
| derivation obligation ledger |  |  |
| equation dependency graph |  |  |
| autonomous derivation question bank |  |  |
| same-chapter answerability map |  |  |
| unresolved obligation ledger with explicit non-claim labels |  |  |

The question bank must be generated from the equation sequence and derivation
obligation ledger, not from a human's most recent complaint or from the
authoring agent's confidence. Each nontrivial source equation or displayed
chapter equation must have at least one associated question asking how the
equation, transition, first-order condition, aggregation, pricing identity,
timing convention, or market-clearing relation is obtained. Every question
must resolve to one of:

```text
answered_in_chapter
patched_in_this_round
not_displayed_in_chapter
not_yet_answerable_in_chapter
```

Rows marked `not_yet_answerable_in_chapter` block a self-contained derivation
claim. The next action must be same-chapter expansion or a declared budget stop
with named blockers. Rows marked `not_displayed_in_chapter` may remain only
when the chapter does not rely on that source result.

## Textbook-Bridge Derivation Package

Before this close can claim first-year self-contained status for a math-strong
reader with little or no economics background, it must create or cite an
accepted textbook-bridge derivation package. The selected source sequence
remains primary. The bridge package fills only the outside macro/finance
toolkit that the selected source assumes.

| required artifact | path or exact citation | pass/fail |
| --- | --- | --- |
| assumed toolkit gap map |  |  |
| bridge source registry |  |  |
| bridge derivation module plan |  |  |
| bridge-to-source-equation map |  |  |
| autonomous bridge question bank |  |  |
| same-chapter bridge answerability map |  |  |
| execution note with honest verdict |  |  |
| bridge-specific rendered common-sense persona review |  |  |

Each bridge row must record:

```text
gap_id
source equation or transition that assumes the toolkit
bridge topic
recommended source family
chosen source or local course-note/corpus status
derivation module needed in chapter
status: answered_in_chapter / patched_in_this_round / not_yet_answerable / intentionally_excluded
non-padding verdict
```

The package fails if it replaces the selected source with generic textbook
prose, adds bridge material with no local source-equation need, hides bridge
answers in sidecars only, marks a source-family placeholder as a same-chapter
answer, or uses page count as evidence. Rows marked `not_yet_answerable` block
full first-year self-contained status. A package with source-family
placeholders may support only the narrower claim that a first textbook-bridge
layer was installed.

If the bridge package caused a TeX/PDF delta, the close must cite a
rendered-only common-sense persona review run after the rebuilt artifact
exists. Build evidence and rendered text extraction are necessary but not
sufficient. The close must distinguish:

```text
compiled_pdf_exists
rendered_text_exists
local_codex_persona_review
external_or_separate_agent_persona_review
```

A local Codex persona review is allowed only as a local common-sense verdict
and must be labeled as such. It must not be reported as a fresh external
Claude or independent multi-agent pass. If the persona review returns
`PASS_WITH_POLISH_LIMITATIONS`, the close must either select same-artifact
table/anchor/prose polish as the next action or explicitly state why the
limitations are nonfatal for the narrow bridge-layer claim.

## Adversarial Source-QA Dialogue Gate

This gate is mandatory before a self-contained close. It is not enough for the
authoring agent to fill a table itself.

| required field | value |
| --- | --- |
| rendered artifact used by questioner |  |
| questioner role/prompt path |  |
| answer-finder role/prompt path |  |
| question budget declared before execution |  |
| number of questions asked |  |
| required block families covered | household / SDF-Euler / recursive value / multiplier / bank / LSAP / direct holdings / yields / production / capital producer / pricing / policy / clearing / predecessor logic |
| BLOCK rows before repair |  |
| same-chapter expansion paths/line anchors |  |
| volume-growth ledger or exact-existing-answer justification |  |
| rebuild/rerender evidence |  |
| rerun transcript path |  |
| final verdict | PASS / BLOCK / BUDGET_STOP_WITH_NAMED_BLOCKERS |

Default dialogue loop:

```text
rendered artifact only
-> questioner asks natural derivation questions
-> answer finder cites exact chapter locations
-> missing/sidecar/source-paper/private-context answer = BLOCK
-> same-chapter source-led expansion
-> rebuild/rerender
-> rerun until PASS or budget stop
```

Volume guardrail:

```text
Each BLOCK should normally increase reader-facing TeX/PDF body material.
If no document growth occurs, the close record must cite the exact existing
answer location that truly resolves the BLOCK. Page count alone never passes,
but no growth after unanswered derivation questions blocks as
qa_block_without_reader_facing_expansion.
```

## First-Year Reader Questions

| question | answer in chapter | verdict |
| --- | --- | --- |
| What are the main objects and symbols? |  |  |
| What is the mechanism in one page? |  |  |
| Which equations feed the mechanism? |  |  |
| Where do bank spreads come from? |  |  |
| Why do LSAPs matter? |  |  |
| When can households undo LSAPs? |  |  |
| How do long yields connect to the model wedge? |  |  |
| How does the DSGE closure make this more than partial-equilibrium asset pricing? |  |  |

## Required Derivation Q&A Coverage

| derivation question | exact answer location in chapter | verdict |
| --- | --- | --- |
| How is the household Lagrangian or recursive optimization problem set up? |  |  |
| How are marginal utility, habit terms, and the budget multiplier related? |  |  |
| How is the labor FOC derived? |  |  |
| How is the safe-deposit Euler equation derived? |  |  |
| Where does the stochastic discount factor `\Lambda_{t,t+1}` come from? |  |  |
| How does the bank incentive constraint become a spread FOC? |  |  |
| How is adjusted leverage derived from the incentive constraint and bank FOCs? |  |  |
| What substitutions produce the LSAP purchase-effect inequality? |  |  |
| How are direct household security-demand equations derived from transaction costs? |  |  |
| How do the household-arbitrage limiting cases follow from `\kappa`? |  |  |
| How does the long-bond price expression map into a yield-to-maturity expression? |  |  |
| How does the capital-producer FOC generate the displayed `Q_t` equation? |  |  |
| How do production, pricing, policy, and clearing close the model around the QE channel? |  |  |
| How is the banker value written as linear marginal values `\nu^k,\nu^b,\eta`? |  |  |
| How does the survival/exit structure produce `\Omega_t`? |  |  |
| How does individual banker net worth aggregate into aggregate net worth? |  |  |
| How does the CES demand curve produce the Calvo reset-price FOC? |  |  |
| How does the CES price aggregator produce the price-index law? |  |  |
| Which source equations are not displayed or not yet answerable in this chapter? |  |  |

Any unanswered row is:

```text
source_question_answer_coverage_failed
```

## Failure Labels

Use when applicable:

```text
first_year_self_contained_close_missing
annotated_study_copy_accepted_but_not_self_contained
notation_table_sidecar_substituted_for_chapter_scaffold
mechanism_map_missing_from_reader_facing_chapter
equation_dependency_map_missing_from_reader_facing_chapter
remaining_compressed_derivations_hidden_after_dense_polish
source_question_answer_coverage_missing
source_question_answer_coverage_failed
local_derivation_question_unanswered_in_chapter
standard_step_claim_substituted_for_derivation_answer
source_math_derivation_package_missing
autonomous_question_bank_not_equation_derived
derivation_obligation_row_without_answer_status
not_yet_answerable_row_misreported_as_pass
adversarial_source_qa_dialogue_missing
source_qa_roles_collapsed_into_friendly_self_review
qa_block_without_reader_facing_expansion
source_qa_not_rerun_after_patch
page_count_substituted_for_answerability
textbook_bridge_derivation_package_missing
assumed_toolkit_gap_map_missing
bridge_source_registry_missing
bridge_module_sidecar_substituted_for_chapter_repair
generic_textbook_bridge_replaced_source_sequence
bridge_row_without_source_transition
textbook_source_family_misreported_as_same_chapter_answer
not_yet_answerable_bridge_row_misreported_as_pass
```

## Non-Claims

This artifact cannot certify:

```text
Snapshot finality
full thesis progress
executable validation
BGS empirical correctness
posterior or likelihood readiness
AI-PostDoc product capability
```
