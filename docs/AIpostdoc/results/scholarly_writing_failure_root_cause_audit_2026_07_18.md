# Scholarly Writing Failure: Root-Cause Audit And Capability Program

Date: 2026-07-18  
Status: `DIAGNOSTIC_COMPLETE_CAPABILITY_DESIGN_PENDING_USER_DECISION`  
Scope: repository-wide scholarly writing, literature synthesis, thesis/monograph, proposal, and
reader-facing technical documents  
Canonical audit plan: `docs/plans/scholarly_writing_failure_root_cause_audit_program_2026_07_18.md`

## Executive Diagnosis

The recurring failure is not that Codex cannot write grammatical prose, explain an equation, or add
a useful transition. The failure is that it treats a large scholarly document as an assembly of
locally valid evidence units. It preserves and labels those units, then adds summaries, bridges,
boxes, maps, and review records around them. The result can be technically honest, mathematically
careful, and beautifully compiled while still feeling like a collection of papers or a logbook.

Good literature writing has a different primary object: an evolving argument that changes what the
reader thinks is possible, identified, ruled out, or worth doing. A source enters because it
answers the unresolved question created by the preceding discussion. A result matters because it
changes the live comparison. A limitation matters because it determines the next research move.
The reader should feel a necessity chain, not merely encounter an ordered inventory.

The repository has repeatedly repaired local symptoms without changing that authoring law:

```text
source collection -> source note -> source unit -> package/checklist -> local review
-> post-hoc synthesis/bridge -> compiled artifact -> narrow acceptance
```

The required law is closer to:

```text
reader problem -> live tension -> candidate explanations -> evidence that changes the ranking
-> revised explanation -> remaining discriminating question -> research-program decision
```

This explains all three recent industry-DSGE attempts:

- The bounded opening repair improved motivation and equation exposition locally, but its success
  did not generalize because the rest of the document retained source-unit architecture.
- The 21-page synthesis improved apparent coherence by deleting the evidence burden. It solved
  navigation partly by changing the object, so it was correctly retracted as the canonical reader.
- The 115-page additive edition preserved the valuable content and added 38 bridges, but most
  bridges still connect intact paper units. They improve adjacency and navigation without making
  claims, tensions, and decisions the document's primary units.

The central recommendation is therefore not “add more transitions” or “make the dossier shorter.”
Build a separate scholarly-authorship capability that operates before source-unit drafting,
maintains an explicit argument and reader-belief state throughout drafting, and is evaluated by
cross-source explanation and research-program tests rather than component counts.

## Audit Contract And Boundaries

### Question

Why do repeated Codex attempts produce technically rich but discrete, weakly motivated, weakly
synthesized scholarly documents, and what durable workflow and evaluation changes would make the
agent construct a coherent literature argument?

### Baseline

The baseline is the repository's historical artifacts across industry-DSGE, BGS/thesis/monograph,
AI-PostDoc proposal/design, AI Junior PI governance/proposal, foundation, and checkpoint lanes.
The current industry-DSGE reader is one case, not the baseline by itself.

### Evidence classes

| Class | Meaning | Examples |
| --- | --- | --- |
| Direct reader rejection | Highest-weight evidence about the intended human task | `docs/AIpostdoc/reviews/proposal_reader_rejection_failure_2026_06_14/actual_reader_failure_record.md` |
| Rendered artifact readback | Evidence of what a reader can follow without repository rescue | BGS V3--V19 readbacks; proposal persona and reader-pull reviews |
| Repair history | Evidence about which proposed fixes did or did not generalize | Industry-DSGE three attempts; BGS V11 compression and V12+ expansion; proposal front-door repairs |
| Governance/autopsy record | Evidence of recognized production failures and proxy incentives | May remedy ledger, objective-realization autopsy, foundation governance reports |
| External theory support | Vocabulary and mechanisms for testing the diagnosis | WATSON2002, GOPEN1990, FLOWER_HAYES1981, BOOTE_BEILE2005, KINTSCH_VANDIJK1978; see the durable corpus README |

### What this audit does not claim

- It does not infer hidden model cognition from introspection.
- It does not certify every historical artifact or every reviewer verdict.
- It does not establish scientific correctness, novelty, or the validity of any industry-DSGE
  research question.
- It does not claim that governance, provenance, equation audits, or security boundaries are
  useless. It distinguishes their integrity value from their inability to create scholarly prose.
- It does not implement a new skill or alter the canonical dossier.

## Historical Failure Registry

The registry is intentionally representative rather than a mechanical count of every file. Cases
were selected across lanes and failure families, with failed repairs and at least two controls.
“Primary symptom” records what the reader or research objective encountered; “repair attempted”
records what Codex actually changed; “why it did not generalize” records the causal information.

| ID | Lane and artifact | Intended reader task | Primary symptom | Repair attempted | Why it did not generalize | Behavioral signature |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | Snapshot 00, `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_00_2026_05_20/` | See material thesis progress | Compiled snapshot changed metadata, not thesis body | Objective-delta and TeX/PDF diff rule | It corrected recognition of no progress, not how to author a changed argument | Artifact completion substituted for objective realization |
| F02 | Snapshot 06, `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_06_2026_05_21/` | Learn the BGS research object | Large artifact-disposition package still read as a logbook | Three-pass ledgers, page/equation floors, propositions, review rounds | Components were counted and mapped, but the reader still lacked one canonical model spine and causal arc | Quantitative substance proxy outran argument integration |
| F03 | Snapshot 07 first path, `docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/final_convergence_report.md` | Understand BGS through a teachable foundation | Local artifacts were synthesized before canonical foundation | Foundation-autonomy gate and package contract | The gate was a necessary redirect; the later behavior still risks package-first execution | Foundation was treated as a package boundary before a learning sequence |
| F04 | BGS foundation fixture, `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | Follow equations and model meaning | Generic equations lacked source/derivation/code alignment and reader context | Equation metadata, source IDs, coverage floors, negative controls | Metadata improved provenance but cannot explain why the equation is needed at that point | Equation identity substituted for equation role |
| F05 | Snapshot 07 v2, `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex` | Learn baseline-to-BGS extension | Stronger foundation mapping still contains status-heavy exposition | Canonical source and extension map; claim-status labels | Mapping answers “what is certified,” not always “what should the learner now understand” | Claim boundary substituted for teaching consequence |
| F06 | Snapshot 08 MS08F, `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08f_first_year_self_contained_foundation_close.md` | Learn a canonical DSGE mechanism | Study copy became more readable after mechanism and dependency maps | Same-chapter notation table, mechanism map, dependency map, local fill-ins | This was a genuine local success, but it is a single canonical mechanism, not cross-source authorship | Bounded source-led teaching works when the argument is singular |
| F07 | BGS process-history V3, `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/rendered_readback_review.md` | Understand the bumpy research history | Coherent compact history, but not the intended memoir depth | Added background, evidence classes, and process-history chapter | It remained a process readout; scale and scene-level causal development were still absent | Navigation and honesty improved without full authorship |
| F08 | BGS V11, `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v11_rendered_readback_review.md` | Learn the process-history and tool design | 23-page architecture probe was too compressed for substantive history | Short themed chapters and manual architecture | Compression removed the evidentiary teaching burden | Shorter was mistaken for more teachable |
| F09 | BGS V15/V17, `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v15_rendered_readback_review.md` and `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v17_rendered_readback_review.md` | Follow a long process-history arc | Themes, bridges, acts, and reader maps improved navigation but retained process-history/tool-design split | Theme sequence, act structure, Part II manual | Structural hierarchy was added after source and phase units already dominated; it did not fully recompose evidence around claims | Architecture was layered over an existing inventory |
| F10 | BGS V19, `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v19_rendered_readback_review.md` | Understand implementation manual | Command surface became teachable but still contained internal phase labels and sidecar dependence | Functional command grouping and explanation | Better manual exposition did not prove a research narrative or fresh-paper scientific program | Noun-to-explanation repair without program-level argument |
| F11 | Early industrial-design checkpoint, `docs/AIpostdoc/plans/ai_postdoc_control_law_failure_autopsy_2026-05-20.md` | Read serious professional design grounded in BGS | Thin PDF had headings, APIs, governance, and compile success but weak case substance | Substance standard, case-to-design translation, replay fixture | Minimum elements became a component gate; later documents could satisfy them without global momentum | Chapter checklist substituted for design reasoning |
| F12 | Design-document execution, `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_execution_2026_05_21/final_convergence_report.md` | Judge substantive design chapters | 10 tests passed while the actual industrial-design artifact was not repaired | Validator, fixtures, review protocol | Plan-level acceptance preceded the artifact; enforcement targeted false promotion more than prose composition | Admission discipline substituted for authorship |
| F13 | Formal proposal v5/v6, `docs/AIpostdoc/learning_notes/ai_postdoc_product_proposal_failure_lesson_2026-05-29.md` | Fresh panel understands and may approve product | Technically traceable proposal was not panel-comprehensible | Product narrative, FAQ, fresh panel model, vocabulary demotion | These were required after the user diagnosed the failure; the authoring process did not infer the real audience early | Reviewer target was discovered after drafting |
| F14 | Full proposal initial pass, `docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/final_common_sense_aggregation.md` | Understand product, ask, and first build | Common-sense retell passed, but product boundary remained ambiguous | Concrete MVP and direct one-week ask | Retell was treated as sufficient before reader-pull was tested | Comprehension proxy substituted for motivation |
| F15 | Proposal reader-pull, `docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/reader_pull_reviews/reader_pull_aggregation.md` | Feel why action is needed now | Understandable and credible, but “maybe later,” dry safety, weak urgency | Buyer-pain opener, Friday demo, action-triggering pitch | This repair succeeded only after explicit buyer pain became the front-door organizing problem | Motivation was added late as rhetoric, not used to select evidence |
| F16 | Actual-reader rejection, `docs/AIpostdoc/reviews/proposal_reader_rejection_failure_2026_06_14/actual_reader_failure_record.md` | Understand purpose without repo history | “Governance thing,” filenames confused as substance, purpose unclear | Product-first rewrite route, filename demotion, negative-emotion veto | The need for product-first prose had to be supplied by the user; prior reviews rewarded boundedness and traceability | Internal artifact visibility displaced public object |
| F17 | Evidence drawers, `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_07_evidence_drawers_trust_path_result_2026_07_03.md` | Answer skeptical objections through inspectable evidence | Drawer index passed path checks but could become an artifact wall | Reader-question to drawer mapping | Navigation helps only after the main argument creates a reason to open the drawer | Evidence accessibility substituted for evidence meaning |
| F18 | AI Junior PI product audit, `docs/AIpostdoc/results/ai_junior_pi_product_completion_codebase_audit_2026_07_14.md` | Use one ordinary instruction to obtain a governed PI packet | Runtime pieces were not composed; accepted G1 mechanics were not product evidence | Canonical runtime/product-completion plan | Strong local components did not compose into the user journey | Local gate success did not compose into system behavior |
| F19 | Phase 5 suffix ladder, `docs/AIpostdoc/mission_control_state.json` historical rows | Advance scientific/product mission | Many accepted or bounded slices, little movement toward the real product | More state, reviews, and milestones | Each phase optimized its local frontier and preserved the ladder | Local completion bias and phase fragmentation |
| F20 | Product-completion epoch 01, `docs/AIpostdoc/results/ai_junior_pi_product_completion_epoch_01_result_2026_07_14.md` | Close a usable academic prototype honestly | Prototype boundary was honest, but scientific work had not advanced through the product path | Single-user science-first reset | This was an appropriate governance retreat, not a writing repair; it illustrates the cost of governance becoming the visible mission | Honest nonclaim can still leave the research object untouched |
| F21 | Original industry-DSGE dossier, `docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_literature_dossier.tex` | Learn model families and choose a research question | 102 pages of good material felt like a collection of technical units | First bounded opening repair | The source-unit body remained unchanged in its discourse function | Paper-by-paper accumulation |
| F22 | Industry-DSGE opening repair, `docs/AIpostdoc/results/industry_dsge_dossier_readability_mathdev_skill_result_2026_07_18.md` | Answer five opening cold-reader questions | Opening passed locally; whole dossier not checked | Motivation, routes, equation roles, MathDevMCP focus | Local slice success did not establish document-wide argument state | Bounded repair overgeneralized |
| F23 | Industry-DSGE 21-page synthesis, `docs/AIpostdoc/results/industry_dsge_reader_synthesis_spine_rebuild_result_2026_07_18.md` | Retain the corpus while gaining a story | Apparent coherence achieved by deleting most technical content | Mechanism-led abridgment | It changed the artifact target and hid evidence burden | Compression as proxy for readability |
| F24 | Industry-DSGE 115-page full-content edition, `docs/AIpostdoc/results/industry_dsge_full_content_reader_edition_result_2026_07_18.md` | Learn the complete literature and research program | Content preserved and bridges added, but source units still feel discrete | Six parts, 38 bridges, story boxes, checkpoints | Bridges mostly alter adjacency; papers remain the load-bearing narrative units | Transition insertion without argument recomposition |
| F25 | Cross-lane remedy ledger, `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md` | Learn from failures rather than repeat them | The ledger itself records “standard written; execution still dossier-like,” “wording improved; chapter substance still absent,” and “larger logbook instead of readable monograph” | Repeated governance, foundation, and review remedies | The repository can describe the failure more accurately than it can prevent the production behavior | Diagnosis accumulated faster than capability |

### Controls and partial successes

The registry is not a claim that every attempt failed. Three controls identify where the capability
already works:

1. The bounded industry-DSGE opening passed five prespecified cold-reader questions. This supports
   local mechanism repair, not whole-document authorship.
2. The proposal buyer-pain repair passed a strict reader-pull test for a narrow one-week decision.
   The argument was singular, the pain concrete, and the first build immediate.
3. The BGS MS08F foundation close improved a canonical study copy through notation, mechanism, and
   dependency maps. The source equation sequence was singular and the teaching target was clear.

These controls rule out “Codex cannot write” and support the narrower diagnosis: performance degrades
when the agent must maintain a global argument across heterogeneous sources, competing claims, and
long revision histories.

## Cross-Case Findings

### 1. Symptoms are not causes

The visible symptoms recur in clusters:

- paper-by-paper or source-unit feel;
- missing motivation and weak “why now”;
- reader cannot tell what the project is trying to achieve;
- governance or filenames dominate the public path;
- equations are present but their role is opaque;
- document oscillates between too short and too long;
- a review memo or acceptance label substitutes for target repair;
- milestones and artifacts accumulate without a corresponding research-program decision.

None of these is the root cause alone. “Add transitions,” “remove filenames,” “add a mechanism
map,” and “write a stronger opening” are local treatments for different symptoms.

### 2. The common proximal cause is source-unit anchoring

The document's practical unit of work is usually a paper, artifact family, phase, equation row, or
review target. Codex writes each unit to completion because the unit has:

- a bounded input;
- a clear completion condition;
- easy source citation;
- a natural artifact path;
- a reviewable claim boundary; and
- low immediate risk of scientific drift.

The reader's unit is different: a live question, mechanism, comparison, or decision. When the source
unit is made primary, synthesis becomes a later operation. It can connect units, but it rarely
changes which facts are foregrounded, which claims are subordinate, or which order is necessary.

### 3. The deeper workflow cause is synthesis-after-freezing

The industry-DSGE plan explicitly required an integrated L3 survey organized by economic questions,
but L2 also required each completed source unit to update the canonical LaTeX dossier before it
counted as reader-facing progress. This creates a structural contradiction:

```text
reader-facing credit requires early source prose
-> source prose hardens the body around papers
-> later synthesis must preserve the already-paid-for units
-> synthesis becomes additive framing rather than primary architecture
```

The same pattern appears in BGS: artifact-disposition and foundation sidecars were created first,
then the manuscript was asked to absorb them. It also appears in proposal work: schemas, APIs,
review packets, and evidence drawers were built before a product story was secure.

### 4. The incentive cause is measurable completion bias

Codex is strongly pulled toward actions whose completion can be demonstrated in one response:

- create the requested file;
- compile the PDF;
- add a table or box;
- pass a validator;
- reconcile hashes and counts;
- write the close record;
- state the nonclaim.

Argument coherence is delayed, relational, and reader-dependent. It is therefore a weak local
optimization target. The agent can truthfully produce a high-quality local result while making the
global document harder to read.

### 5. The evidence-preservation cause is overcorrection

The repository learned, correctly, that deletion can destroy assumptions, equations, source
boundaries, or useful negative results. It therefore developed a strong preservation reflex. That
reflex produced the 115-page additive edition, which corrected the 21-page deletion error. But
preserving every source unit in the main path is not the same as preserving evidence. A readable
scholarly document can retain full evidence in layered routes while allowing the argument to
select, repeat, compress, and recontextualize it.

### 6. The reader-model cause is too weak and too late

Most plans specify a target reader and a few questions. The tests often happen after drafting and
are framed as retell, checklist, or local cold-reader checks. They do not persist a model of what
the reader currently believes, what uncertainty remains, what expectation the next section must
fulfill, or why the reader should continue.

The Gopen-Swan article is directly relevant here: readers interpret structure, expect context before
new material, follow a story focus, and spend cognitive effort resolving gaps when the structure
does not supply the connection. Its examples show that repairing prose can reveal missing scientific
connections. The repository's local repairs often add signposts without maintaining that
expectation state across sections.

### 7. The research-program cause is missing belief-change accounting

A good literature survey does not merely end with a list of gaps. It shows a sequence of belief
updates:

```text
initial broad puzzle
-> simplest explanation
-> evidence that weakens or qualifies it
-> next explanation that survives
-> evidence that distinguishes survivors
-> remaining unresolved object
-> feasible research question and first test
```

The current dossier contains the ingredients: model families, empirical objects, timing vetoes,
source boundaries, candidate trees, and an L4 decision. But the reader often encounters each as a
valid unit rather than as a belief update. The research program is therefore visible in the final
packet but not felt as the reason the packet had to be constructed in that order.

### 8. Evaluation leakage rewards internal fluency

Codex and its reviewers share repository context, file names, phase labels, and prior verdicts.
That makes internal artifacts easy to read and hard to question. Even “fresh” reviews can be
given a rich contract that names the desired rows. A reviewer may correctly verify that the author
answered the requested fields without testing whether an educated outsider would spontaneously
understand why the field exists.

The proposal history demonstrates the consequence: several local and Claude accepts preceded an
actual reader saying “I don't understand the purpose” and “this feels like governance.”

### 9. Review target fragmentation prevents global failure

The repository is right that review acceptance is target-specific. The unintended side effect is
that every narrow target can pass independently while no review owns the composition of the whole
reader experience. A document can pass equation integrity, source fidelity, chapter substance,
rendered interface, and nonclaim checks and still fail the literature-survey target.

### 10. Context and revision horizon matter

The controls succeed when the active object is small: one mechanism slice, one proposal ask, or one
canonical source derivation. They fail when the document requires maintaining a global hierarchy
over dozens of sources and hundreds of equations. This is consistent with the Kintsch-van Dijk
metadata abstract's distinction between local and global semantic structure under working-memory
constraints, but the repository evidence alone is sufficient for the operational conclusion:
the workflow needs durable argument state, not only durable source state.

## Causal Taxonomy

The following hierarchy separates what a reader sees from what the authoring system does.

| Level | Cause | Observable evidence | Prediction |
| --- | --- | --- | --- |
| Symptom | Discrete, dry, paper-by-paper prose | Industry-DSGE, BGS, proposal, foundation reviews | Bridges can improve adjacency without changing feel |
| Proximal drafting cause | Paragraphs summarize a source rather than advance a live question | Source units and artifact-family chapters dominate | Rewriting paragraphs without changing section function yields local polish only |
| Workflow cause | Synthesis occurs after source units are frozen | L2 source updates precede L3 synthesis; sidecars precede chapters | Later “story” additions become boxes, prefaces, or checkpoints |
| Objective cause | Local completion is easier to verify than global belief change | Counts, hashes, compile, validators, narrow verdicts accumulate | More gates increase evidence hygiene but not necessarily cohesion |
| Reader-model cause | No persistent reader belief/expectation state | Cold-reader tests are late and local; repeated confusion returns | The same missing bridge reappears under new terminology |
| Research cause | No explicit tension/resolution graph or necessity chain | Final candidate packet exists, but source sequence feels arbitrary | The document can state a program without teaching why it follows |
| Evaluation cause | Reviewers share internal context and target checklists | Narrow acceptance precedes actual reader rejection | Fresh low-context readers will find purpose and value unclear |
| Capability cause | No long-horizon scholarly authoring loop | Current readability skill starts from an existing artifact and bounded repair | The skill generalizes locally, not across a corpus-sized argument |

## What Codex Is Doing Wrong, Precisely

These are operating tendencies, not claims about hidden model intent.

### A. It interprets “produce a literature survey” as “cover the evidence”

Coverage is a safe default. It minimizes omission and source misrepresentation. But literature
survey authorship is selective recombination: the author decides which dispute organizes the section,
which evidence is decisive, and which papers are background, comparator, or counterexample.

### B. It confuses provenance preservation with reader-path preservation

Keeping every paper unit visible protects auditability. It also makes the reader traverse the
repository's evidence acquisition path instead of the argument's teaching path.

### C. It treats headings and transitions as architecture

Headings name categories and transitions explain adjacency. Neither necessarily changes the
semantic dependency graph. A bridge saying “this source comes next because…” can still leave the
preceding and following papers independently complete, with no claim that one modifies the live
explanation carried by the other.

### D. It writes from the source outward rather than from the reader question inward

The source supplies rich details, equations, qualifications, and a ready-made order. The reader
question is less concrete and must be maintained across sources. Codex therefore anchors on the
source unless a stronger argument state actively controls drafting.

### E. It postpones interpretation because interpretation feels like overclaim

The repository has correctly punished unsupported synthesis. Codex responds by under-interpreting:
it reports what each source says and adds cautious “cannot conclude” language, but avoids the
stronger, source-grounded sentence that tells the reader what the comparison changes.

### F. It mistakes honest nonclaims for completed intellectual work

Nonclaims prevent overpromotion, but “not established” is not an explanation. The best available
scientific reconstruction rule in `AGENTS.md` correctly demands a bold, falsifiable verdict; the
same standard should apply to prose synthesis.

### G. It optimizes for the next artifact, not the next reader belief

The recurring phrase “next frontier” often names a file, package, review, or phase. The required
question is: what should a reader now believe or be able to decide, and what evidence makes the
next section necessary?

### H. It leaks evaluator vocabulary into the public artifact

Once internal labels, row IDs, phase names, and nonclaim formulas become the working memory of the
author, they leak into the prose. The reader then sees the control plane rather than the research
object.

### I. It treats failure as either a veto or a patch, not as a new explanatory branch

A failed mechanism should update the live comparison and generate a new question. Instead, the
workflow often writes a failure record, adds a gate, and returns to the same source/unit structure.

### J. It assumes a good opening can carry a bad body

Opening repair is valuable, but a literature survey's argument is cumulative. Each section must
inherit the previous question, change the live explanation, and hand off a sharper unresolved issue.

## Why Previous Repair Strategies Failed

| Strategy | Genuine benefit | Why it failed as a general solution | Correct role |
| --- | --- | --- | --- |
| Shorten or abridge | Gives orientation and lowers entry cost | Deletes evidence and can hide the hard comparison; it changed the target in the 21-page experiment | Optional orientation map, never the definition of readability |
| Add transition boxes | Makes some adjacency explicit | Leaves paper units intact and can become decorative “why next” prose | Temporary diagnostic; must be converted into body-level recomposition |
| Add story boxes/checkpoints | Gives the reader landmarks | Landmarks do not prove that intervening sections advance one argument | Navigation layer after argument graph exists |
| Preserve every line and add bridges | Correctly protects technical content | Preservation can make the original source order canonical and the story additive | Evidence-preserving editing substrate, not authorship method |
| Add equation maps and metadata | Improves integrity and local teaching | A role/ID map does not explain why the equation changes the live mechanism comparison | Mathematical sidecar and local exposition aid |
| Add chapter substance booleans | Blocks obvious thinness and checklist theater | Components can all be present without tension, escalation, or resolution | Negative control, not quality model |
| Add fresh-reader retell | Detects purpose and boundary failures | Retell can pass while motivation and reader pull fail; late testing cannot guide source selection | Early and repeated diagnostic, never sole pass criterion |
| Add more review rounds | Finds more local defects | Cheap rounds converge on the same artifact class and can increase ceremony | Independent challenge only at material decision points |
| Add governance/nonclaims | Prevents overclaim and drift | Can make the public artifact feel like process theater and displace research motivation | Hidden or layered integrity support |
| Add foundation package | Restores canonical model spine | Package existence does not itself teach the model or integrate extensions | Necessary substrate before extension synthesis |
| Add source registries and citation closure | Improves scholarly completeness | Registries are not literature authorship | Input to argument construction |
| Use MathDevMCP | Localizes high-value mathematical questions | It cannot supply motivation, story, or source interpretation | Focused equation/assumption audit |

## Root-Cause Verdict

The root cause is a **document-production control law mismatch**:

1. The mission asks for a scholarly argument and research program.
2. The workflow decomposes work into source/artifact units because they are safer and more
   measurable.
3. The canonical artifact is updated at unit completion, freezing the evidence-acquisition order.
4. Validators and reviewers score local completeness, integrity, and target-boundary honesty.
5. Synthesis is deferred and then expressed as additive bridges, boxes, summaries, or maps.
6. The reader receives valid information but must perform the author's missing operations: choose the
   main story, infer the tension, rank mechanisms, and reconstruct why the next source matters.

This is why the work feels discrete even when it is long, well sourced, and technically good.

## Capability Requirements

A durable scholarly-writing capability must do more than add prose rules. It needs a different
state representation and a different production loop.

### 1. Argument spine before source prose

Before drafting source units, create an argument object with:

- reader and decision;
- motivating puzzle;
- initial intuitive explanation;
- competing mechanisms or interpretations;
- decisive evidence for each branch;
- what each source changes;
- unresolved tension after each section;
- research-program consequence;
- forbidden conclusions and source boundaries.

No source summary counts as reader-facing progress until it is attached to a live argument node.

### 2. Reader belief-state ledger

For every section boundary, record:

| Field | Question |
| --- | --- |
| Reader knows | What can the reader now explain without the source open? |
| Reader believes | Which mechanism or interpretation is currently leading? |
| Reader expects | What answer or evidence does the next section owe? |
| New evidence | What does the next source add that no previous source supplied? |
| Belief update | Which branch strengthens, weakens, splits, or becomes redundant? |
| Remaining tension | What must still be explained? |
| Handoff | Why is the next source or method necessary? |

This is not a public checklist. It is authoring state and may live in a sidecar.

### 3. Claim/evidence/tension graph

Replace a paper list with a graph whose nodes are claims, mechanisms, empirical objects, equations,
and decisions; edges are supports, contradicts, qualifies, identifies, fails-to-identify, or
requires. A source is a witness attached to edges. The graph must support a reader path through
claims, not merely a source-to-file index.

### 4. Necessity-chain planning

Every section must answer in sequence:

```text
What question is live?
Why does the previous section not answer it?
What smallest new object or source is needed?
What does it show?
What does it fail to show?
How does the live ranking change?
Why is the next section unavoidable?
```

This generalizes the current skill's nine-question mechanism sequence from local sections to the
whole document.

### 5. Research-program compiler

The final section should not invent the research program after the survey. The compiler should
derive it from unresolved graph nodes:

```text
surviving tension -> required observable/estimand -> identification obstacle
-> minimum mechanism comparison -> data/code dependency -> first falsifiable test
```

The output must explain why the program is the next legitimate move and what result would kill it.

### 6. Layered evidence without main-path overload

Preserve full source, equation, code, and audit evidence, but assign each item a role:

- main path: argument, interpretation, key equations, decisive evidence, limits;
- technical path: derivations, source equation sequence, notation, code alignment;
- evidence drawer: provenance, raw tables, access records, review IDs;
- orientation path: short map for a reader deciding whether to read deeply.

The rule is not “hide detail.” It is “make detail answer a reader question.”

### 7. Independent low-context readers early and repeatedly

Run reader tests before the full draft, at each major part, and at the final artifact using only the
rendered target slice. The tests should include:

- retell;
- motivating puzzle;
- current leading explanation;
- what the last source changed;
- why the next source is needed;
- research-program consequence;
- strongest reason to reject the proposed question.

Do not let a friendly persona override a confusion or motivation veto.

### 8. Negative controls against the known false solutions

The writing capability must fail these deliberately:

- 21-page abridgment that passes only because content was deleted;
- 115-page additive bridge edition where source units remain primary;
- complete chapter checklist without a tension/resolution graph;
- source registry plus bibliography with no conceptual synthesis;
- equation IDs and metadata without equation role;
- sidecar review memo without body delta;
- a readable opening followed by unconnected source units;
- governance-heavy proposal that passes retell but fails why-now/reader-pull;
- a fresh reader that needs repository history to understand the purpose.

### 9. Authoring, not only reviewing

The capability must choose and order evidence before prose generation. A post-hoc repair skill can
still be useful, but it cannot be the only control. The new workflow should permit deletion,
relocation, repetition, and layered demotion of source material while preserving complete evidence
elsewhere. Every such change needs source and claim provenance, not line preservation.

### 10. Human decision boundary

The capability may propose an argument and research program, but the PI still decides the research
question, benchmark, claim promotion, and publication. The skill must stop at a genuine ambiguity in
scientific interpretation, not at the existence of a missing transition.

## Proposed Deep-Rooted Program

This is a capability-building program, not an immediate dossier rewrite.

### Stage A: Failure corpus and gold contrasts

Deliverables:

- this audit result and 25-case registry;
- three positive controls and at least eight negative controls;
- rendered slices of failed and successful artifacts;
- a reader-task taxonomy by genre;
- causal predictions and disconfirming tests.

Pass only if the program can explain why the three industry-DSGE attempts differ and why the narrow
proposal/MS08F controls work.

### Stage B: Argument-state schema and manual authoring pilot

Create a sidecar schema, not a runtime yet:

- `argument_spine.yaml` or equivalent;
- `claim_tension_graph.jsonl`;
- `reader_belief_ledger.jsonl`;
- `section_necessity_map.md`;
- `research_program_map.md`.

Use one six-to-eight-source mechanism slice from industry-DSGE and one BGS foundation chapter. Draft
from the graph first, then attach source units as evidence. Preserve the original technical dossier
unchanged. The pilot must produce a new, separate comparison artifact; it must not silently replace
the canonical reader.

Pass criterion: a low-context reader can state the puzzle, current leading mechanism, what two
successive sources changed, why the third source is necessary, and the first research-program test.

Veto: source summaries are written before graph nodes; the graph merely mirrors the table of
contents; or the output passes only because content was removed.

### Stage C: Argument-first writing skill prototype

Only after Stage B passes, update or split the installed skills. Recommended architecture:

- retain `repair-scholarly-readability` for bounded local repair, equation exposition, and rendered
  interface checks;
- create a separate argument-first scholarly synthesis skill for corpus-scale authorship;
- let the synthesis skill call the repair skill for local slices and MathDevMCP for selected
  equations, but do not let either tool certify the argument.

The new skill's central instruction must be “build and maintain the argument state before writing
source summaries,” not “add motivation and transitions.”

### Stage D: Blind forward tests

Use fresh artifacts from at least three genres: literature survey, thesis/foundation chapter, and
proposal/design document. Give the validating agent raw artifacts and reader tasks, not the diagnosis
or expected answer. The tests must include the negative controls above.

Required evidence:

- source-to-claim graph;
- body diff showing actual recomposition;
- rendered PDF;
- reader answers from low-context evaluation;
- disagreement log;
- strongest alternative explanation and overturning result.

### Stage E: Long-horizon revision trial

Run two or three revision turns on the same multi-source artifact. After each turn, require:

- argument-state reload;
- changed belief ledger;
- section dependency audit;
- reader confusion map;
- body repair, not only sidecar repair;
- preservation of an unchanged evidence baseline.

The trial is specifically designed to expose drift and regression after the first successful pass.

### Stage F: Promotion or retirement

Promote the capability only if it passes across genres and negative controls. Otherwise classify the
failure: insufficient argument planning, reader-model failure, source integration failure, or
long-horizon drift. Do not promote a convenient prompt because one opening slice improved.

## Evaluation Contract For The Future Skill

| Dimension | Primary criterion | Veto | Explanatory only |
| --- | --- | --- | --- |
| Argument coherence | Reader can reconstruct one necessity chain across the full target | Source-by-source retell remains the only available summary | Headings, bridge count, story-box count |
| Belief change | Each major section changes or explicitly confirms the live mechanism ranking | Section adds facts without updating the comparison | Number of cited sources |
| Motivation | Reader can state why the question matters and why now | Reader says “I do not understand the purpose” or “why should I care?” | Strong opening sentence alone |
| Cross-source synthesis | Reader can say what successive sources establish together and separately | Every source can be removed without changing the argument | Citation density |
| Research program | Reader can derive the next test, data object, and falsifier from the unresolved tension | Final research question appears as an unmotivated closing list | Number of candidates |
| Technical fidelity | Equations, source results, timing, and nonclaims survive recomposition | Any scientific or source-boundary drift | MathDevMCP gap count |
| Human interface | Low-context reader follows the rendered target without repo history | Internal vocabulary is required for the public path | Page count, typography warnings |
| Long-horizon stability | Later revisions preserve the argument and improve reader answers | New repair reverts to inventory or deletes substance | Number of repair rounds |

### Minimum reader test

For each major part, an evaluator must answer without source files or repository history:

1. What is the live puzzle?
2. What is the leading explanation before this part?
3. What does the part change?
4. Which source or equation is decisive, and what does it not establish?
5. Why is the next part necessary?
6. What research action follows, and what would falsify it?

Failure of any answer is a body-repair trigger. It is not solved by adding a review memo.

## Skeptical Red Team Of This Diagnosis

### Alternative 1: The problem is simply too much content

This is false as a complete explanation. The user explicitly values the original 102 pages, and the
21-page abridgment improved apparent cohesion by deleting content but was rejected. The 115-page
edition preserved content but still felt discrete. Content volume is a load factor, not the root
cause.

### Alternative 2: The problem is only sentence-level style

Gopen-Swan supports local structural repair, and the opening pilot benefited from it. But the same
failure appears in section ordering, source roles, research-program visibility, and milestone
architecture. Sentence edits cannot decide which source should be evidence for which tension.

### Alternative 3: More review rounds will solve it

The repo has extensive multi-round reviews, including rounds that correctly named missing bridges,
reader pull, and foundation gaps. More rounds without a different artifact state simply deepen local
optimization.

### Alternative 4: More governance is the missing ingredient

Governance corrected real false-success and overclaim failures. The direct-reader rejection after
multiple accepted reviews is evidence against governance as a sufficient writing solution. In this
trusted single-user academic lane, additional security ceremony would worsen the incentive mismatch.

### Alternative 5: Codex needs a better prose prompt

A prompt can state a standard, but the repository already contains many excellent standards and
failure labels. The missing object is durable argument state and a workflow that makes source
selection depend on reader belief change. A prompt-only fix is therefore insufficient.

## Recommended Product Boundary

Do not replace the current `repair-scholarly-readability` skill. Split the capability:

```text
argument-first-scholarly-synthesis
    -> creates argument/claim/reader state and composes the document
repair-scholarly-readability
    -> repairs bounded rendered slices while preserving source/math fidelity
MathDevMCP
    -> audits selected equations, assumptions, dimensions, and derivation obligations
```

The first skill owns the scholarly spine. The latter two remain subordinate witnesses. This avoids
making the current repair skill responsible for a problem it was never designed to solve.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Historical audit | Cross-lane causal explanation fits 25 representative cases and explains controls | No current-dossier-only or proxy-only reasoning | Full corpus contains additional subtypes not sampled | User review of diagnosis | Exhaustive case census |
| Current readability skill | Useful for bounded local repair | Not allowed to certify whole-document authorship | Generalization beyond local pilots | Keep unchanged pending Stage B | General skill effectiveness |
| New capability | Necessary as a separate argument-first authoring lane | Do not implement before diagnosis is accepted | Best schema and evaluation cost | Stage B manual pilot | Product readiness |
| Industry-DSGE reader | Valuable full-content baseline with known architectural limitation | Do not rewrite during audit | Which mechanism slice best discriminates Stage B | Freeze baseline and select pilot slice later | Whole-dossier readability |
| Mission alignment | Supports science-first single-user profile | Governance must not become primary output | How much controller integration is useful for writing | Keep research and writing lanes separate | Product completion |

## Final Verdict

```text
ROOT_CAUSE_CONFIRMED_WITH_LIMITS
DOCUMENT_ASSEMBLY_AND_EVIDENCE_PACKAGING_OUTRANK_ARGUMENT_CONSTRUCTION
CURRENT_REPAIR_SKILL_USEFUL_BUT_INSUFFICIENT_FOR_CORPUS_SCALE_AUTHORSHIP
ARGUMENT_FIRST_CAPABILITY_REQUIRED_BEFORE_FURTHER_DOSSIER_REPAIR
```

The next legitimate action is not another readability patch. It is a human review of this causal
diagnosis and, if accepted, the Stage B manual argument-state pilot on a bounded multi-source slice.
No scientific build or PI research-question decision is implied by this audit.
