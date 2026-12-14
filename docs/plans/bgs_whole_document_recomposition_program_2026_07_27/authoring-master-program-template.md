# BGS Whole-Document Recomposition Authoring Program

> Copy the complete template package into a versioned directory under the
> target project's `docs/plans/`, then edit this file there. Replace every
> `<...>` field that applies and delete instructional examples once they have
> served their purpose. This program coordinates the writing; the proposal is
> the product.

## 1. Bind the Program

Date: `2026-07-27`

Proposal: `Quantitative Easing, Bank Constraints, and the BGS Puzzle`

Purpose: Teach a mixed scientific committee how the BGS quantitative-easing
problem is constructed, what the equations mean, which published objects are
ambiguous or wrong relative to the stated target, and what the available
computational evidence can and cannot establish.

Transformation class: `whole_document_recomposition`

Canonical source and rendered artifact:
`docs/AIpostdoc/finalBGS/bgs_complete_body_reader_edition_2026_07_27/bgs_complete_body_reader_edition.tex`
and `docs/AIpostdoc/finalBGS/bgs_complete_body_reader_edition.pdf`.

Preserved baseline: TeX SHA-256
`e0cd4e6281a8d2811e4e34065293d40b40fb2a5c1c92dc454e472568a8c48e31`;
PDF SHA-256
`82f4dd53cd557e1e0556cdc968664f45c5679ffd28577593841a35dfb757b696`;
371 rendered pages; 140,429 whitespace-delimited TeX words. The baseline and
all preceding candidates are immutable.

Template release and source commit: `2026-07-27.1`, copied from
`/home/chakwong/python/claudecodex` commit
`8c14517a8509afa9cfa57025f41fd648666b1461`. Because the source template
directory is untracked, the five copied file hashes are the exact binding.

Canonical scholarly standard: `scholarly-standard.md` in this directory.

Canonical review rubrics: `review-and-reader-rubrics.md` in this directory.

Canonical tool reference: `tool-roles-and-integrity.md` in this directory.

Scientific base profile: `structural`

Synthetic-closure modifier: `false`. The report discusses synthetic and
counterfactual checks as evidence but is not proposing a new synthetic closure
program in this writing lane.

Implementation-bearing modifier: `true`

External format, rubric, deadline, and decision authority: book-class LaTeX and
PDF; the committee needs a self-contained scientific explanation; the PI is
the final reader and decision authority; no publication deadline is bound.

Shared-worktree or publication boundaries: work only in the new BGS candidate
and this program directory. Do not edit earlier candidates, protected M7/H7
artifacts, audit-replicate files, scholarly harnesses, or other agents' lanes.
No publication or scientific implementation is authorized.

Declared template deviations: The package says “proposal,” but this binding is
a committee monograph. The transformation, scholarship, equation exposition,
reader, and integrity rules apply unchanged. The final request is a scientific
verdict rather than funding approval.

Status: `method_qualified_remaining_parts_in_progress`

Scientific implementation authorized: `false`

Program review: `PASS_AFTER_REVISION`, recorded in
`../scholarly_template_long_document_recomposition_upgrade_2026_07_27.md`.
The plan was revised to bind the 371-page baseline, close the addition-only
loophole, and add difficult-chapter and complete-Part stops before scaling.

Read the package
[`README.md`](README.md), the applicable modules in
[`scholarly-standard.md`](scholarly-standard.md), and the selected reads in
[`review-and-reader-rubrics.md`](review-and-reader-rubrics.md) before executing
this program. Use [`tool-roles-and-integrity.md`](tool-roles-and-integrity.md)
only when its tools answer a named question in this program. If this copied
file no longer sits beside those references, replace the links with bound
project paths before execution.

### Choose the transformation class

- **`new_document`:** use all phases and let the narrative prototype discover the
  architecture.
- **`augmentation`:** name the material being added and do not describe the
  inherited body as rewritten. Regress the complete route affected by the
  addition.
- **`bounded_repair`:** bind the complete proposal, diagnose the affected reader
  and scholarly dimensions, and execute the smallest phases that can repair
  them. Reuse current evidence only when it binds the same body version. A
  local repair that changes the claim spine, running example, terminology, or
  conclusion requires a complete-document regression.
- **`section_reconstruction`:** rebuild each named section from its reader job
  while preserving protected intellectual objects. Qualify the method on a
  representative difficult section and its containing multi-section unit
  before applying it to every declared section.
- **`whole_document_recomposition`:** read and map the complete baseline, then
  re-author its body as one cumulative argument. Preserve useful scholarship,
  derivations, examples, evidence, and necessary boundaries, but do not make
  inherited prose or order load-bearing by default. A new introduction,
  transitions, summaries, or boxes around substantially unchanged body prose
  is `augmentation`, not whole-document recomposition.

For reconstruction or repair, record what the existing document already does
well. Do not make every sentence new merely to demonstrate activity, but do
not use that principle to protect opaque prose from diagnosed reconstruction.
The transformation class must agree with the measured artifact delta.

## 2. Define the Reader Coalition

A proposal normally circulates among people with different training and
responsibilities. Do not nominate one reader whose needs erase the others.
Instead, define what everyone should learn together and where specialists need
to go deeper.

| Reader group | What brings them to the document? | Shared understanding they need | Specialist exit depth | Decision or challenge they should be able to make |
| --- | --- | --- | --- | --- |
| Chemist/physicist committee member | A scientific audit outside their field. | Why QE is puzzling, why a model is needed, how the mechanism is constructed, and why the verdict follows. | Equations, limiting cases, and evidence experiments. | Decide whether the diagnosis is understandable and scientifically earned. |
| Macroeconomist | A reconstruction of the BGS model and result. | The same story plus source provenance and candidate branches. | Source-led derivations and literature alignment. | Challenge model interpretation, notation, timing, or source fidelity. |
| Quantitative/empirical reviewer | A structural and computational claim. | The claimed target, actual computed objects, observation path, and lower-bound logic. | Filtering, likelihood, OBC, posterior, and replication evidence. | Distinguish valid results, hard vetoes, and open evidence. |
| Scientific implementer | A model that should map to pydsge and Dynare. | What each equation does and how objects pass between blocks. | Equation-to-code, units, transformations, and tests. | Identify where implementation would require an unmade scientific choice. |
| PI/committee decision owner | A defensible verdict on BGS. | The complete causal and evidentiary journey. | Technical archive when a challenge requires it. | Accept, reject, or request repair of the committee report. |

Freeze the coalition's common ground:

- **entry floor:** calculus, constrained optimization, probability, dynamical
  systems, and scientific modelling; no macroeconomics or DSGE vocabulary;
- **shared destination:** the reader can explain how QE may alter bank balance
  sheets and spreads, how those changes propagate to investment, inflation,
  and consumption at the lower bound, which BGS equations or implementations
  obstruct a unique reconstruction, and why the current verdict follows;
- **decision:** whether the BGS committee report's scientific diagnosis and
  evidence boundaries are understandable and defensible;
- **shared conceptual route:** concrete QE problem -> smallest economic model ->
  literature-grounded household/firm/bank mechanism -> lower-bound path -> BGS
  reconstruction -> computational experiments -> verdict;
- **specialist routes:** source-led derivations, equation-to-code mappings,
  replication details, and retained provenance follow the shared route and
  deepen named questions; and
- **rejoining point:** every technical route returns to what it changes about
  the three-sign BGS result and the committee verdict.

The front route is an ordinary introduction only. It must not be visually or
structurally presented as an alternate report, a substitute executive summary,
or evidence that the later body has been rewritten. It will be finalized after
the body so its promises match what the chapters actually teach.

A reading-route box may guide specialists, but the opening, claim spine,
running example, and conclusion belong to everyone. Do not write several
loosely connected mini-proposals for several audiences.

## 3. Preserve the Intellectual Capital

Bind every prior proposal, long document, model note, literature review,
result, code path, and failed rewrite that contains useful intellectual work.
Do not assume that a shorter or newer document supersedes a mature original.

| Artifact | What it contributes | Authority and known limits | Path/version/hash |
| --- | --- | --- | --- |
| Original D447 committee report | Complete mature intellectual baseline and development evidence. | Known very poor readability, typos, notation and mathematical problems; not acceptable prose. | `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex` |
| Current 371-page candidate | Fuller foundation, derivations, reader routes, reconstruction, evidence, and archives. | Materially better than the 36-page regression, but prior measurement found only 0.12% inherited source words changed and 5.95% added; augmentation is not accepted as recomposition. | Bound TeX/PDF and hashes above. |
| Current rewrite plan | Complete-body diagnosis and prior attempted execution. | Useful history; its completion claim is rejected by the measured body delta. | `../bgs_complete_main_body_readability_rewrite_2026_07_27.md` |
| Source and mathematical materials already integrated | GK, SW, OccBin/OBC, BGS, pydsge, Dynare, replication and ambiguity evidence. | Preserve source and inference boundaries; do not treat code as oracle. | Current baseline bibliography, equations, appendices, and project artifacts. |
| Failed and partial reader editions | Evidence about compression, front-route augmentation, and local repair failure. | Historical diagnostics only; none is the baseline or accepted report. | Sibling directories under `docs/AIpostdoc/finalBGS/`. |

Create a protected-intellectual-object map. Give every substantive unit from
the starting corpus an intellectual disposition:

| Source unit | Protected question, claim, equation, derivation, source, evidence, example, ambiguity, or necessary boundary | New narrative role | Destination | Intellectual disposition and reason |
| --- | --- | --- | --- | --- |
| Opening QE and three-sign puzzle | Phenomenon, stakes, and running scientific question. | opening and return point | ordinary introduction, Part I, Part VI | Preserve and strengthen; remove duplicate alternate openings. |
| GK/SW/OBC foundation equations | Literature-grounded mechanism and derivation order. | foundation and causal mechanism | Parts II--III | Preserve source order where it teaches; expand compressed reasoning. |
| BGS Appendix C reconstruction | Model primitives, linearized rows, timing, units, candidate branches. | scientific object under audit | Part IV | Preserve every substantive row; recompose explanation and order around reader dependencies. |
| Filtering, likelihood, posterior, implementation, and replay evidence | Distinct experiments answering distinct questions. | evidence ladder | Parts IV--V | Preserve results and limits; explain relevance; demote process archaeology. |
| BGS ambiguity and error verdict | Capital timing, discount factor, entrant base, liquidity, bond return, post-C.96 closure, and OBC exactness. | claim and verdict | Parts IV and VI | Preserve branches and direct classifications; make causal consequences intelligible. |
| Development history and audit records | Provenance for how the package evolved. | optional provenance only | sidecar or technical archive | Relocate from public spine unless needed for a scientific inference. |

Create a separate prose-disposition map for inherited body text:

| Body unit | Diagnosed reader job or failure | Planned architecture | Prose disposition | Reason, especially for retention |
| --- | --- | --- | --- | --- |
| Front routes and repeated invitations before Part I | Multiple competing entries obscure which introduction is canonical. | One ordinary introduction with one promise. | `recompose` and `remove_exact_duplication` | Front matter must not substitute for body rewriting. |
| Parts I--III explanatory body | Concepts and derivations often arrive after terminology or repeat in later ladders. | Cumulative learner dependency chain. | `recompose` | Retain equations and source logic, not opaque paragraph order. |
| Chapter 7, Applied ZLB And BGS-Near Bridge | Filtering explanation repeats; governance language intrudes; chapter expands from bridge into full Appendix C; equation meaning and narrative return are uneven. | One path from unobserved state to lower-bound/QE mechanism to the BGS receiving rows. | `replace`/`recompose` | Representative difficult pilot; every section is in scope. |
| Chapters 8--9 and Part IV cross-checks | Dense row ladders and branch ledgers can displace the scientific question. | Candidate construction and consequences, earned from Chapter 7. | `recompose` | Part IV forward test after pilot qualification. |
| Part V implementation/evidence body | Software and artifact chronology competes with scientific experiment sequence. | One evidence question per experiment. | `recompose`/`relocate` | Code matters only through the scientific object it tests. |
| Part VI, archives, and development record | Verdict is followed by large duplicate archives and another development narrative. | Strong conclusion, then clearly subordinate reference material. | `recompose`/`relocate`/`remove_exact_duplication` | Preserve intellectual material without creating a second report after the verdict. |

Intellectual-content preservation does not imply prose preservation. In a
reconstruction unit, `replace` or `recompose` is the default for diagnosed
opaque prose. `retain_exceptionally` requires a concrete reader-facing reason;
convenience, age, length, or mathematical density is not such a reason.

The map is a safeguard, not the outline. Source order does not determine story
order. A narrow first model may organize the explanation without erasing the
larger research program.

### Scale and density sanity check

Do not assume that a mature long document should become a short one. Record the
scale of the intellectual baseline and the space needed to teach it:

| Artifact or destination | Pages/words | Major concepts, examples, and mechanism-bearing displays | Reader job | Planned treatment and space |
| --- | --- | --- | --- | --- |
| Mature 371-page baseline | 371 pages; 140,429 TeX words | QE puzzle, foundations, lower-bound solution, BGS reconstruction, implementation, evidence, verdict, archives | Complete intellectual baseline, not accepted prose | Preserve intellectual scale; recomposition may expand derivations and should not repeat the 36-page collapse. |
| Ordinary introduction | To be set by completed body, not a fixed page target | Phenomenon, stakes, smallest model, route, question | Invite the mixed panel into Part I | One introduction only; no alternate prominent front report. |
| Main explanatory Parts I--VI | Expected to remain the majority of the report and may expand | Concepts, literature, derivations, BGS mechanism, evidence, verdict | Teach the complete scientific journey | Replacement-first, dependency ordered, no compression target. |
| Technical archive and sidecars | Retain all nonduplicative intellectual evidence | Coefficients, source concordance, code, detailed diagnostics, provenance | Permit specialist challenge without breaking the public spine | Relocate and de-duplicate; do not erase substantive evidence. |

A large unexplained reduction is a failed common-sense check, not evidence of
clarity. Reduction is justified by exact duplication, superseded material, or
material outside the proposal's declared purpose. Teaching a simple case,
restoring prerequisites, interpreting equations, and connecting chapters may
make the new document longer. External page limits require deliberate layering
or a shorter claim, not denser prose.

### Artifact-transformation ledger

For any transformation other than `new_document`, bind the baseline and
candidate bodies and record the distribution of the change. Use the best
available reproducible method and explain its limitations.

| Unit | Inherited words retained | Inherited words replaced or removed | Words added | Paragraphs materially recomposed | Blocks relocated | Sections rebuilt or reordered | Protected objects preserved | Classification |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Chapter 7 pilot | 0 inherited paragraphs pre-authorized in the new main route | 25,625 words removed from the old main-route location | 3,881 words in the new main route | All main-route paragraphs | 1 complete 25,686-word chapter | 11 sections plus 4 receiving subsections | 341/341 inherited labels and complete old chapter retained in archive | `method_qualified_for_complete_part_forward_test` |
| Complete Part IV | 0 inherited paragraphs pre-authorized in the new Chapters 8--9 route | 13,907 words removed from the old common-route location | 2,512 words in the new Chapters 8--9 route | All common-route paragraphs | 2 complete inherited chapters | Rebuilt as five branch/boundary derivations plus three experiments and verdict | 45/45 inherited labels and complete old chapters retained in archive | `method_qualified_for_scale` |
| Whole body | Authorized unit by unit after Part IV pass | | | | | | 100% reconciliation required | `in_progress_not_complete` |

These values diagnose whether the declared transformation occurred. They do
not score prose quality. A high changed-word percentage can be unreadable or
wrong; a low percentage can reveal that a claimed reconstruction was actually
augmentation. Always inspect where the change occurred.

Apply these warnings and vetoes truthfully:

- `addition_dominant_candidate`: additions carry most measured change while
  inherited body prose remains load-bearing;
- `front_matter_concentration`: change is concentrated in the abstract,
  introduction, front route, Part guides, openings, exits, or boxes;
- `transition_only_repair`: connective sentences changed while diagnosed body
  reasoning remained substantially intact;
- `inherited_prose_survival_inconsistent_with_claim`: opaque inherited prose or
  order survived without recorded reason despite a reconstruction claim.

Any of these vetoes blocks `section_reconstruction` or
`whole_document_recomposition` from passing. Reclassify the artifact or repair
the body; do not lower the evidence standard after seeing the delta.

## 4. Author the Spine Before the Table of Contents

### The live question

Complete this progression in ordinary language:

```text
concrete phenomenon, decision, or contradiction
-> why the familiar summary is insufficient
-> consequence of being wrong
-> serious competing explanations
-> exact unknown the proposal will resolve or discriminate
-> what becomes understandable, testable, or decidable
-> why this framework and evidence can do the work
```

Opening situation: A central bank has pushed its ordinary short-term interest
rate to the floor, yet the economy remains weak. It buys long-lived assets from
the market. Investment rises and inflation rises, but consumption falls. The
third movement is the surprise that the report must explain and audit.

Live question: Does the BGS model contain a coherent and reproducible mechanism
by which QE relaxes bank constraints and produces its reported investment,
inflation, and consumption responses at the lower bound?

Stakes: The answer determines whether the reported policy lesson is a property
of a well-defined economic model, one defensible restricted reconstruction, or
an artifact of ambiguous equations, measurement, implementation, or
lower-bound approximation.

Tempting account: QE buys risky assets, lowers spreads, encourages investment,
and therefore raises all components of demand.

Principal rival: At a binding lower bound, the actual and notional policy rates
separate; the associated real-return and resource-cost channels can make
consumption fall even while bank balance sheets support investment. Competing
equation readings can change whether that mechanism exists.

Proposed resolution: Build the mechanism from literature-grounded household,
firm, bank, and lower-bound blocks; reconstruct BGS as explicit candidate
models; then let derivations and distinct computational experiments determine
what is correct, wrong relative to the target, unsupported, or still not
checked.

### The claim spine

Keep the initial spine small enough to remember:

| Spine element | Declaration | What would support or overturn it? |
| --- | --- | --- |
| Main proposition | The public BGS materials support a useful restricted reconstruction and a scientifically interesting QE mechanism, but do not uniquely determine or exactly validate the claimed full BGS structural object. | A unique source/code/derivation alignment or exact structural validation would overturn the bounded verdict. |
| Supporting claim 1 | QE can affect the real economy when constrained intermediaries make asset composition matter. | A neutral balance-sheet limit or absent intermediary wedge removes this channel. |
| Supporting claim 2 | The lower bound separates notional policy desire from the actual rate used in private pricing and measurement. | A candidate that uses one rate everywhere computes a different mechanism. |
| Supporting claim 3 | Several BGS equation, timing, unit, and implementation choices generate economically distinct candidate models. | Source evidence that uniquely resolves every live branch would narrow this claim. |
| Principal rival | The published equations and available code already define one unambiguous executable model and the observed replays establish the structural QE result. | Exact same-object mapping and structural OBC validation would support it. |
| Running example | One binding period: actual rate pinned, negative notional rate creates a shortfall, QE purchases alter asset composition and bank capacity, investment rises, resource and real-return effects can lower consumption. | It is a teaching slice, not a solution of the full estimated dynamic model. |
| Final request | Accept the bounded scientific verdict only if the complete derivation and evidence path is understandable; otherwise identify the first unresolved scientific link. | PI/committee judgment after the final rendered read. |

State the useful claim before its boundary. Readers should first understand
what the proposal lets them learn or do; then give the assumptions, evidence
class, and limit that make that claim honest. Do not open with a catalogue of
everything the work does not establish.

### Belief changes

Build the document as a sequence of reasons to revise an explanation:

| Turn | What the reader plausibly believes on entry | Case, evidence, or formal object that creates pressure | What the reader can now see | Question that makes the next turn necessary |
| --- | --- | --- | --- | --- |
| 1 | Asset purchases are a technical central-bank operation. | The investment-up, inflation-up, consumption-down BGS result. | QE raises a concrete causal puzzle with policy stakes. | How can buying assets affect real decisions at all? |
| 2 | If the central bank swaps assets, private portfolios simply reshuffle. | Constrained banks and household direct holdings. | Scarce intermediary net worth makes the identity of the holder matter. | How does a balance-sheet wedge reach investment, prices, and consumption? |
| 3 | A financial wedge can be appended to a standard macro model. | GK and SW source-led household, firm, price, wage, and resource derivations. | The financial wedge needs a complete propagation carrier. | What changes when the normal policy rate cannot fall? |
| 4 | The lower bound is just `max(0, rate)` at each date. | OccBin and efficient spell-consistency logic. | A lower-bound regime is an expected path with distinct actual and notional rates. | How are hidden states and the spell inferred from data? |
| 5 | A filter can make the complete BGS object executable. | BGS Appendix C, candidate branches, measurement and code alignment. | Filtering is conditional on a defined candidate; it cannot resolve ambiguous economics. | Which candidate and which published results survive distinct checks? |
| 6 | Replayed figures or finite likelihoods validate the structural claim. | Same-surface, posterior, author-output, and exact OBC checks. | Each computation answers a narrower question; the full object remains underdetermined. | What is the strongest direct committee verdict? |

Every major section must earn its place in this chain. A section that can be
removed or swapped without changing the argument probably belongs elsewhere or
has not yet been given a narrative role.

### Voice and reading experience

Choose a human voice rather than accepting generic institutional prose:

- **relationship to the reader:** a patient investigator reasoning alongside a
  scientist from another field, never pretending that macro vocabulary is
  common knowledge;
- **desired movement:** curiosity -> recognition through a small model ->
  complication -> insight -> bounded confidence -> committee decision;
- **qualities to preserve:** candid, concrete, patient, gently humorous,
  intellectually generous, and exact;
- **qualities to remove:** defensive, bureaucratic, repetitive, dry,
  legalistic, and portentous;
- **moments of intellectual pleasure:** the “two rates with two jobs” reveal,
  the balance-sheet seesaw, the consumption sign reversal, and simple unit
  checks that catch sophisticated-looking mistakes;
- **sentence and paragraph rhythm:** alternate derivation steps with short
  interpretations, examples, sign checks, and returns to the QE question; and
- **read-aloud target:** the ordinary introduction, every chapter entry and
  exit, the prose after decisive displays, and the final verdict.

## 5. Write the Narrative Prototype First

Before building large ledgers or completing every technical branch, write a
two-to-four-page prototype of the reader's journey. Use only claims already
known to be supported, clearly mark research hypotheses, and insert targeted
source or derivation questions where support must be checked. Early prose is
not permission to invent evidence.

The prototype should normally contain:

1. the opening situation and why it matters;
2. the tempting explanation;
3. the observation or reasoning that makes it inadequate;
4. the proposed idea in words, using the running example;
5. the first useful implication;
6. the strongest rival or reason for doubt;
7. the evidence or analysis that could discriminate;
8. the larger payoff if the program succeeds; and
9. the final request in provisional form.

Use little or no new notation. Where mathematics is indispensable, move from
case to verbal relation to symbols to equation to interpretation. Explain why
the object is needed before naming it. Let the prototype expose missing
sources, concepts, examples, and derivations; those findings feed the next
verification pass.

Prototype path/version: the opening scientific route in the frozen baseline is
evidence that the story can be told, but it is not accepted as a substitute
body. The operative prototype is the claim and teaching spine bound above and
will be tested first through the Chapter 7 pilot.

Prototype cold questions:

- Can a reader retell the problem, rival explanations, proposed resolution,
  and payoff without reciting headings?
- Does the running example teach the actual research problem rather than a
  convenient neighboring problem?
- Where does the reader first want evidence or formal precision?
- Where does the reader encounter a term, symbol, or assumption before needing
  it?
- Would a colleague voluntarily read the next page? Why or why not?

Do not advance merely because the prototype exists. Repair it until the story
is coherent enough that additional scholarship has somewhere meaningful to
enter.

### Turn the prototype into a connected architecture

Derive the table of contents from the prototype and belief changes, not from
the source inventory or standard modules. The introduction is a narrative
invitation: it develops the problem, stakes, proposed insight, and route using
prose, the running example, and only the simple mathematics the story needs.
It is not a compressed technical chapter or a list of work packages.

Build this backstage continuity map before expanding the draft:

| Section or chapter | Question inherited from the preceding section | Promise made on entry | Example, evidence, or object that answers it | Reader's exit understanding | Remaining question that makes the next section necessary | Later payoff or return link |
| --- | --- | --- | --- | --- | --- | --- |
| `<opening>` | | | | | | |
| `<next section>` | | | | | | |

Every row must contribute to the claim spine. The opening of a section recalls
the live question, not merely the previous heading. The ending states what has
changed and creates the need for the next move. Technical detours and appendices
must say which main-text question they deepen and where the reader should
return. Inspect transitions across chapter and Part boundaries, not only within
sections.

Write the title and abstract after complete Version 0 exists. They should
express the final story and claim hierarchy, rather than freezing an early
technical inventory that the body then struggles to follow.

## 6. Select the Scholarly Obligations

Use the profile table in the package `README.md`. Bind each selected module to
the proposal section where its result will reach the reader. A sidecar alone
does not satisfy a reader-facing claim.

| Standard module | Applies? Why? | Proposal destination | Supporting artifact or source | Open decision |
| --- | --- | --- | --- | --- |
| [Claims and evidence](scholarly-standard.md#standard-claims) | | | | |
| [Sources and competitors](scholarly-standard.md#standard-sources) | | | | |
| [Model and mathematical closure](scholarly-standard.md#standard-model) | | | | |
| [Synthetic closure](scholarly-standard.md#standard-synthetic-closure) | | | | |
| [Data, measurement, and identification](scholarly-standard.md#standard-identification) | | | | |
| [Estimation, uncertainty, and comparison](scholarly-standard.md#standard-estimation) | | | | |
| [Counterfactual and value](scholarly-standard.md#standard-counterfactual) | | | | |
| [Implementation traceability](scholarly-standard.md#standard-implementation) | | | | |
| [Feasibility, ethics, and delivery](scholarly-standard.md#standard-feasibility) | | | | |
| [Assumptions and defaults](scholarly-standard.md#standard-assumptions-and-defaults) | | | | |
| [Equation exposition](scholarly-standard.md#standard-equation-exposition) | | | | |
| [Navigation and preservation](scholarly-standard.md#standard-navigation-and-preservation) | | | | |

An inapplicable module receives one precise boundary here, not repeated `N/A`
statements throughout the proposal. The standard's independent evidence
dimensions, direct claim language, and vocabulary firewall apply across all
profiles; they are not optional modules to be traded away.

## 7. Execute the Alternating Authoring Program

The phases alternate composition and verification. Research should answer a
question raised by the story; the resulting evidence must then change the
reader-facing draft. Do not complete all governance artifacts first and hope a
human voice appears at the end.

### Mandatory method qualification for reconstruction

Before scaling `section_reconstruction` or
`whole_document_recomposition`, execute this forward test in order:

1. select a representative difficult chapter or section before drafting and
   explain why it combines the document's real narrative and technical burdens;
2. diagnose it in context and recompose it replacement-first;
3. build the complete artifact and run a low-context reader test on the
   affected pages and handoffs;
4. repair the same chapter or section rather than compensating elsewhere;
5. recompose the complete containing Part or equivalent multi-section unit;
6. build again and run a second low-context reader test plus protected-content
   reconciliation; and
7. authorize scale only after both levels pass.

Bind the test before execution:

| Field | Declaration |
| --- | --- |
| Difficult pilot and why representative | Chapter 7, `Applied ZLB And BGS-Near Bridge`, from Part IV entry through its handoff to Chapter 8. It combines filtering, lower-bound spell logic, actual/notional rates, QE scaling, source-led Appendix C reconstruction, long derivations, BGS notation, measurement, shocks, candidate diagnostics, source boundaries, and implementation implications. |
| Low-context reader and frozen questions | Technically trained chemist/physicist with calculus and modelling but no macro background. Use the twelve cold-reader questions in the frozen rubric, plus: explain why filtering is needed only after the economic candidate is defined; derive the actual/notional-rate split; follow one QE purchase into bank capacity; identify the first live BGS ambiguity. |
| Complete-Part or multi-section forward test | All of Part IV, from its guide through `Scientific Cross-Checks And Current Verdict` and the handoff to Part V. |
| Protected intellectual objects | All Chapter 7 equation labels, citations, source meanings, lower-bound and filter distinctions, Appendix C row families, examples, candidate branches, measurement/unit boundaries, and chapter handoffs; detailed ledger in `chapter_7_protected_objects_and_confusion_map.md`. |
| Transformation diagnostics | Token and paragraph alignment between the frozen baseline and candidate, changed-text distribution by section, heading/order comparison, retained/replaced/added counts, protected-label/citation/reference reconciliation, and rendered-page inspection. Metrics can veto a false recomposition claim but cannot pass readability. |
| Scale stop | `no scaling before two passing reader and integrity gates` |

Preserve failed pilots, rendered artifacts, reader findings, and measured
deltas. Use exactly one method outcome:

```text
method_qualified_for_scale
method_requires_revision
method_rejected_for_this_document
```

A pilot that reads well only because it is unusually easy, an opening, or a
summary does not qualify the method for the difficult body.

### Replacement-first reconstruction loop

For every reconstruction unit, use this loop:

```text
diagnose the body failure in context
-> freeze protected intellectual objects
-> draft the reader's question-and-dependency architecture
-> replace or materially recompose the diagnosed body
-> stage and interpret equations and evidence
-> reconcile claims, sources, notation, mathematics, examples, and boundaries
-> rebuild the complete artifact
-> inspect rendered pages and both handoffs
-> run the low-context reader regression
-> update the transformation ledger and truthful class
```

Do not begin by keeping the old paragraphs and inserting connective prose
around them. Reuse a passage only after deciding that it already performs the
new reader job and recording why it survives.

A counted execution round must contain all five of these elements on the same
candidate: an anchored diagnosed body failure, actual body reconstruction,
protected-content reconciliation, complete rebuild/rendered readback, and a
reader regression. Planning, rereading, confusion maps, ledgers, source
collection, compilation alone, terminology-only edits, transition-only edits,
and front-matter additions are useful activities but are not rewrite rounds.

### Phase 0: Preserve and diagnose

- bind the corpus and baseline artifact;
- read the current proposal or relevant source document in order;
- map useful content, promises, contradictions, abrupt transitions, undefined
  notation, and unsupported claims; and
- identify what the current document makes a reader feel, infer, and miss.

Output: preservation map and an anchored confusion map.

Pass when: no substantive source unit is silently lost and the diagnosis names
reader-facing problems rather than only counts or style flags.

### Phase 1: Find the story

- define the reader coalition, common destination, and specialist exits;
- freeze the live question, claim spine, running example, and voice brief;
- write and repair the two-to-four-page narrative prototype;
- derive the connected section/chapter architecture from the repaired
  prototype; and
- identify the first source, example, derivation, or measurement questions the
  story genuinely needs answered.

Output: a readable narrative prototype and a short question-led research list.

Pass when: a prepared stranger can explain why the problem matters, what the
proposal claims can be done, the strongest rival, and what evidence is needed
next.

### Phase 2: Test the intellectual foundation, then rewrite

- inspect primary technical sources for the opening phenomenon, main claim,
  closest competitors, and proposed discriminant;
- compare a transparent baseline, the strongest current baseline, the smallest
  proposed account, and at least one serious richer challenger;
- distinguish source result, local derivation, hypothesis, and open question;
- revise the claim spine where the evidence demands it; and
- rewrite the prototype so the source work changes the explanation rather than
  appearing as a literature inventory.

Output: source/candidate foundation and narrative prototype Version 2.

Pass when: the attractive story survives fair competition and every material
source finding has changed the proposal or has a specific non-use reason.

### Phase 3: Teach the mechanism, then verify it

- expand from the running example to the smallest general formulation;
- introduce one conceptual burden at a time;
- define notation at first need and interpret every mechanism-bearing display;
- complete the applicable model, mathematical, observation, identification,
  estimator, and counterfactual modules of the scholarly standard;
- test decisive equations, limiting cases, observational equivalence, and
  target-versus-computed-quantity claims; and
- repair both the technical exposition and any earlier prose affected by the
  result.

When the synthetic-closure modifier applies, also:

- crosswalk the current scientific target against inherited DGP, solver,
  likelihood, estimator, and recovery assets before reusing them;
- distinguish a static DGP from an MDP or dynamic game in the reader-facing
  argument;
- specify the exact finite case, generator/solver, truth-to-observation map,
  independent scoring route, identification screen, recovery evidence, and
  adversarial worlds in scientific dependency order; and
- state which failure would reject a contract, implementation, numerical
  method, estimator, candidate mechanism, or broader research direction.

Output: mechanism and evidence chapters plus bounded derivation/check records.

Pass when: a learner can climb from the simple case to the formal object, and a
specialist can identify assumptions, support, source, target, and open limits
without finding that the example silently became the general model.

### Phase 4: Build the complete proposal, then test the research program

- integrate contribution, evidence plan, fair comparators, falsification,
  feasibility, data access, ethics, resources, ownership, milestones, and
  deliverables into the same argument;
- for an implementation-bearing proposal, freeze the reference case and map
  equations to data, modules, parameters, diagnostics, and tests;
- state unresolved human and scientific decisions once, where they affect the
  proposed route; and
- write a complete Version 0 whose conclusion returns to the opening and makes
  the final request; then write the title and abstract from that complete
  argument.

Output: complete rendered Version 0 and the minimum supporting sidecars needed
to verify it.

Pass when: the proposal can be circulated as a whole argument and its promised
work is feasible under declared access, resources, review, and scientific
boundaries.

For a synthetic-first proposal, actual-data access may be an explicitly later
boundary rather than the immediate feasibility gate. The proposal must still
state what future empirical work would require, but its next request should be
the smallest synthetic object that can invalidate or earn the proposed route.
Synthetic feasibility must cover the needed specifications, independent
checks, compute, uncertainty, and artifacts; it must not be described as
institutional or empirical feasibility.

### Phase 5: Perform the complete author repair loop

Use the six author reads in
[`review-and-reader-rubrics.md`](review-and-reader-rubrics.md#author-reads).
Compile or render a fresh artifact before each read. Read from the opening to
the conclusion, record the experience before editing, repair the canonical
proposal, and recheck every source, equation, table, or downstream claim
affected by the repair.

After **every** read, answer both material questions:

1. Have all useful materials in the preserved corpus been included, given a
   deliberate destination, or excluded for a defensible reason?
2. What additional source, example, diagram, derivation, counterexample,
   empirical fact, explanation, or implementation detail should be found or
   created to make the story easier to follow or more persuasive?

New material is not automatically better. Add it only when it closes a named
reader need or scholarly gap, and update the preservation/source map so its
role is visible.

Pass when: all six reader positions have produced a substantive whole-document
read, material repairs have been regressed, and any body change in the final
scheduled read has triggered one additional complete read.

For reconstruction, add a seventh, separate scaffolding-removal read. Search
the rendered body for planning language, gates, ledgers, phase narration,
reader-route duplication, repeated previews, administrative nonclaims, and
audit history that has escaped into the public story. Preserve necessary
scientific provenance and inferential boundaries, but make the reader encounter
the phenomenon, derivation, evidence, and consequence rather than the process
used to manage the rewrite.

The difficult-unit reader gate, complete-Part reader gate, and final
whole-document reader gate are distinct. A later gate cannot retroactively
replace an omitted early gate, and an early pass cannot certify the whole
document.

### Phase 6: Obtain independent review and a human decision

Select a real reader coalition using
[`review-and-reader-rubrics.md`](review-and-reader-rubrics.md#independent-readers).
Give readers the rendered proposal, not the author journal. Collect their
unaided retellings and specialist findings before explaining author intent.

Repair material findings in the proposal, rebuild it, and perform another
complete author read. Only actual independent readers can satisfy independent
reader states; only the named authority can accept the proposal.

Output: repaired proposal candidate, independent findings, and explicit human
decision or pending questions.

## 8. Keep the Process Backstage

The main proposal should normally use the language of the subject: people,
decisions, mechanisms, evidence, uncertainty, and consequences. Words such as
`gate`, `ledger`, `artifact`, `status`, `disposition`, `workflow`, `contract`,
`phase`, `validation`, and `governance` belong in this program or a technical
appendix unless they name a real scientific or institutional object.

Before circulating, search for backstage vocabulary in the reader-facing
document. For each occurrence, keep it only if it is the clearest subject-matter
word. Rewrite process narration as an affirmative account of what the research
learns, tests, or makes possible.

Qualifications remain necessary. Place them after the reader understands the
claim they qualify, close to the evidence or assumption that creates the
boundary. Do not use nonclaims as opening scenery or as a substitute for a
careful positive claim.

## 9. Skeptical Audit Before Execution

Review this filled program before executing it. Revise the program if any
answer is material:

- Is the preserved baseline incomplete, stale, or biased toward the shortest
  recent rewrite?
- Does the planned length pass a common-sense comparison with the scale of the
  useful baseline, or has density been mistaken for clarity?
- Could the running example teach a neighboring problem rather than the actual
  research question?
- Could a favored method win because no serious rival was allowed to explain
  the same evidence?
- Could source retrieval or citation volume be mistaken for technical reading
  and claim support?
- Could the narrative prototype sound convincing because its central claim is
  still unsupported or because contrary evidence was omitted?
- Could the profile omit measurement, identification, mathematics, ethics, or
  implementation detail needed by an actual claim?
- Could the specialist routes fragment the proposal into incompatible stories
  or conclusions?
- Does every section inherit a real question, answer it, and create the next
  question, including across chapter and Part boundaries?
- Could a table, journal, tool report, clean build, or number of reads appear to
  pass while the reader-facing proposal remains unchanged?
- Could additions around old prose be mislabeled as reconstruction because the
  preservation map protects sentences rather than intellectual objects?
- Is measured change concentrated in front matter, guides, openings, exits,
  transitions, summaries, or boxes while opaque body paragraphs survive?
- Does a representative difficult-unit pilot and complete-Part forward test
  occur before scaling, with stop conditions and failed artifacts preserved?
- Does the planned transformation ledger diagnose the declared class without
  being promoted into a readability score?
- Does the round count require actual body reconstruction, reconciliation,
  rendered readback, and reader regression on the same candidate?
- Could inherited defaults, convenient data, or available software silently
  determine the scientific question?
- Could an inherited generator, solver, likelihood, or recovery result pass
  while computing a predecessor's target rather than the current proposal?
- If synthetic closure is claimed, do exact/scoring checks precede optimization,
  identification precede recovery, and candidate failure remain distinct from
  research-direction failure?
- Is a one-episode DGP being mislabeled as an MDP without a recursive state,
  transition kernel, reward, horizon, and policy semantics?
- Are there stop, repair, and redirection conditions for unavailable evidence,
  invalid mathematics, nonidentification, infeasible data, or an unfair
  comparison?
- Does every planned command or sidecar answer a named authoring or scholarly
  question, and will its result reach the proposal?
- Has operational machinery merely been moved to another file while still
  controlling the prose?

Record the strongest way this program could produce an impressive but weak
proposal: The report could grow longer and friendlier because new motivation,
roadmaps, examples, transitions, and caveats are added, while the inherited
140,000-word body, equation order, repetitions, and opaque paragraphs remain
load-bearing. It would compile, preserve every object, and perhaps look busy,
yet still force the committee to reverse-engineer the scientific story.

Recorded audit and revisions:
`../scholarly_template_long_document_recomposition_upgrade_2026_07_27.md`.
The audit rejected an undifferentiated whole-report pass, split intellectual
and prose preservation, preselected a difficult chapter, added a complete-Part
forward test, froze augmentation vetoes, and made human comprehension distinct
from transformation metrics.

Audit verdict: `pass for template binding and Chapter 7 pilot; stop before
complete-Part or whole-document scale unless the preceding reader and integrity
gate passes`.

## 10. Working Records and Completion

Keep only records that preserve reasoning or support a claim. Compatible
records may be consolidated:

- the copied authoring program;
- canonical proposal source and rendered artifact;
- content-preservation and source/claim map;
- protected-intellectual-object map and prose-disposition map;
- artifact-transformation ledger and method-qualification record when
  inherited prose is changed;
- notation/model/measurement record when the profile needs it;
- author-read journal;
- independent-reader findings; and
- final execution review and decision.

### Final deterministic checks

Before the last complete read and again after final repairs:

- build with the repository's canonical command;
- check citations, references, duplicate labels, unresolved placeholders,
  malformed tokens, and unused numbered equations;
- inspect warnings and overfull or underfull rendered material;
- extract ordered text and verify page count and page order;
- inspect changed pages and structurally dense pages at normal resolution;
- refresh any whole-document inventory against the exact final source/PDF;
- verify baseline and candidate hashes and compare the reader-facing body; and
- confirm that every internal reading route and cross-reference reaches its
  intended destination.

These checks can expose concrete defects. Their success cannot certify prose,
scholarship, mathematical truth, source fidelity, or acceptance.

An author-read journal entry should capture:

```text
Reader position and proposal version
Where curiosity rose
Where attention fell
What seemed clear but was later contradicted
What required rereading
What the document taught or failed to teach
Reader-facing repairs made
Claims, sources, equations, examples, and downstream passages rechecked
Useful preserved material still missing or deliberately excluded
Additional material worth finding or creating, and the reader need it serves
Unresolved questions
```

Use direct completion states:

```text
program_review_failed
narrative_prototype_written
foundation_incomplete
complete_version_0_written
author_repaired_draft
addition_dominant_candidate
front_matter_concentration
transition_only_repair
inherited_prose_survival_inconsistent_with_claim
method_requires_revision
method_rejected_for_this_document
method_qualified_for_scale
whole_document_candidate_pending_human_reader_verdict
synthetic_closure_program_reviewed
independent_review_in_progress
proposal_candidate_repaired
human_accepted_proposal
```

`author_repaired_draft` means that all selected scholarly modules have direct
verdicts and the six author reads are current. It does not mean that a human
reader accepted the document. `proposal_candidate_repaired` means that actual
independent findings were repaired and followed by a complete regression read.
Scientific code or consequential experiments still require their own reviewed
plans and evidence standards.

The final execution review leads with the proposal's result, not the process:

1. main proposition, strongest contribution, and requested decision;
2. exact completion state and pending human decisions;
3. what useful prior material was preserved, moved, corrected, or deliberately
   excluded;
4. what new material was found or created and why it improved the explanation;
5. direct verdicts for applicable scholarly modules;
6. independent reader findings and repairs;
7. strongest remaining defect and the evidence that would resolve it;
8. rendered/build/reference checks and bound versions; and
9. claims the current evidence does not support.

After acceptance, keep proposal and implementation bidirectionally linked. If
new data, code, derivation, or review changes the model, observation law,
estimand, counterfactual, comparator, evidence threshold, or claim, repair the
reader-facing proposal rather than letting a side artifact become the silent
scientific authority.
