# Long-Document Recomposition Template Upgrade And BGS Execution Plan

Date: 2026-07-27

Status: `audited_ready_for_execution`

## Objective

Repair the reusable scholarly-proposal template so that it can govern genuine
long-document recomposition, then use the frozen revised package to recompose
the BGS committee report for technically trained chemists and physicists who do
not already know DSGE, quantitative easing, BGS, Dynare, pydsge, or occasionally
binding constraints.

The reader-facing objective is not a shorter report and not a more elaborate
front route. It is a complete report whose main body teaches why QE is an
interesting macroeconomic problem, builds the smallest model needed to reason
about it, grounds each added object in the literature, stages rather than
states derivations, explains the physical and economic meaning of every
important equation, and then earns the scientific verdict on the BGS paper.

## Research Intent And Evidence Contract

Although this is an authoring task rather than a numerical experiment, it has
an evidence contract because earlier attempts used weak proxies for success.

| Field | Binding answer |
| --- | --- |
| Main question | Can the template cause actual body recomposition while preserving the BGS report's intellectual and mathematical content, and can the resulting report teach a low-context technical panel the BGS problem? |
| Baseline | `docs/AIpostdoc/finalBGS/bgs_complete_body_reader_edition_2026_07_27/bgs_complete_body_reader_edition.tex`, SHA-256 `e0cd4e6281a8d2811e4e34065293d40b40fb2a5c1c92dc454e472568a8c48e31`, and the corresponding 371-page PDF, SHA-256 `82f4dd53cd557e1e0556cdc968664f45c5679ffd28577593841a35dfb757b696`. |
| Candidate | A new sibling directory and PDF. The baseline and all earlier candidates remain immutable. |
| Primary pass criterion | A low-context technically trained reader can explain the phenomenon, model-building sequence, mechanism, derivation logic, BGS-specific failure, evidence boundary, and earned verdict from the rewritten artifact without relying on repository history or the source paper for omitted reasoning. |
| Transformation criterion | The declared transformation class agrees with measured prose and structure change. For `whole_document_recomposition`, additions around inherited prose do not pass; opaque body paragraphs must be replaced or relocated where diagnosed, and the transformation ledger must demonstrate material recomposition across the body rather than concentration in front matter. |
| Integrity vetoes | Lost or altered protected equations, derivations, evidence, citations, examples, ambiguity branches, non-claim boundaries, or source meanings; unsupported mathematical claims; equation labels or references broken; source prose copied beyond normal attribution. |
| Reader vetoes | Prerequisites used before motivation; equations stated without staged derivation or meaning; abrupt object arrival; unexplained notation changes; dry qualification chains; governance/process language carrying the public story; the reader must read ahead to understand an earlier object. |
| Transformation vetoes | `addition_dominant_candidate`, `front_matter_concentration`, `transition_only_repair`, or `inherited_prose_survival_inconsistent_with_claim`. |
| Explanatory diagnostics | Page count, word count, edit distance, retained/removed/added words, paragraph recomposition, relocated blocks, rebuilt sections, build status, reference warnings, and rubric answers. These diagnose the transformation; none alone proves readability. |
| What will not be concluded | Build success is not readability; length is not pedagogy; changed-word percentage is not reader comprehension; one qualified chapter or Part is not a complete rewrite; AI or colleague approval is not PI acceptance; readability is not scientific correctness. |
| Preserved result | Revised frozen template package, project-bound BGS authoring program, baseline and candidate hashes, transformation ledgers, reader tests, build/readback evidence, and a truthful result note. |

## Reader And Teaching Standard

The common reader is scientifically sophisticated but macroeconomically new.
Calculus, constrained optimization, state-space reasoning, and scientific
models may be assumed. DSGE vocabulary, monetary institutions, QE mechanisms,
BGS notation, estimation conventions, and software-specific objects may not.

Every major concept and equation family must follow this sequence unless a
recorded reader-facing reason justifies a deviation:

```text
concrete need
-> why the prior framework is insufficient
-> smallest new object in words
-> notation, units, and timing
-> staged derivation with omitted algebra supplied
-> physical and economic meaning
-> sign, limiting case, or numerical example
-> what the result establishes and does not establish, with relevance
-> return to the QE/BGS story
-> next earned question
```

The report should sound like a rigorous scientist guiding another scientist.
It may use gentle humor, concrete analogies, and moments of surprise. It must
not sound like a legal pleading, a compliance manual, a source inventory, or a
list of possible side effects. Qualifications stay only when they protect a
real inference, and the prose explains why the boundary changes the reader's
interpretation or next step.

## Protected Intellectual Objects Versus Prose

Preservation protects intellectual content, not inherited sentence survival.
Before each reconstruction unit, record:

| Protected intellectual object | Required disposition |
| --- | --- |
| Economic question, mechanism, and claim | Preserve, clarify, or correct with an explicit reason. |
| Source-grounded equation and derivation | Preserve mathematical meaning and source boundary; expand compressed steps. |
| Notation, timing, units, and assumptions | Harmonize through the notation contract without silently changing meaning. |
| Evidence result and limitation | Preserve the result and the inferential boundary, explaining why the boundary matters. |
| Ambiguity or competing candidate | Preserve until evidence resolves it; make the economic consequence intelligible. |
| Worked example, limiting case, or useful warning | Retain or improve where it performs a teaching job. |

For inherited prose, assign a separate disposition:
`replace`, `recompose`, `relocate`, `retain_exceptionally`, or
`remove_exact_duplication`. In a reconstruction unit, `retain_exceptionally`
requires a sentence-level reason; it is not the default.

## Phase A: Upgrade The Reusable Template

Patch the complete package under
`/home/chakwong/python/claudecodex/docs/templates/scholarly-research-proposal/`.

### A1. README composition contract

- Add five transformation classes: `new_document`, `augmentation`,
  `bounded_repair`, `section_reconstruction`, and
  `whole_document_recomposition`.
- State that intellectual-content preservation never implies prose
  preservation.
- Add method qualification and forward testing to the coherence contract.
- Require a difficult-chapter pilot and complete-Part pilot before scaling a
  section or whole-document reconstruction method.
- Record the three method outcomes:
  `method_qualified_for_scale`, `method_requires_revision`, and
  `method_rejected_for_this_document`.

### A2. Authoring master program

- Replace the ambiguous route field with the transformation class.
- Split the preservation map into protected intellectual objects and prose
  disposition.
- Add a replacement-first reconstruction loop.
- Add the artifact-transformation ledger: inherited words retained,
  inherited words replaced/removed, words added, paragraphs materially
  recomposed, blocks relocated, sections rebuilt/reordered, and protected
  objects preserved.
- Define a qualifying execution round as diagnosed body failure, body
  reconstruction, protected-content reconciliation, rebuild, and reader
  regression on the same artifact.
- State that planning, rereading, ledgers, compilation, terminology-only edits,
  transition-only edits, and front-matter additions do not count as a rewrite
  round.
- Add method qualification in this order: representative difficult chapter,
  low-context reader test, same-chapter repair, complete-Part pilot, second
  reader test, then scale authorization.
- Add early reader gates, a scaffolding-removal read, augmentation vetoes, and
  truthful warning labels.
- Make forward testing mandatory for section and whole-document
  reconstruction, preserving failed pilots and their measured deltas.

### A3. Rubrics, standard, and tool boundaries

- Add reader questions that expose prerequisites introduced too late,
  derivation gaps, equations without physical meaning, abrupt transitions,
  excessive qualification, dry voice, lost story, and visible scaffolding.
- Add transformation-integrity review independent of prose quality.
- Add the distinction between protected intellectual objects and inherited
  prose to the scholarly standard.
- Require equation exposition to motivate, derive, interpret, test, bound, and
  reconnect each important display.
- State that diff tools and transformation ledgers diagnose the declared class
  but cannot score readability.
- Keep tools, IDs, gates, and process vocabulary backstage.

### A4. Package audit

Reread all five files as one system. Search for stale route names, inconsistent
outcome labels, preservation/prose conflation, optional forward testing, false
round counting, and broken relative links. Record the template release and
source status. Do not call the package sufficient merely because the new words
appear; instantiate it in Phase B.

## Phase B: Bind The Revised Package To BGS

- Copy the complete revised package into a versioned directory under
  `docs/plans/` and edit only its authoring program for BGS.
- Bind the baseline hashes, 371-page scale, structural and
  implementation-bearing profile, reader coalition, authority boundaries,
  story spine, source/citation boundary, and transformation class
  `whole_document_recomposition`.
- Record that the front route is an ordinary introduction only. It cannot act
  as a substitute report, a prominent alternate route, or evidence that later
  chapters were rewritten.
- Build a chapter/section matrix for the whole document with prerequisites,
  question, protected objects, opacity failures, equation obligations,
  narrative job, and planned prose disposition.
- Freeze a terminology and notation contract before scaling.

## Phase C: Qualify The Method On A Difficult Chapter

The representative pilot is Chapter 7, `Applied ZLB And BGS-Near Bridge`, in
Part IV. It is difficult enough to expose failure because it combines a
lower-bound mechanism, filtering, BGS notation, timing, source constraints,
worked accounting, candidate diagnostics, and the handoff to the BGS equation
system.

1. Read the whole chapter and both adjacent handoffs in the rendered baseline.
2. Create a same-chapter confusion map tied to actual body locations.
3. Freeze its protected equations, claims, citations, examples, and evidence
   boundaries.
4. Draft a new chapter architecture from the learner's questions, not the
   inherited paragraph order.
5. Recompose the chapter replacement-first. Do not preserve an opaque
   paragraph merely because a transition can be placed before it.
6. For every important equation, supply the motivating need, notation and
   timing, staged derivation, physical/economic interpretation, sign or limit,
   relevance of the claim boundary, return to the QE question, and next earned
   question.
7. Reconcile every protected object and reference.
8. Build the complete report and inspect every affected rendered page plus the
   incoming and outgoing pages.
9. Measure the chapter transformation and classify it truthfully.
10. Run a low-context reader test from the PDF without repository history.
11. Repair the same chapter where the test fails, rebuild, and rerun the test.

Scale is authorized only if the final pilot outcome is
`method_qualified_for_scale`. If it is `method_requires_revision`, revise and
rerun the pilot. If it is `method_rejected_for_this_document`, stop the method
without destroying the failed candidate or pretending that process completion
is manuscript progress.

## Phase D: Complete-Part Forward Test

Apply the qualified method to all of Part IV, including its guide, Chapter 7,
the full BGS reconstruction, candidate construction, scientific cross-checks,
and the handoff into computational evidence.

- Diagnose and recompose every Part IV section, not only openings and exits.
- Preserve equation/source/evidence content while replacing prose and order
  where the reader path requires it.
- Make Chapter 7's notation and story promises bind later chapters.
- Remove repeated roadmaps, duplicate ladders, and process scaffolding only
  when their intellectual content is delivered at the proper first encounter.
- Run the full transformation ledger, complete-Part PDF read, low-context
  reader test, source/math reconciliation, and scaffolding-removal read.
- Preserve and report the failed state if Part IV does not pass.

Only a passing Part IV result authorizes whole-document scaling.

## Phase E: Whole-Document Recomposition

Execute one counted round per reconstruction unit, normally one chapter and
its handoffs. For each unit:

```text
diagnose body failure
-> freeze protected intellectual objects
-> replace/recompose the body from learner questions
-> stage and interpret derivations
-> reconcile source, notation, equations, evidence, and claim boundaries
-> rebuild complete report
-> inspect affected PDF pages and handoffs
-> run reader regression
-> update transformation ledger
```

Order the work by reader dependency, not convenience:

1. Part I establishes the QE problem, modelling need, scientific vocabulary,
   and report question without conceptual overload.
2. Part II builds household, firm, bank, and macro mechanisms in the order the
   QE explanation needs them, retaining source-led derivations.
3. Part III earns the lower-bound path logic before filtering or BGS use.
4. Part IV reconstructs the BGS object and its scientific problems.
5. Part V explains computation as experiments that answer already-motivated
   scientific questions, not as software archaeology.
6. Part VI returns to the opening problem and lets the verdict land.
7. Technical and development archives are demoted from the public narrative;
   retained intellectual material remains navigable and does not masquerade as
   a second conclusion.
8. Front matter is rewritten last to match the completed body and remains a
   conventional introduction rather than an alternate prominent route.

## Phase F: Final Whole-Document Audit

Read the rendered candidate page by page, section by section, chapter by
chapter, Part by Part, and once as a complete argument. Apply six distinct
author reads plus independent reader positions. Audit:

- prerequisite order and cumulative belief change;
- local and cross-chapter transitions;
- notation, timing, units, terminology, and language consistency;
- staged derivations and physical/economic meaning;
- source, mathematical, evidence, and claim fidelity;
- human voice, humor, pacing, and unnecessary qualification;
- narrative spine and return to QE after technical depth;
- scaffolding, governance talk, duplicated summaries, and archival leakage;
- actual distribution of body recomposition; and
- scale preservation and unexplained loss of intellectual content.

Final completion requires a PI or designated human reader decision. Before
that decision, the strongest truthful status is
`whole_document_candidate_pending_human_reader_verdict`.

## Run Ledger

| Round | Unit | Diagnosed body failure | Body reconstruction | Protected-content reconciliation | Full rebuild/readback | Reader regression | Counted? | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Template package | Existing preservation language permits addition-dominant pseudo-rewrites. | Pending | N/A | Package audit pending | Forward test pending | No | `template_upgrade_in_progress` |
| 1 | Chapter 7 pilot | Pending same-chapter confusion map. | Pending | Pending | Pending | Pending | No | `not_started` |
| 2 | Complete Part IV | Requires qualified Chapter 7 method. | Pending | Pending | Pending | Pending | No | `not_authorized_before_round_1` |
| 3+ | Remaining body | Requires qualified Part IV forward test. | Pending | Pending | Pending | Pending | No | `not_authorized_before_round_2` |

## Default And Assumption Audit

| Choice | Provenance | Why used | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| 371-page candidate as baseline | Latest user-referenced rewrite lane and current file hashes | It is the current fullest candidate and avoids the known 36-page regression. | It may contain accumulated duplication and front-route scaffolding. | Complete structural map and pilot confusion read. | `baseline`, not accepted prose. |
| Chemist/physicist reader | Explicit PI direction | Matches the review panel. | Scientific training may be mistaken for macro knowledge. | Cold-reader questions prohibit DSGE assumptions. | `reviewed_default`. |
| Chapter 7 pilot | Document structure and known filtering/lower-bound/BGS handoff complexity | It is representative and hard, so it tests more than polishing. | It may still not expose very long source-led derivation failures in Chapters 8--9. | Part IV forward test. | `method_qualification_hypothesis`. |
| Replacement-first drafting | Diagnosis of the 0.12% inherited-word change failure | It closes the augmentation loophole. | Gratuitous wording churn could damage good prose or mathematics. | Protected-object reconciliation and exceptional-retention reasons. | `reviewed_default`. |
| Changed-text metrics | Prior failure analysis | They expose false transformation claims. | High edit distance can coexist with unreadable or mathematically wrong prose. | Independent reader and integrity reads remain primary. | `explanatory_diagnostic_only`. |
| Complete-Part gate | Template forward-test proposal | It exposes cross-chapter drift before whole-report scaling. | Passing one Part may not transfer to other genres. | Whole-document unit regressions and final continuous read. | `promotion_gate_for_method_scale`, not document acceptance. |

## Skeptical Pre-Execution Audit

### Wrong baseline

The plan binds the current 371-page TeX and PDF by hash and creates a sibling
candidate. It does not use the 36-page failed rewrite, the 119-page literature
survey, or a front-matter excerpt as the comparator. Pass.

### Proxy metrics promoted to success

Page count, build status, word-change percentage, paragraph counts, and review
records are explicitly explanatory diagnostics. Reader comprehension and
intellectual integrity are separate gates. Pass.

### Addition-only loophole

The declared class is `whole_document_recomposition`; preservation is split
between protected intellectual objects and prose disposition; replacement is
the default; and concentration/retention vetoes are explicit. Pass.

### Missing stop conditions

The method stops or revises after the difficult-chapter pilot and again after
the complete-Part test. Failed pilots and deltas are retained. Whole-document
scale is not authorized by planning or compilation. Pass.

### Unfair or unrepresentative pilot

Chapter 7 contains mathematical, filtering, lower-bound, notation, source, and
narrative demands. Part IV then tests transfer to much longer derivation and
evidence chapters. The plan records the residual risk rather than claiming the
pilot represents every genre. Pass.

### Preservation/prose conflation

The plan protects equations, claims, sources, examples, branches, and evidence
boundaries while permitting and normally requiring sentence and structural
replacement. Pass.

### Stale context and environment mismatch

Both mission-control validators passed structurally on 2026-07-27. The
readability state's textual next action refers to an older 119-page M15
candidate, so this plan does not treat that text as the active manuscript; the
explicit PI request and current 371-page candidate control this bounded lane.
The external template repository has unrelated changes and an untracked target
directory; edits are limited to the five target files and require writable
authority. Pass with recorded stale-state caveat.

### Commands and artifacts answer the question

Template rereads answer package consistency; TeX diffs and transformation
ledgers answer transformation classification; LaTeX builds and PDF inspection
answer artifact integrity; low-context reads answer comprehension. No proposed
artifact alone is used to certify the final report. Pass.

### Local optimization and false round counting

The unit loop requires body reconstruction plus reconciliation, rebuild, and
reader regression. Front matter, transitions, terminology, ledgers, and builds
alone do not count. The final read spans the same whole artifact. Pass.

Audit verdict: `PASS_AFTER_REVISION`. The original impulse to "rewrite the
whole report" in one undifferentiated pass was rejected because it supplied no
method qualification or early stop. The revised program may execute Phase A
and B immediately, then Phase C. Later scaling remains conditional on the
reader-facing gates rather than administrative completion.
