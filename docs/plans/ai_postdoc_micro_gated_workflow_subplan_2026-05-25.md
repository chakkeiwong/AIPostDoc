# AI-PostDoc Micro-Gated Workflow Subplan

Date: 2026-05-25

## Rule

No next micro-step may run until the current micro-step passes its diagnostic or records a true
blocker. A large foundation package or thesis snapshot is invalid if it skips unresolved earlier
micro-steps.

## Micro-Steps

| step_id | step | output | diagnostic |
| --- | --- | --- | --- |
| MS00A | durable literature and foundation corpus | literature corpus directory plus `corpus_manifest.jsonl` | durable PDF/source or stable access/blocker records exist before source registry |
| MS00B | citation closure | `citation_graph.md` | bounded depth-0/depth-1/depth-2 citation closure with row-level skip/blocker reasons |
| MS00C | PI-style technical reading notes | `05_pi_reading_notes/*.md` | papers count as read only after primitives, equations, appendices, methods, claims, mappings, and code evidence are inspected |
| MS00C2 | historical predecessor lineage | `predecessor_lineage_matrix.md` | target-paper equation families map to borrowed predecessor papers, textbooks, and source locations before candidate search |
| MS00C3 | closest executable baseline selection | `closest_executable_baseline_ranking.md` plus baseline `.mod`/code witness or precise blocker | closest known canonical/executable model is selected before runtime debugging or target-specific candidates |
| MS00D | foundation candidate comparison | candidate comparison artifact | exactly one non-composite primary benchmark model is justified |
| MS00D2 | canonical model study-copy | `08_foundation_model/canonical_study_copy/` artifacts | selected primary benchmark notation, equation order, annotations, typo log, and code/no-run comparison exist before derivation |
| MS00E | derivation-based baseline model | `foundation_model.tex`, `foundation_derivation_notes.md`, `derivation_unit_ledger.md` | benchmark model is derived before project-specific extensions |
| MS00F | executable or no-run alignment | `foundation_to_code_alignment.md`, baseline code, or precise certificate | code-relevant model equations align to code or a precise no-code/no-run blocker |
| MS01 | source registry | `canonical_source_registry.md` | downstream of MS00; inspected technical locations, not paper titles |
| MS02 | code registry | `executable_code_registry.md` or precise certificate | code/source witness status is explicit and consistent with MS00F |
| MS03 | primary foundation choice | `selected_primary_foundation.md` | exactly one primary source/model; cannot bypass MS00D |
| MS04 | equation inventory | `source_equation_inventory.md` | source equations have stable IDs and locations; serious DSGE work normally targets 100-200 non-padding derivation units |
| MS05 | notation contract | `source_grounded_notation_contract.md` | symbols map to sources and roles |
| MS06 | derivation ledger | `derivation_obligation_ledger.md` | derivations are obligations, not prose claims; counted units require necessity and anti-padding verdict |
| MS06B | reader-understanding contract | `reader_understanding_contract.md` | required after a thin/unclear substrate block; plain-language mechanism and explanation gaps guide any delta rows |
| MS06C | explanatory derivation delta plan | `explanatory_derivation_delta_plan.md` | required before adding rows after a thin/unclear substrate block; proposed rows map to mechanisms, paragraphs, boundaries, and source basis |
| MS06D | MS04-MS06 explanatory delta expansion | updated `source_equation_inventory.md`, `source_grounded_notation_contract.md`, and `derivation_obligation_ledger.md` | new units improve explanatory sufficiency and carry source, necessity, anti-padding, and alignment fields |
| MS06E | explanatory derivation delta review | `explanatory_derivation_delta_review.md` | rejects row-count optics, method-row substitution, extension-row substitution, and any progress claim from substrate delta |
| MS06G | rerun foundation substrate block gate | updated `foundation_substrate_block_gate.md` | reruns the block gate after accepted explanatory delta review |
| MSX | controller-learning extraction | `experience_learning_record.md`, `controller_lesson_translation_gate.md`, `regression_fixture_delta.md`, optional patch/test contract, and `learning_verdict.md` | required when a local artifact attempt, failed review, surprising success, or repeated behavioral failure reveals a reusable AI-PostDoc process lesson |
| MSX-B | fixable plan blocker repair | `fixable_plan_blocker_repair_plan.md`, material Claude/colleague review when required, visible patch, focused checks, `fixable_plan_blocker_result.md`, and meeting docket when major/repeated | required when a plan, master-program row, close-record frontier, or review surface is stale/wrong/inconsistent but appears locally fixable |
| MS07 | model reconstruction | `model_reconstruction.md` | baseline mechanisms are reconstructed before extensions |
| MS08 | foundation exposition | `foundation_chapters.tex` | polished annotated reconstruction derived from study-copy/reconstruction; canonical order and notation preserved by default, audit metadata out of main prose, normal citations used |
| MS08C | source-math derivation package | `source_math_derivation_package/` with equation sequence, derivation obligation ledger, dependency graph, autonomous question bank, and answerability map | required before Chapter 1-style self-contained close; questions are generated from source equations and obligations, not from reader complaints |
| MS08C2 | textbook-bridge derivation package | `textbook_bridge_derivation_package/` with toolkit gap map, bridge source registry, module plan, bridge-to-GK2013 map, autonomous bridge question bank, answerability map, and execution note | required before a math/no-economics first-year self-contained close; GK2013 source sequence remains primary while textbook/predecessor modules fill assumed-toolkit derivations |
| MS08D | source-led learner-comprehension repair | `source_led_learner_comprehension_pass.md` plus same-chapter TeX/PDF delta | required after Chapter 1-style study-copy/source-derivation annotation; rendered chapter teaches the source benchmark without requiring the primary paper open |
| MS08E | source-led dense-closure polish | `source_led_dense_closure_polish.md` plus same-chapter TeX/PDF delta | required after MS08D accepts but remaining dense source-led closure sections are named; closure sections become learnable without project-extension drift |
| MS08F | first-year self-contained foundation close | `first_year_self_contained_foundation_close.md` plus same-chapter TeX/PDF delta | required after MS08C2/MS08D/MS08E for Chapter 1-style foundations; rendered chapter includes notation, mechanism, dependency, textbook/predecessor bridge modules, and remaining-compression repairs sufficient for a first-year macro/finance PhD reader |
| MS09 | extension map | `project_extension_map.md` | project claims map to foundation or gaps |
| MS10 | thesis synthesis | `thesis_snapshot_NN.tex` | reader-facing monograph improvement after Step 0 and foundation gates |
| MS10R | rendered common-sense review | rendered PDF/artifact plus isolated persona review bundle | required for any reader-facing rendered MS08/MS10/final artifact before audit/exposition acceptance can certify reader-facing progress |
| MS10P | persuasive proposal / reader pull review | proposal-class rendered artifact plus reader-pull persona review bundle | required for proposal-class front-door artifacts after MS10R and before implementation-spec scaling, approval probability, proposal/product acceptance, thesis-introduction claims, capability claims, or readiness claims |
| MS10P-R | same-artifact persuasive front-door repair | repaired same proposal PDF plus rerun reader-pull aggregation | required when MS10P blocks because the proposal is understandable/credible/prototype-worthy but not pull-strong; no new governance or second independent proposal may substitute |
| MS10P-E | proof exhibit repair | six-slot proof exhibit plus common-sense, reader-pull, and hostile guardian reviews | required when MS10P blocks because the first proof is described but not demonstrated; bounded proposal-pull repair only |
| MS10P-C | post-proposal first-slice build/review contract gate | fixture-bounded first-slice contract plan plus hostile review | required after proposal-class/proof-exhibit PASS and before direct implementation, implementation-spec scaling, approval probability, acceptance, readiness, capability, thesis/BGS/Snapshot/monograph claims, or product-build expansion |
| MS10P-C2 | supervised code-delta audit trial | one bounded code delta, validator/audit contract, negative-control fixtures, focused tests, common-sense builder review, and close record | allowed only after first-slice/builder-note evidence names a concrete next code frontier; the code delta must strengthen auditability without claiming product capability or implementation readiness |
| MS10P-C5 | post-Trial-B next-frontier selector | selector record choosing exactly one lane: `MS08E_CHAPTER1_DENSE_CLOSURE_POLISH` or `TRIAL_C_ADOPTION_CASE_DOSSIER_SLICE` | required after Trial B before starting either MS08E or Trial C; default recommendation is Trial C/adoption-case dossier because it tests human-facing product/proposal usefulness rather than another internal research-control artifact |
| MS10P-C6 | supervised PI-facing Workbench pilot gate | dedicated plan for one active research artifact, exact PI decision, supervision-loss metric, Workbench outputs, review, stop condition, and non-claims | required after Trial C before executing the PI-facing pilot; Trial C authorizes only this bounded planning frontier, not builder/funder adoption, funding readiness, product capability, or implementation readiness |
| MS10P-C7 | supervised PI-facing Workbench pilot close | same-artifact restart-boundary patch, weak/repaired artifact reads, decision contract, `record.md`, `restart.json`, checklist validation, local/fresh review, close record, and ledger update | required after pilot execution before either BGS annotation execution or proposal integration; authorizes only PI approve/reject of the exact allowed source-forensic restart, not runtime/model/proposal/funding/product claims |
| MS10P-D | bounded proposal draft-read loop | one revised rendered proposal draft plus isolated five-persona common-sense aggregation | allowed after bounded proposal-proof or first-slice evidence; exactly one draft per authorized round, then same-draft repair if blocked or proposal reader-pull review if passed |
| MS10P-G | panel Russian-doll proposal architecture | layered panel proposal architecture with outer shell, persuasive case, technical plan, evidence dossier, and due-diligence appendices | required when the target is funding-panel, working-group, institutional, or serious due-diligence review; rejects pitch-deck compression and internal scaffold residue |
| MS10P-F | full reader-facing proposal | one full rendered proposal PDF plus isolated common-sense aggregation | required after a proposal slice/proof exhibit passes common-sense repair when the next goal is a human reader decision; sidecars cannot substitute for the proposal |
| MS10P-V | current rendered proposal reread after material edit | rebuilt current proposal PDF/PDF-derived text plus bounded reread verdict | required when a proposal artifact is materially edited after a common-sense or reader-pull pass and before relying on the prior pass for MS10P-C or any downstream transition |
| MSX-R | governance-to-reader-output pressure gate | rendered reader-facing artifact batch plan plus fresh common-sense review plan, or precise blocker | required after accepted governance/controller patches meant to improve human-facing artifacts; PDF/page/review/gate/artifact counts are non-progress metrics |
| MSX-I | lesson-to-controller installation gate | lesson classification, installation status, target surfaces, regression fixture decision, and next-frontier verdict | required after any failed review/close record/user correction reveals a reusable controller lesson and before local artifact repair or execution of a close-record local frontier |
| MSGR | installed-gate live regression | motivating fixture, gate prompt/input, output, aggregation verdict, and next-frontier record | required after any new or repaired controller gate before downstream work relies on that gate |
| MSGR-R | failed-live-regression repair | failed regression record, selected repair target, calibrated rerun, and resolution verdict | required when MSGR blocks because a motivating negative-control failure was not reproduced |
| MS11 | final review | review bundle | common-sense rendered-artifact, proposal reader-pull when applicable, audit, exposition, and Step 0 literature/foundation reviews all pass |

## Foundation Substrate Block

`MS00C2 historical predecessor lineage` and `MS00C3 closest executable baseline selection` are
mandatory for paper-replication, DSGE/model-reconstruction, and research-salvage lanes. They encode
the academic reconstruction rule:

```text
historical predecessor forensics
-> closest executable/source baseline
-> controlled project-paper deltas
-> candidate worlds only where predecessor mapping breaks
```

The predecessor lineage artifact must map each target-paper equation family, mechanism, timing
choice, and solution-method layer to the closest inspected predecessor paper, textbook derivation,
or code witness. The executable baseline artifact must rank available `.mod` files, author code,
official examples, and no-run/no-code blockers by macro backbone closeness, mechanism closeness,
executable availability, source derivation quality, and delta distance to the target paper.

These steps fail if the agent begins target-paper candidate search, parser/runtime debugging,
solver-stack installation, pydsge/Dynare runtime work, or long likelihood/posterior work before a
predecessor-derived baseline and delta contract exist. Target-paper code may be inspected as an
audit witness, but it must not become the conceptual baseline unless the lineage and baseline
ranking justify that choice.

Failure labels:

```text
historical_forensic_predecessor_gate_missing
closest_executable_baseline_missing
candidate_search_before_predecessor_lineage
runtime_debugging_before_candidate_model
target_code_misused_as_conceptual_baseline
predecessor_derivation_skipped_before_project_deltas
```

`MS00D2 canonical model study-copy` is the learner-first bridge between primary benchmark choice
and derivation. It must create:

```text
08_foundation_model/canonical_study_copy/
  canonical_equation_sequence.md
  canonical_notation_map.md
  annotated_source_equations.md
  typo_and_inconsistency_log.md
  canonical_to_code_alignment.md or precise_no_code_no_run_certificate.md
  learner_reconstruction_notes.md
```

The step passes only when the selected primary source/model has been reconstructed in canonical
notation and source equation order, with annotations for primitives, assumptions, timing, equation
roles, compressed derivations, appendix dependencies, suspected typos/inconsistencies, and
`.mod`/code comparison when relevant. It fails if the agent reinvents the foundation without
canonical reconstruction, copies equations without explanation, skips code/no-run comparison, uses
study-copy artifacts as final prose, or copies source prose verbatim into final exposition.

`MS08 foundation exposition` must consume the accepted study-copy and reconstruction rather than
starting a fresh synthetic chapter. The main chapter should be a polished annotated reconstruction:
canonical notation and equation order remain the default; study-copy annotations become readable
explanatory prose; source typos or inconsistencies are mentioned only where they help the reader;
and raw audit IDs, source tables, typo logs, and code-alignment rows stay in sidecars, appendices,
or comments rather than the main prose. If MS08 discards the study-copy structure without a
reader-facing reason, it blocks as `foundation_exposition_detached_from_study_copy`.

`MS08C source-math derivation package` is the preemptive derivation-accounting gate for
Chapter 1-style foundations. It must run before MS08D/MS08F can certify self-contained
answerability. The package must include:

```text
source_math_derivation_package/
  canonical_equation_sequence_coverage.md
  derivation_obligation_ledger.md
  equation_dependency_graph.md
  autonomous_derivation_question_bank.md
  same_chapter_answerability_map.md
```

The autonomous question bank must be generated from the source equation sequence and derivation
obligation ledger. It is not enough to ask questions inspired by the latest human complaint. Every
displayed source equation, first-order condition, aggregation step, pricing identity, timing
convention, and closure relation must receive an answer status:

```text
answered_in_chapter
patched_in_this_round
not_displayed_in_chapter
not_yet_answerable_in_chapter
```

`not_yet_answerable_in_chapter` rows block a self-contained derivation claim and force either
same-chapter source-led expansion or a named budget stop. `not_displayed_in_chapter` rows are
allowed only when the chapter does not rely on that source result. The package fails if it creates
sidecar ledgers without same-chapter repair for blocking rows, if it treats page count as a pass
criterion, or if it marks an obligation answered by pointing to the primary paper, a private note,
or a high-level mechanism summary.

`MS08C2 textbook-bridge derivation package` runs after the source-math package and before a
first-year self-contained close for any Chapter 1-style foundation whose target reader is
math-strong but may lack the standard economics toolkit. GK2013 and similar source papers are
written for macro/monetary researchers; they often assume household SDF/Euler algebra, recursive
value notation, multiplier interpretation, CES/Calvo pricing, Tobin-Q adjustment-cost logic,
financial-accelerator predecessors, consol/yield pricing, and New Keynesian closure. MS08C2 must
make those assumptions explicit and repair the chapter only where the source sequence uses them.
It must create:

```text
textbook_bridge_derivation_package/
  assumed_toolkit_gap_map.md
  bridge_source_registry.md
  bridge_derivation_module_plan.md
  bridge_to_gk2013_equation_map.md
  autonomous_bridge_question_bank.md
  same_chapter_bridge_answerability_map.md
  execution_note_YYYY_MM_DD.md
  rendered_common_sense_persona_review.md or pointer to MS10R review bundle
```

Each row must record the `gap_id`, the GK2013 equation or transition that assumes the toolkit, the
bridge topic, recommended source family, chosen source or local corpus status, derivation module
needed in the chapter, answerability status, and non-padding verdict. Status values are:

```text
answered_in_chapter
patched_in_this_round
not_yet_answerable
intentionally_excluded
```

The gate fails if it substitutes a generic textbook chapter for the selected source, moves into BGS
extensions before the benchmark is learnable, adds row-count or page-count padding, or marks a
bridge answered by citing only a source family without a same-chapter answer. A package with
source-family placeholders can support the narrow claim that a first textbook-bridge layer was
installed; it cannot certify full first-year self-contained status. `not_yet_answerable` rows must
remain blockers in the close record.

MS08C2 completion requires a rendered-artifact common-sense read after the rebuilt PDF or rendered
text exists. The bridge execution order is:

```text
skeptical plan/default audit
-> bridge package rows
-> same-chapter TeX repair
-> rebuild PDF and regenerate PDF-derived text
-> rendered-only MS10R persona review for the bridge layer
-> verdict-driven next action
```

The rendered-only review must use educated outsider, technical colleague, skeptical panel reviewer,
builder/implementer when applicable, and hostile common-sense reviewer lenses. The record must say
whether the persona review was local Codex simulation, external Claude, or separate-agent review.
Build evidence is not review evidence:

```text
compiled_pdf_exists != common_sense_review_passed
rendered_text_exists != persona_review_passed
sidecar_answerability_map != rendered_reader_understanding
```

If the review verdict is `PASS_WITH_POLISH_LIMITATIONS`, those limitations become the next-action
selector: same-artifact table/anchor/prose polish if they affect reader understanding, or a recorded
narrow-claim acceptance if they are nonfatal. If any persona gives a fatal mismatch or the same
confusion appears across two or more personas, the next action is same-artifact reader-facing repair
and rerender, not final close. MS08C2 blocks as:

```text
ms08c2_reported_complete_without_ms10r
compiled_pdf_substituted_for_rendered_persona_review
bridge_sidecars_substituted_for_common_sense_read
local_persona_review_misreported_as_external_review
persona_polish_limitations_ignored_in_next_action
```

For an `MS08` Chapter 1 self-contained derivation pass, "self-contained" means source-derivation
annotation, not an independent derivation replacing the paper. The micro-step must preserve the
primary source's derivation path, notation, and equation order; copy the mathematical sequence with
attribution; and add reader-facing unpacking of compressed source transitions such as hidden FOCs,
substitutions, timing arguments, limiting cases, and source ambiguities. Any algebra not present in
the source must be labeled as a source-compressed or source-omitted fill-in. The pass fails if it
uses a scratch textbook derivation when the primary source already supplies the derivation path.

`MS08D source-led learner-comprehension repair` is the missing human-learner bridge between an
accepted annotated study-copy and a usable Chapter 1. It must run for Chapter 1-style foundation
chapters before `MS09`, `MS10R`, audit-grounding acceptance, final scholarly-exposition acceptance,
Snapshot authorization, or broader thesis synthesis. The step must:

1. inspect the rendered chapter and the selected primary source side by side;
2. list the remaining points where a junior macro-finance reader would still need the source open;
3. choose only source-controlled repairs: compressed FOC fill-ins, substitutions, timing notes,
   limiting cases, source ambiguity/typo notes, or local algebra that follows the source;
4. run a source question-answer coverage game: for each reasonable first-year derivation question
   about displayed equations or source transitions, record the exact chapter location where the
   answer can be found;
5. run the adversarial source-QA dialogue gate with separate questioner and answer-finder roles,
   rendered chapter/PDF text only, and at least the default question budget unless a tighter budget
   is declared before execution;
6. patch the same chapter at every named opaque location or unanswered/BLOCK row;
7. require reader-facing TeX growth for each blocked derivation question unless the repair cites an
   exact pre-existing answer location;
8. rebuild or rerender the chapter/PDF when a build path exists;
9. rerun the Q&A dialogue until no required BLOCK remains or a named budget stop records the
   remaining blockers;
10. run `source_led_learner_comprehension_review` or record a bounded review-unavailable state.

`MS08D` is not a memo-only gate. It fails if it creates a confusion map without TeX/PDF delta,
uses source registries or row-count expansion as the repair, shifts into BGS/project extensions
before the benchmark is learnable, copies source prose verbatim, or replaces source-led learning
with generic textbook derivation. It also fails if a natural derivation question, such as how a
household FOC, Euler equation, bank spread FOC, adjusted-leverage equation, LSAP substitution,
direct-holding demand equation, or yield mapping is derived, has no answer in the chapter itself.
The answer may be source-compressed or source-omitted local algebra, but it must be reader-facing
and must cite or follow the selected source's mathematical sequence.
It also fails if Q&A coverage is self-certified without the adversarial
questioner/finder loop, if a BLOCK is closed without same-chapter expansion or
exact-existing-answer evidence, or if the artifact stops growing after
unanswered derivation questions without a named stop condition.

`MS08E source-led dense-closure polish` runs only after `MS08D` accepts and a close record or
review names remaining dense source-controlled closure sections. It must not reopen the whole
chapter or invent a new model. The step must:

1. list the remaining dense closure sections and their source locations;
2. explain why each section matters for learning the selected benchmark;
3. patch the same chapter with source-controlled explanation, small displayed algebra, timing
   notes, or mechanism summaries;
4. preserve the primary source's order and notation;
5. rebuild or rerender the chapter/PDF when a build path exists;
6. run `source_led_dense_closure_polish_review` or record a bounded review-unavailable state.

`MS08E` fails if it is review-only, repeats MS08D without targeting the named dense closure
sections, adds equation padding, copies source prose verbatim, moves into project-specific
extensions, starts executable or empirical work, or claims thesis/Snapshot/product progress.

`MS08F first-year self-contained foundation close` runs after the textbook-bridge package,
source-led learner repairs, and closure repairs for Chapter 1-style foundations. It asks whether a
first-year macro/finance PhD reader can learn the selected benchmark from the chapter itself without
keeping the primary paper, textbooks, predecessor papers, or sidecars open. It must not reopen the
whole thesis or broaden into project-specific extensions. The step must:

1. inspect the rendered chapter as a low-context first-year reader;
2. add same-chapter reader scaffolding: notation table, mechanism map, and equation dependency map;
3. patch any remaining compressed derivation or timing gaps that still block the first-year reader;
4. include a filled source and textbook-bridge question-answer coverage table with exact answer locations for
   reasonable first-year derivation questions;
5. include the adversarial source-QA and bridge-QA dialogue transcript with BLOCK/PATCH/RERUN outcomes;
6. include a volume-growth ledger or exact-existing-answer justification for each blocked row;
7. keep scaffolding reader-facing, not raw audit metadata or sidecar-only tables;
8. rebuild or rerender the chapter/PDF when a build path exists;
9. run `first_year_self_contained_foundation_close_review` or record a bounded review-unavailable
   state.

`MS08F` fails if it is review-only, adds only sidecar tables, treats an annotated study copy as
self-contained without reader scaffolding, adds equation padding, copies source prose verbatim,
uses BGS/project extensions as the answer to selected-benchmark opacity, starts executable or
empirical work, or claims thesis/Snapshot/product progress. It also fails if the coverage table
contains unanswered rows or rows whose answers require opening the primary source, sidecars, or
agent-private context. A high-level mechanism map is not an answer to a local derivation question.
MS08F also fails if the source-QA dialogue was not rerun after repairs, if
questioner and answer finder collapsed into a single friendly self-review, or
if a blocked derivation question was marked fixed without same-chapter
expansion or exact pre-existing answer evidence. Page count cannot pass the
gate, but absent document growth after real unanswered questions is a
failure signal.

After `MS00F`, `MS01 source registry` is the next exact micro-step, but it is not a
progress-bearing stage by itself. `MS01` through `MS06` form an indivisible foundation substrate
block:

```text
MS01 source registry
-> MS02 code registry or precise no-code/no-run certificate
-> MS03 selected primary foundation
-> MS04 source equation inventory
-> MS05 source-grounded notation contract
-> MS06 derivation obligation ledger
-> foundation_substrate_block_gate
```

Local `PASS` verdicts for `MS01`, `MS02`, or `MS03` mean only that the next substrate prerequisite
may run. They must not be reported as literature, foundation, benchmark, thesis, or product
progress. The first progress-bearing foundation-substrate status is:

```text
FULL_FOUNDATION_SUBSTRATE_ACCEPTED
```

and it is available only after `MS01`-`MS06` and the substrate block gate pass. If Step 0 selected a
benchmark path but `MS04`-`MS06` remain incomplete, the correct status is:

```text
STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY
```

For serious DSGE foundation work, `MS04` and `MS06` carry the normal 100-200 displayed
source-grounded equation/derivation-unit target. If the accepted source corpus cannot support that
target, the substrate block gate must record a precise bounded insufficiency certificate and deny
full foundation readiness. It must not silently lower the target or treat a thin Step 0 ledger as
complete.

If `foundation_substrate_block_gate` blocks as
`benchmark_model_too_thin_for_downstream_work`, or blocks because the substrate is thin, unclear,
padding-prone, or not explanatory enough, the next micro-steps are `MS06B` through `MS06G`, not raw
MS04-MS06 row expansion:

```text
MS06B reader_understanding_contract
-> MS06C explanatory_derivation_delta_plan
-> MS06D MS04-MS06 explanatory delta expansion
-> MS06E explanatory_derivation_delta_review
-> MS06G rerun foundation_substrate_block_gate
```

No new source-equation, notation, or derivation-obligation rows may be added after a thin-substrate
block until `MS06B` and `MS06C` exist and pass their local diagnostic. `MS06B` and `MS06C` are
non-authoritative steering artifacts; they cannot certify literature, foundation, benchmark,
thesis, Snapshot, executable, readiness, product-capability, or prose progress.

The reader-understanding contract must include the plain-language benchmark mechanism, reader
prerequisites, essential equation families, current opacity map, future explanation paragraph map,
extension boundary, educated-outsider two-minute question, row-count risk, veto criterion, and
non-claim boundary. The explanatory derivation delta plan must include starting substrate state,
target explanation gap, proposed source-equation families, not-padding justification, source and
appendix basis, extension boundary, expected MS04/MS05/MS06 delta, and stop condition.

`MS06E` must reject unless each new unit maps to a future explanation paragraph, mechanism,
extension boundary, or code/no-run alignment; the plain-language benchmark mechanism is clearer
after the delta; the added units are source-grounded and non-padding; method rows and BGS extension
rows do not replace the primary benchmark mechanism; and accepted delta rows remain substrate only.

## Required Micro-Step Contract

Each step must fill `docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md` with:

- product-level objective served;
- input artifacts;
- output artifact;
- intended reader/user;
- diagnostic review target;
- fake-progress modes;
- pass criteria;
- fail criteria;
- repair action;
- repeated failure count;
- proceed/stop verdict.

For `MSX`, the contract must additionally name the triggering experience, common-sense
observation, agent-behavior cause, target controller surface, regression fixture delta, non-claims,
and whether the learning verdict changes process code, validates current process code, or declines
change with evidence.

## Controller-Learning Extraction Micro-Step

`MSX controller-learning extraction` is a reusable micro-step for learning from local experience
without mistaking the local artifact for AI-PostDoc progress.

Triggers:

- a local artifact succeeds or fails in a surprising way;
- a reader-facing artifact fails common-sense review;
- a side artifact or humorous retrospective explains the product better than the formal artifact;
- a review detects governance compliance without reader comprehension;
- a BGS repair or benchmark micro-step reveals a new controller lesson;
- a plan, master-program row, close-record frontier, or review surface is stale, wrong, missing, or
  internally inconsistent;
- the same behavioral failure occurs twice.

`MSX` must fill the Controller-Learning Translation Gate:

| row | pass condition |
| --- | --- |
| local experience | concrete attempt, failure, review, or surprising success named |
| common-sense observation | what a fresh or ordinary reader/user could or could not understand |
| agent-behavior cause | planning, prompting, review, substrate, or execution behavior that produced the outcome |
| reusable controller lesson | lesson generalizes beyond the local case |
| target controller surface | master program, subplan, template, skill, review prompt, or regression fixture named |
| anti-overfit check | explains why the lesson is not just local BGS/design taste |
| regression fixture | fixture delta that would catch recurrence, or precise fixture-not-needed reason |
| test vehicle | smallest future artifact or benchmark needed to test the lesson, if any |
| non-claims | states what the lesson does not certify |
| next frontier | patch plan, execution patch, test artifact, validated no-change verdict, or stop certificate |

Valid `MSX` learning verdicts:

```text
PATCH_PROCESS_CODE
VALIDATE_EXISTING_PROCESS_CODE
DECLINE_PROCESS_CODE_CHANGE_WITH_EVIDENCE
BLOCKED_PENDING_CONTROLLER_LEARNING_REPAIR
```

`VALIDATE_EXISTING_PROCESS_CODE` and `DECLINE_PROCESS_CODE_CHANGE_WITH_EVIDENCE` are allowed only
when the record explains why no controller surface should change and identifies a regression
fixture or an explicit fixture-not-needed reason. A summary of what happened is not enough.

Failure labels:

```text
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
learning_record_ceremonial_summary_only
common_sense_success_substituted_for_controller_learning
persuasive_proposal_reader_pull_gate_missing
comprehension_floor_passed_persuasion_gate_missing
proposal_artifact_understandable_but_not_persuasive
common_sense_pass_substituted_for_reader_pull
implementation_spec_rush_before_persuasive_front_door
dry_safety_substituted_for_honest_selling
compliance_theater_substituted_for_proposal_pull
persuasion_confused_with_hype
proposal_reader_desire_missing
backstage_artifact_forced_to_sell
```

`MSX` is non-authoritative for product, thesis, BGS, implementation, production, proposal,
Snapshot, or monograph progress. It authorizes only controller learning: a process-code patch,
validated no-change record, regression fixture, or bounded test artifact.

## Fixable Plan Blocker Repair Micro-Step

`MSX-B fixable plan blocker repair` is the narrow routine for stale or wrong plan surfaces that can
be repaired locally without crossing a human decision boundary.

Use it when:

- the master program points at a step that accepted close records show is already completed;
- a reset memo, close record, and master plan disagree about the next frontier;
- a review prompt or approval surface certifies the wrong target class;
- a required stop condition, non-claim, or review boundary is missing from the live plan;
- the same plan-navigation failure recurs.

Do not use it when the remaining choice affects scientific correctness, cost, privacy,
irreversible state, publication/project direction, or an explicit PI/human judgment. Those cases
are `not_fixable_locally` and require a true-blocker report or user/PI direction.

Severity classes:

| severity | local handling |
| --- | --- |
| `minor_fixable` | compact blocker plan; visible patch; focused checks; blocker result; Claude review optional |
| `material_fixable` | blocker plan; Claude/colleague review when available; visible patch; focused checks; blocker result |
| `major_or_repeated` | blocker plan; Claude/colleague review; visible patch; focused checks; blocker result; meeting-escalation docket row |
| `not_fixable_locally` | stop with true blocker or ask for direction |

Required artifacts:

```text
fixable_plan_blocker_repair_plan.md
fixable_plan_blocker_result.md
fixable_plan_blocker_meeting_docket.md, when major_or_repeated
```

Claude/colleague review rule:

```text
Review is required for material, major/repeated, or reusable-controller repairs. Stop after five
Claude review rounds for the same blocker. If unresolved after five rounds, write a true-blocker
result and meeting-docket row.
```

Required focused checks:

| check | pass condition |
| --- | --- |
| live evidence | accepted upstream artifact or close record proving the plan was stale/wrong is named |
| severity | one severity class is selected with rationale |
| local-fix boundary | no human decision boundary is crossed |
| visible patch | exact patched files and labels are named |
| review handling | required review is run or review-unavailable certificate is written |
| focused rerun | targeted grep/test/build/check proves the repaired navigation or rule is visible |
| result | blocker result names remaining risks and next frontier |
| meeting escalation | required only for `major_or_repeated`, or waived with reason |

Failure labels:

```text
fixable_plan_blocker_routine_missing
stale_plan_pointer_executed_without_repair_plan
material_plan_blocker_repaired_without_review
fixable_blocker_severity_missing
focused_checks_missing_after_plan_repair
same_blocker_exceeded_five_review_rounds_without_stop
major_repeated_blocker_missing_meeting_docket
fixable_blocker_used_to_cross_human_decision_boundary
```

## Repeated Failure Escalation

If a step fails once, repair the artifact. If the same behavioral failure fails twice, stop local
artifact patching and file:

```text
skill_controller_failure
```

Then patch the controller, skill, or template before the step may rerun.

## Step 0 Blocking Labels

Use these labels as hard blockers, not advisory notes:

```text
paper_repository_missing
citation_closure_missing
paper_reading_not_technical
literature_control_without_literature_review
equation_count_padding_without_derivation_value
foundation_model_not_derived
source_registry_substituted_for_literature_review
benchmark_model_too_thin_for_downstream_work
canonical_model_study_copy_missing
reinvented_foundation_without_canonical_reconstruction
canonical_notation_not_borrowed_without_reason
source_equation_sequence_not_followed_without_reason
canonical_equations_copied_without_annotations
typo_inconsistency_log_missing
canonical_to_code_alignment_missing
study_copy_substituted_for_final_exposition
final_prose_copies_source_verbatim
foundation_exposition_detached_from_study_copy
annotated_reconstruction_not_transformed_into_reader_prose
canonical_order_abandoned_in_chapter_without_reason
source_registry_completed_without_foundation_substrate
step0_acceptance_overclaimed_as_full_foundation_readiness
foundation_prose_before_ms01_ms06_substrate
literature_review_before_foundation_substrate
ms01_local_pass_misreported_as_progress
reader_understanding_contract_missing
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
equation_delta_without_reader_understanding_contract
mechanical_row_count_expansion
audit_substrate_expanded_without_explanatory_payoff
method_rows_substituted_for_primary_mechanism
extension_rows_substituted_for_primary_foundation
reader_understanding_contract_private_vocabulary_only
source_led_learner_comprehension_pass_missing
chapter_still_requires_primary_source_open
learner_confusion_map_without_tex_repair
source_derivation_annotation_stopped_before_reader_learning
generic_derivation_substituted_for_source_led_learning
controller_learning_translation_gate_missing
local_artifact_substituted_for_controller_learning
lesson_overfit_to_local_case
controller_surface_not_named
regression_fixture_missing_for_controller_lesson
learning_verdict_missing
learning_record_ceremonial_summary_only
common_sense_success_substituted_for_controller_learning
```

If MS00A-MS00F have not passed, MS01 and later artifacts may be drafted only as non-authoritative
planning scaffolds. They cannot certify literature, foundation, benchmark, thesis, or product
progress.

If MS00A-MS00F have passed but MS01-MS06 have not all passed, MS01-MS06 artifacts remain local
substrate prerequisites only. They cannot certify literature, foundation, benchmark, thesis, or
product progress until the foundation substrate block gate passes.

Every `MS01`, `MS02`, and `MS03` micro-step contract and review close record must fill:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

If any of these fields is absent or contradicts the substrate block rule, the micro-step review must
return `ms01_local_pass_misreported_as_progress` or the analogous local-prerequisite overclaim
failure.

## Review Automation Inside Micro-Steps

If a micro-step contract specifies a Claude review target, exact command/model, maximum rounds,
files to inspect, and stop conditions, the review loop is automatic. Do not pause to ask the PI
whether to run Claude. Run the review, patch valid rejections, rerun invalid/no-verdict outputs,
and stop only when the review budget is exhausted or a true blocker fires.

For the BGS Snapshot 08 benchmark lane, the automatic execution plan adds a fully specified BGS
micro-step review loop contract with target-class mapping, artifacts to inspect, five-round
budget, rejection handling, invalid/no-verdict handling, stop certificates, and automatic
continuation after each passed micro-step. A passed micro-step starts the next safe micro-step
automatically; a failed micro-step with a known repair does not justify stopping while review
budget remains.

## Reader-Facing Boundary

Audit metadata belongs in sidecars, tables, comments, or appendices. A main chapter that displays
raw `source_id`, `source_equation_id`, `notation_id`, `derivation_obligation_id`, or
`code_alignment_id` blocks fails MS08/MS10 unless the artifact is explicitly an audit appendix.

## Common-Sense Rendered-Artifact Micro-Step

Whenever a micro-step produces a reader-facing rendered artifact, the next safe frontier before
governance compliance, technical traceability, approval probability, or acceptance is:

```text
MS10R common_sense_rendered_artifact_review
```

Skipping `MS10R` is not a scheduling choice. It invalidates any later reader-facing rendered
artifact acceptance claim as:

```text
common_sense_rendered_artifact_review_missing
```

The micro-step contract must include:

- rendered artifact path: PDF, screenshots, or PDF-derived text;
- fresh-agent isolation protocol path;
- persona prompt paths for educated outsider, technical colleague, skeptical panel reviewer,
  builder/implementer when applicable, and hostile common-sense reviewer;
- retell, page-proportion, decision, first-action, memory, confusion, no-rescue, disagreement, and
  veto test rows;
- aggregation verdict;
- failure labels and same-artifact repair action.

If the rendered artifact is missing, source TeX is supplied instead of the rendered artifact, or
governance context leaks into persona prompts, the micro-step blocks as:

```text
rendered_artifact_not_supplied
fresh_agent_isolation_violated
source_or_governance_context_leaked_to_persona
```

If the same confusion appears in two or more personas, the next action is same-artifact reader-facing
repair, not audit-grounding review or final acceptance.

## Persuasive Proposal / Reader Pull Micro-Step

Whenever a micro-step produces a proposal-class front-door artifact, and `MS10R` passes, the next
safe frontier before implementation-spec scaling, approval probability, proposal/product
acceptance, thesis-introduction claims, product-capability claims, implementation readiness, or
production readiness is:

```text
MS10P persuasive_proposal_reader_pull_review
```

Proposal-class front-door artifacts include product proposals, panel-facing design documents,
thesis introductions, research pitches, benchmark proposals, product-opening sections, and other
artifacts whose job is to win a reader decision.

Backstage artifacts are exempt:

```text
audit appendices
raw trace ledgers
schema references
narrow implementation specs
deterministic fixture ledgers
```

Backstage artifacts must be clear and useful, but the sales surface belongs in the front-door
proposal. An implementation spec may proceed only after `MS10P` passes for the applicable
front-door proposal, or after the micro-step contract records that the artifact is explicitly
backstage and not being used as proposal evidence.

Skipping `MS10P` for a proposal-class artifact blocks as:

```text
persuasive_proposal_reader_pull_gate_missing
comprehension_floor_passed_persuasion_gate_missing
```

The micro-step contract must include:

- artifact-class declaration: proposal-class front door or backstage support;
- common-sense gate path and verdict;
- rendered artifact path;
- evidence-ladder classification: proposal proof, prototype proof, or product-capability proof;
- reader-pull persona prompt paths;
- row results for what is being sold, why care, why now, why this product, pain removed, first
  concrete proof, keep-reading desire, fund/build/review desire, reader-pull sentence,
  compliance-theater veto, hype veto, and desire-to-build link;
- aggregation verdict;
- failure labels and same-artifact proposal repair action.

Evidence-ladder rule:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

A proposal may block for lacking a concrete proof plan, but not merely because no live prototype
trace exists. If a reviewer requires live implementation evidence for a proposal-class artifact,
record:

```text
reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
proposal_gate_confused_with_prototype_gate
live_trace_required_for_proposal_class_pass
```

If a proposal-class proof plan is accepted as product capability or implementation readiness,
record:

```text
proposal_proof_plan_accepted_as_product_capability
```

If the proposal is understandable but unpersuasive, the next action is same-artifact persuasive
front-door repair, not implementation-spec scaling or approval-probability estimation.

The same-artifact persuasive front-door repair micro-step is:

```text
MS10P-R same_artifact_persuasive_front_door_repair
```

`MS10P-R` runs when proposal proof or a first-build plan is already inspectable enough for proposal
class, but fresh reader-pull reviewers choose `maybe_later`, `only_with_extra_context`, concept
slogan instead of pull, or no felt cost of inaction. It must patch the same rendered proposal so
the opening/ask create action pressure without hype. It must not route to more governance,
approval probability, implementation spec, appendix, or a second independent proposal.

Required `MS10P-R` contract fields:

- triggering reader-pull aggregation path and failure labels;
- same proposal source/PDF paths to be repaired;
- Phase -1 narrative prototype, humorous retrospective, or reader note that explains the product
  better than the formal proposal, with exact section/scene/lesson cited when available;
- named persuasion blockers: cost of inaction, why-now urgency, reader desire, repeatable pitch,
  compliance theater, or first-build connection;
- same-artifact repair plan;
- render command and PDF-derived text command;
- rerun reader-pull persona prompt paths;
- aggregation verdict and exact next frontier.

If `MS10P-R` passes, the next frontier is the post-proposal first-slice contract gate. If it blocks,
the next frontier is another same-artifact persuasion repair or a precise blocker. It does not
certify product acceptance, proposal acceptance, product capability, implementation readiness,
production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph
completion.

If a relevant Phase -1 narrative prototype or retrospective exists and the repair does not consume
its motivating story, block as:

```text
phase_minus_one_motivation_not_consumed_by_proposal_repair
checkbox_opera_lesson_missing_from_proposal_repair
formal_proposal_less_motivating_than_retrospective
```

If the reader-pull block reveals a reusable controller lesson that is not already installed, the
same-artifact repair rule is subordinated to:

```text
MSX-I lesson_to_controller_installation_gate
```

Example:

```text
first_proof_described_but_not_demonstrated
```

For builder/funder proposal-class artifacts, a described first proof may be insufficient for reader
pull. If the blocker implies a reusable controller rule such as requiring an artifact-level proof
exhibit, do not create the exhibit until `MSX-I` decides whether the rule is installed, should be
patched, or is local-only with evidence.

### MS10P-E Proof Exhibit Repair

After `MSX-I`/`MSX-C` have installed or authorized this reusable repair class, and `MS10P` blocks
with:

```text
first_proof_described_but_not_demonstrated
```

or an equivalent builder/funder proof blocker, the next micro-step is:

```text
MS10P-E proof_exhibit_repair
```

The `MS10P-E` contract must include:

- trigger path and `MS10P` blocker;
- rendered or reader-facing artifact path;
- exactly six exhibit slots: Objective Contract, failing proposal excerpt, BLOCK output, repaired
  excerpt, PASS output, and saved-next-step resume example;
- declaration that BLOCK/PASS outputs inside the exhibit are bounded demonstration fixtures, not
  external product or readiness evidence;
- common-sense rendered-artifact review path and verdict;
- calibrated reader-pull review path and verdict;
- hostile anti-hype/common-sense guardian review path and verdict;
- fail-closed aggregation verdict;
- non-claims.

`MS10P-E` may repair proposal pull only. It must not expand into implementation-spec scaling,
architecture completion, benchmark work, approval probability, product/proposal acceptance,
capability claims, implementation readiness, production readiness, thesis progress, Snapshot
authorization, BGS correctness, or monograph completion.

Skipping or weakening `MS10P-E` blocks as:

```text
proof_exhibit_repair_missing
six_slot_exhibit_contract_missing
proof_exhibit_expanded_into_implementation_spec
proof_exhibit_claimed_as_product_capability
proof_exhibit_review_skipped
proof_exhibit_acceptance_overclaimed
```

### MS10P-C Post-Proposal First-Slice Build/Review Contract Gate

When `MS10P` or `MS10P-E` passes for a proposal-class front door or proof exhibit, the safe next
micro-step before any implementation/spec/readiness/capability escalation is:

```text
MS10P-C post_proposal_first_slice_build_review_contract_gate
```

Hard transition rule:

```text
A proposal-class PASS authorizes only a bounded first-slice build/review contract plan. It does not
authorize direct implementation, implementation-spec scaling, approval probability, proposal
acceptance, product acceptance, product capability, implementation readiness, production readiness,
thesis progress, BGS correctness, Snapshot authorization, or monograph completion.
```

The `MS10P-C` contract must include:

- antecedent proposal-class pass paths, including common-sense, reader-pull, guardian, aggregation,
  and close record;
- artifact-class declaration: `proposal-pass-to-prototype-plan`;
- exactly one named fixture unless a later validated plan expands scope;
- fixture input;
- expected BLOCK behavior;
- same-artifact repair behavior;
- expected PASS behavior;
- interruption/resume behavior;
- minimal records/components allowed to be planned;
- future pass/fail criteria;
- future review order;
- stop condition before coding or implementation-spec scaling;
- non-claims;
- forbidden actions;
- exact next frontier.

`MS10P-C` is a planning gate, not a build. It may authorize a later Decision Kernel for bounded
execution. It must not itself execute code, create an implementation spec, estimate approval
probability, claim acceptance/readiness/capability/progress, or expand the product build.

Skipping or weakening `MS10P-C` blocks as:

```text
post_proposal_first_slice_contract_gate_missing
proposal_pass_used_as_direct_implementation_authorization
proposal_pass_used_as_implementation_readiness
implementation_spec_scaling_before_first_slice_contract_gate
first_slice_contract_plan_missing
first_slice_contract_not_fixture_bounded
first_slice_contract_expanded_into_product_build
proposal_proof_pass_overclaimed_as_product_capability
post_proposal_gate_review_skipped
```

Use templates:

```text
docs/AIpostdoc/templates/post_proposal_first_slice_contract_gate_template.md
docs/AIpostdoc/templates/post_proposal_first_slice_contract_review_prompt_template.md
```

### MS10P-C2 Supervised Code-Delta Audit Trial

After a bounded first-slice execution and builder-facing implementation note identify exactly one
safe code frontier, the next implementation-bearing step may be a supervised code-delta audit trial:

```text
MS10P-C2 supervised_code_delta_audit_trial
```

This is the bridge from prototype evidence to one audited code improvement. It is not a broad
implementation phase.

Required antecedents:

- a passed bounded first-slice or multi-fixture execution close record;
- a builder-facing implementation note or equivalent artifact that names the code surface, tests,
  evidence limits, and one safe next code delta;
- a Decision Kernel plan for the code delta;
- a skeptical plan audit and evidence contract before editing code.

The `MS10P-C2` contract must include:

- one named code delta;
- exact files allowed to change;
- public API or behavior to add;
- accept cases from current generated package shapes;
- negative-control cases that must block;
- focused tests to add or update;
- common-sense builder review after tests;
- close record with PASS/BLOCK, limits, and next frontier;
- non-claims for product capability, implementation readiness, production readiness, thesis
  progress, BGS correctness, Snapshot authorization, monograph completion, and unsupervised
  AI-Postdoc autonomy.

For the current Workbench slice, the authorized example frontier is:

```text
add a public restart/record schema validator for generated fixture packages
```

The validator trial must accept package shapes emitted by the current package writers and reject at
least:

```text
missing resume_from in restart JSON
final resume_from points to implementation_spec or another forbidden action
missing failed_field in fixture output
repaired verdict claims product capability or implementation readiness
three-fixture suite summary has fewer than three fixtures
```

`MS10P-C2` must stop after the bounded code delta, tests, review, and close record. It must not
create a CLI, database, review router, approval estimator, general natural-language grader,
implementation spec, product capability benchmark, or readiness claim.

Skipping or weakening `MS10P-C2` blocks as:

```text
code_delta_audit_trial_missing
code_delta_without_negative_controls
validator_accepts_forbidden_restart_frontier
validator_trial_overclaimed_as_product_capability
implementation_spec_scaling_before_code_delta_audit
```

### MS10P-V Current Rendered Proposal Reread After Material Edit

If a proposal-class artifact is materially edited after a `common_sense_rendered_artifact_review`,
`persuasive_proposal_reader_pull_review`, or close-record PASS, the old pass becomes antecedent
evidence only. Before the agent may rely on that pass for `MS10P-C`, implementation planning,
acceptance language, or any downstream transition, it must run:

```text
MS10P-V current_rendered_proposal_reread_after_material_edit
```

Material edits include:

- new sections or deleted sections;
- changed opening, ask, proof exhibit, first-build/test description, or product thesis;
- changed logic connecting the proposal to AI-PostDoc strategy;
- page-count increase or layout change that could alter reader comprehension;
- edits made in response to a user saying the current proposal does not support the intended
  inference.

The `MS10P-V` reread must use the rebuilt rendered PDF or PDF-derived text, not source TeX or prior
review summaries. It must answer:

- what changed after the prior pass;
- whether the current rendered artifact still states the reader, decision, why-now, product
  distinctiveness, first proof/build, and forbidden stronger claims;
- whether the edit fixed the named gap without creating bloat, confusion, compliance theater, or
  overclaim;
- whether the prior PASS may be carried forward to `MS10P-C`, or whether a full rerun of
  `MS10P`/`MS10P-R` is required.

Allowed verdicts:

```text
PASS_CURRENT_RENDERED_PROPOSAL_REREAD
BLOCK_CURRENT_RENDERED_PROPOSAL_REREAD
FULL_READER_PULL_RERUN_REQUIRED
```

Failure labels:

```text
material_proposal_edit_after_pass_without_current_reread
prior_reader_pull_pass_reused_on_stale_pdf
logic_bridge_patch_unreviewed_in_rendered_artifact
proposal_page_delta_unchecked
same_artifact_edit_overclaimed_as_final_acceptance
```

### MS10P-D Bounded Proposal Draft-Read Loop

When bounded proposal-proof evidence or a first-slice execution exists, the next proposal-facing
micro-step may be:

```text
MS10P-D bounded_proposal_draft_read_loop
```

This micro-step is the controlled version of the ordinary human habit of drafting, reading with
common sense, and repairing. It may improve the reader-facing proposal, but only under a hard
round boundary.

The `MS10P-D` contract must include:

- antecedent proposal-proof or first-slice evidence path and verdict;
- skeptical draft/read plan audit and evidence contract;
- declaration that the current round authorizes exactly one revised proposal draft;
- rendered PDF path and PDF-derived text path;
- persona prompt paths for educated outsider, technical colleague, skeptical panel reviewer,
  builder/implementer, and hostile common-sense reviewer;
- fresh-agent isolation rule: personas receive only rendered/PDF-derived artifact text and prompt;
- common-sense aggregation rows for retell, decision, first action, no-rescue, repeated confusion,
  hostile veto, and strongest objection;
- explicit non-claims;
- exact next frontier: same-draft reader-facing repair if blocked, or
  `persuasive_proposal_reader_pull_review` if passed.

If the loop generates more than one draft in the authorized round, treats draft count or review
count as progress, lets personas use repo/governance history, or overclaims first-slice evidence as
product capability, block as:

```text
bounded_proposal_draft_read_loop_missing
proposal_draft_loop_unbounded
draft_count_substituted_for_reader_progress
common_sense_pass_substituted_for_proposal_acceptance
first_slice_evidence_overclaimed_as_product_capability
persona_review_given_repo_history_rescue
same_draft_repair_bypassed
second_draft_without_new_decision_kernel
```

### MS10P-G Panel Russian-Doll Proposal Architecture

When a proposal-class artifact is intended for funding-panel, institutional, working-group,
technical due-diligence, or serious funder review, the next proposal architecture is:

```text
MS10P-G panel_russian_doll_proposal_architecture
```

The artifact class must be:

```text
panel_due_diligence_proposal
```

Core rule:

```text
Do not compress a panel proposal into a pitch deck. Build an understandable outer shell and deeper
layers that become progressively more persuasive, technical, inspectable, and useful to a
due-diligence working group.
```

Bounded automatic execution lane:

```text
MS10P-G-M meeting_grade_panel_proposal_pdf
```

Use this lane when the immediate goal is a PI/junior-postdoc meeting rather than a full funding
submission. The agent may automatically produce exactly one updated rendered proposal PDF as the
main meeting artifact, plus PDF-derived text, review sidecars, and a close record. Architecture
packets and due-diligence maps may support the proposal, but they must not replace it. The stop
condition is the proposal artifact: do not continue into a full dossier, broad proposal scaling,
approval probability, implementation specification, product capability, readiness, or
funding-readiness claim.

The proposal must include:

- current PDF/proposal status as Layer 1 prototype only;
- updated reader-facing decision ask;
- stronger Layer 2 persuasive case and cost of inaction;
- summarized Layer 3 technical build and evaluation plan;
- summarized Layer 4 evidence, risks, budget/milestone, and reproducibility gaps;
- summarized Layer 5 appendix/due-diligence plan without appendix mass;
- evidence-to-claim map;
- navigation note for a future full dossier;
- internal-scaffold translation in reader-facing language;
- motivation/reader-pain extraction from the humorous retrospective or equivalent narrative
  prototype when available;
- explicit gaps that must be discussed by the PI and junior postdoc;
- direct stop point: PI discussion before any full panel-dossier scaling.

Meeting substance floor:

```text
The rendered proposal must contain roughly 3-5 pages of non-governance, non-filler, real
human-facing proposal substance that a serious human reader is not likely to skip.
```

Count toward the floor only material such as:

- buyer/user pain;
- decision ask;
- positive offer;
- product/research thesis;
- why-now argument;
- evidence that changes the decision;
- next build/test/proof action;
- risks and rejection conditions;
- meeting decisions.

Do not count:

- appendices;
- architecture sidecars;
- raw evidence tables;
- governance/review scaffold;
- traceability ledgers;
- internal controller vocabulary;
- homework maps that a human is likely to skim or skip.

If the proposal is technically correct but less persuasive than the prior proposal, or if it becomes
a meeting memo rather than the main proposal, repair the same proposal from the stronger prior draft
instead of closing.

Required layers:

```text
Layer 1: executive big idea and decision ask
Layer 2: persuasive product/research case
Layer 3: technical build and evaluation plan
Layer 4: evidence, audit, reproducibility, risks, budget, and milestones
Layer 5: due-diligence appendices and working-group inspection materials
```

The `MS10P-G` contract must include:

- target panel or due-diligence reader;
- review process and decision being requested;
- layer map with each layer's reader function;
- due-diligence question map;
- navigation design for details and appendices;
- evidence-to-claim map;
- implementation/build/test roadmap;
- risk, budget, milestone, and reproducibility sections;
- appendix reader-utility verdict;
- internal-scaffold translation map;
- page-count calibration that rejects both pitch-deck compression and page-count-as-progress.

Invocation guard:

```text
Every panel-dossier execution packet must explicitly name
panel_russian_doll_proposal_architecture_review. A generic full-proposal, common-sense,
reader-pull, rendered-PDF, or governance review cannot substitute for this target when the claimed
reader is a panel, working group, funder, institutional reviewer, or due-diligence team.
```

It must reject if:

- a short readable PDF is treated as panel-ready;
- "too long" is used as a default criticism for a panel dossier;
- detail exists without navigation or due-diligence purpose;
- internal gate names, audit ledgers, and review residue are not translated into panel questions;
- appendices exist for completeness rather than reader utility;
- deeper layers fail to strengthen persuasion, implementation credibility, evidence inspection,
  or risk understanding.

Failure labels:

```text
panel_russian_doll_architecture_missing
compressed_pitch_deck_substituted_for_panel_dossier
panel_proposal_too_short_for_due_diligence
meeting_grade_pdf_lane_missing
meeting_doc_substituted_for_updated_proposal
architecture_packet_substituted_for_meeting_proposal
meeting_substance_floor_missing
meeting_core_pages_below_floor
skippable_material_counted_as_meeting_substance
governance_or_architecture_counted_as_meeting_core
proposal_became_meeting_memo_not_proposal
automatic_panel_dossier_scaling_before_meeting_pdf
meeting_pdf_overclaimed_as_full_panel_dossier
meeting_pdf_generated_without_pi_discussion_stop
details_without_navigation
governance_residue_substituted_for_due_diligence
internal_scaffold_not_translated_to_panel_questions
outer_shell_clear_but_inner_layers_missing
appendix_mass_without_due_diligence_role
deeper_layers_do_not_increase_persuasion
page_count_treated_as_panel_readiness
too_long_used_as_default_panel_rejection
panel_dossier_execution_without_panel_architecture_review
```

### MS10P-F Full Reader-Facing Proposal Micro-Step

When a proposal slice, proof exhibit, or bounded draft passes common-sense repair and the next goal
is a human reader decision, the next proposal-facing micro-step is:

```text
MS10P-F full_reader_facing_proposal
```

The full proposal is the progress-bearing artifact. Review prompts, aggregation files, close
records, governance patches, and templates are sidecars only.

If the requested human action is funding-panel, institutional, working-group, or serious
due-diligence review, `MS10P-F` may produce the outer-shell proposal or current draft only. It must
not be treated as panel-ready until `MS10P-G panel_russian_doll_proposal_architecture` supplies the
layered due-diligence dossier map and review contract.

The `MS10P-F` contract must include:

- antecedent repaired proposal slice/proof exhibit path and verdict;
- declaration that the current round authorizes exactly one full proposal PDF;
- rendered PDF path and PDF-derived text path;
- proposal sections: problem, user and decision, product idea, evidence so far, next build,
  evaluation, risks, and ask;
- direct requested human action, with the concrete object of approval named in ordinary language;
- first build/test action in reader-facing language;
- post-output reviews framed as checks after the concrete output exists, not as the approved
  activity itself;
- fresh common-sense review plan using rendered/PDF-derived input only;
- aggregation rows for retell, decision, first action, no-rescue, repeated confusion, page
  proportion, strongest objection, and hostile veto;
- sidecar-only declaration for all governance/review files;
- exact next frontier: same-proposal reader-facing repair if blocked, or
  `persuasive_proposal_reader_pull_review` if passed.

If a slice, proof exhibit, review packet, governance note, appendix, approval estimate,
implementation spec, or artifact count is substituted for the full reader-facing proposal, block as:

```text
full_reader_facing_proposal_missing
proposal_slice_substituted_for_full_proposal
governance_sidecar_substituted_for_full_proposal
review_packet_substituted_for_proposal
full_proposal_pdf_missing_before_more_governance
proposal_sections_missing_reader_decision
first_build_action_missing_from_full_proposal
direct_requested_action_missing_from_full_proposal
proposal_asks_for_more_review_instead_of_reader_action
same_proposal_repair_bypassed
full_proposal_common_sense_review_missing
full_proposal_overclaimed_as_panel_dossier
```

## Governance-To-Reader-Output Pressure Micro-Step

After an accepted controller, governance, review-architecture, or gate patch whose purpose is to
improve a human-facing proposal, introduction, PDF, rendered demo, chapter, or explanation, the next
safe frontier is:

```text
MSX-R governance_to_reader_output_pressure_gate
```

Hard pressure rule:

```text
After an accepted controller/governance patch whose purpose is to improve a human-facing artifact,
the next frontier must produce or test a rendered reader-facing artifact batch with fresh
common-sense reads, or record a precise blocker. More governance artifacts cannot be the default
next move.
```

Anti-metric rule:

```text
PDF count, page count, review count, gate count, and artifact count do not certify reader progress.
Only fresh-reader understanding, interest, decision clarity, and repairable confusion can move the
reader-facing frontier.
```

The `MSX-R` contract must include:

- antecedent governance patch path;
- human-facing artifact target;
- intended reader and decision;
- reader-facing delta required;
- rendered artifact batch plan or precise blocker;
- fresh-reader/common-sense review plan with rendered-only input;
- entertaining/easy-to-read criterion when proposal-class;
- anti-metric declaration;
- governance loop stop condition;
- non-claims;
- exact next frontier.

`MSX-R` does not force entertainment or sales criteria onto backstage audit ledgers, schema
references, deterministic fixtures, or narrow implementation specs unless those artifacts are being
used as reader-facing evidence.

Skipping or weakening `MSX-R` blocks as:

```text
governance_to_reader_output_pressure_gate_missing
governance_artifact_count_substituted_for_reader_progress
pdf_count_substituted_for_reader_progress
controller_patch_accepted_without_reader_facing_cashout
rendered_artifact_batch_without_fresh_reader_review
entertaining_easy_to_read_goal_dropped_after_governance
governance_loop_continued_after_reader_output_frontier_available
backstage_spec_forced_to_entertain
```

Use templates:

```text
docs/AIpostdoc/templates/governance_to_reader_output_pressure_gate_template.md
docs/AIpostdoc/templates/rendered_artifact_batch_common_sense_review_template.md
```

## Lesson-To-Controller Installation Micro-Step

Whenever a failed review, close record, learning note, hostile guardian rejection, user correction,
or repeated next-step drift reveals a reusable process lesson, the next safe frontier is:

```text
MSX-I lesson_to_controller_installation_gate
```

This micro-step runs before same-artifact repair, mini-demo creation, proposal rewrite,
implementation-spec scaling, approval probability, or execution of a close-record local frontier,
unless the live artifact records a validated local-only/no-change verdict.

The `MSX-I` contract must include:

- triggering failure or correction path;
- reusable/local-only classification;
- installation status;
- target controller surfaces;
- patch/no-change decision;
- regression fixture delta or fixture-not-needed reason;
- allowed next local artifact action, if any;
- failure labels;
- non-claims.

Skipping `MSX-I` blocks as:

```text
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
validated_no_change_missing_for_uninstalled_lesson
```

## Installed Lesson Consumption Micro-Step

After `MSX-I` has an accepted installation, validated no-change, or local-only verdict, do not
route back to `MSX-I` unless new evidence reopens the installation question. The next safe
frontier is:

```text
MSX-C installed_lesson_consumption_verdict
```

`MSX-C` records whether the installed rule authorizes a named next Decision Kernel frontier. It
does not execute the local action itself.

The `MSX-C` contract must include:

- accepted installation/no-change/local-only evidence path;
- triggering lesson or failure path;
- recursion check;
- exact next Decision Kernel frontier or true blocker;
- execution boundary;
- failure labels;
- non-claims.

Skipping `MSX-C` or using it as local artifact execution blocks as:

```text
accepted_installation_gate_recursed_to_installation_again
consumption_verdict_missing_after_installation_acceptance
consumption_verdict_substituted_for_local_action_plan
local_action_executed_before_consumption_verdict
accepted_controller_patch_treated_as_product_progress
```

## Installed-Gate Live Regression Micro-Step

Whenever a micro-step, controller patch, or review repair installs a new gate or materially changes
an existing gate to prevent a recorded failure, the next safe frontier is:

```text
MSGR installed_gate_live_regression
```

`MSGR` must run before controller-installation acceptance, before downstream micro-steps rely on
the new gate, and before any stronger product/proposal/thesis/readiness/capability claim.

The `MSGR` contract must include:

- motivating failure or learning record path;
- patched controller surfaces;
- motivating regression fixture path, or precise no-fixture blocker;
- allowed-context rule for the gate under test;
- live prompt/input path;
- live output path;
- aggregation/gate verdict;
- expected failure mode tested;
- verdict consequence and exact next frontier;
- non-claims.

Skipping `MSGR` blocks as:

```text
installed_gate_live_regression_missing
controller_rule_installed_without_exercised_fixture
motivating_fixture_not_tested
motivating_fixture_expected_failure_not_reproduced
```

If the live gate test leaks forbidden context, blocks as:

```text
live_gate_test_context_leaked
```

Template or search evidence is explanatory only. It cannot substitute for live gate behavior:

```text
template_presence_substituted_for_live_gate_behavior
```

## Failed-Live-Regression Repair Micro-Step

If `MSGR` blocks because a motivating negative-control fixture was exercised but the expected
failure was not reproduced, the next safe frontier is:

```text
MSGR-R failed_live_regression_repair
```

`MSGR-R` must run before any downstream micro-step relies on the gate that failed live regression.
It must repair or reclassify the gate, fixture, prompt, rubric, persona isolation, or comparator;
then it must rerun a calibrated live regression.

Skipping `MSGR-R` blocks as:

```text
failed_live_regression_repair_loop_missing
negative_control_nonreproduction_ignored
gate_trusted_after_failed_live_regression
```

If the rerun merely repeats the prior lenient review standard, blocks as:

```text
same_lenient_prompt_rerun_substituted_for_calibration
```
