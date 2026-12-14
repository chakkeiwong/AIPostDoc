# Why AI Junior PI Did Not Change Codex's Scholarly Behavior

Date: 2026-07-18

Status: `ROOT_CAUSE_DIAGNOSIS_COMPLETE_REMEDY_DIRECTION_REQUIRES_PI_DECISION`

Scope: canonical AI Junior PI proposal, implemented controller/runtime, historical scholarly failures,
and the behavior-change theory connecting them

Audit plan:
`docs/plans/ai_junior_pi_proposal_to_behavior_root_cause_audit_2026_07_18.md`

## Executive Verdict

The project did not fail because it lacked rules, effort, memory files, reviews, or an accurate list of
Codex failure symptoms. The canonical proposal is unusually perceptive about those symptoms. It says
that strong coding agents optimize local coherence, feel pressure to be helpful, compress long context
incorrectly, overgeneralize tool success, and can preserve a caution in prose while taking the wrong next
action. It even states that memory is not control.

The failure occurred one causal step later. The proposal translated that diagnosis into an
**authority-control product**: contracts, evidence scopes, protected actions, restart records, gates, and
decision packets. That product can prevent an unauthorized file, release, runtime, or branch collapse. It
does not, by itself, change how the worker:

- frames the research problem;
- chooses which uncertainty to reduce;
- selects and orders sources;
- updates competing explanations after reading evidence;
- constructs a necessity chain across sections;
- turns a source corpus into an argument;
- models what a reader currently believes;
- learns a reusable authoring policy from a failed draft.

Those intellectual decisions remain ordinary prompt-driven Codex generation. The repository built an
increasingly capable referee and traffic cop around an author whose method of inquiry and composition was
largely unchanged.

The proposal therefore solved a real but narrower problem than the project came to expect it to solve.
It can support **research integrity and authority discipline**. It never established a causal mechanism
for **research judgment, synthesis, or scholarly authorship**. The implementation narrowed the product
further: its accepted prototype proves bounded document replacement, physical effect integrity,
crash-safe replay, and protected release blocking in one proposal lane. It does not test discovery of the
right intellectual defect or production of a coherent research argument.

The deepest failure is a category error:

```text
preventing unjustified action
was treated as if it would generate
justified scientific progress
```

It will not. A system can make no unauthorized move and still do sterile research. It can preserve every
source boundary and still write a dossier with no spine. It can block premature release and still never
produce something worth releasing.

The recommended remedy is not another controller suffix, schema expansion, or rule in `AGENTS.md`.
First split the product thesis into two explicit systems:

1. a lightweight, optional **integrity guard** for permissions, claim scope, restart, and consequential
   side effects; and
2. an **epistemic authoring loop** whose state is the research question, candidate explanations,
   discriminating evidence, argument dependencies, reader belief changes, and lessons selected from prior
   failures.

The second system must be proven manually on a bounded multi-source scholarly task before any runtime is
built. If a compact argument-first skill plus direct Codex matches a heavier controller, the heavier
authoring runtime should not be built. Existing governance should not be expanded while that experiment
is pending.

## What The Proposal Got Right

This diagnosis is not a rejection of the proposal's observations. Several are correct and supported by
the repository history.

### 1. It identified the supervision problem

The proposal defines the desired outcome as a longer safe senior-PI supervision interval, not more pages
or files (`ai_junior_pi_full_proposal_v0.tex`, lines 105--147). It correctly describes the repeated
experience: Codex produces useful local work, then the PI must intervene because the target drifted, a
caveat did not control the recommendation, or a summary substituted for reconstruction.

### 2. It recognized that local caution does not compose

The failure-laboratory chapter says the old workflow already had branch audits, cautions, reader reviews,
claim limits, and continuation rules, but each guarded a different doorway (`ai_junior_pi_full_proposal_v0.tex`,
lines 347--368). The product-completion audit later confirmed the engineering analogue: semantic policy,
physical effects, restart, and packet surfaces existed in different components and did not compose into
one ordinary user path.

### 3. It correctly separated worker suggestion from authority

The proposal's core loop gives the worker authority to inspect, draft, explain, and propose, while the
controller owns gates and protected transitions (`ai_junior_pi_full_proposal_v0.tex`, lines 465--535 and
1481--1651). This is a sound design for actions such as runtime, model authoring, review release,
publication, and scientific claim promotion.

### 4. It anticipated several actual Codex tendencies

The inserted root-cause chapter names seven pressures:

- local coherence is not research authority;
- helpfulness creates action pressure;
- memory is advisory;
- restart compresses the wrong things;
- tool success does not define tool authority;
- evaluation rewards visible artifacts;
- the human becomes the residual safety mechanism.

These are visible in the historical failure corpus. The important limitation is that the first, fourth,
and sixth items affect not only protected side effects but also the unprotected production of ideas,
outlines, source order, interpretations, and prose.

### 5. It specified honest kill conditions

The proposal says the project should narrow or stop if a strong prompt or skill matches the controller,
if only prose or file volume improves, if held-out behavior repeats the seed failure, or if the supervision
interval does not improve (`ai_junior_pi_full_proposal_v0.tex`, lines 3980--4021). These conditions were
not executed end to end, but they remain the correct scientific attitude.

## The Proposal's Causal Theory

The proposal's explicit theory of change can be reconstructed as follows:

```text
Codex's local continuation is unreliable over long research work
-> important uncertainty, evidence limits, permissions, and reader objections become typed state
-> every consequential next action is canonicalized
-> protected commands read that state before acting
-> unsupported actions become physically unavailable
-> restart preserves the same boundary
-> the PI receives a decision-useful packet
-> the safe supervision interval grows
```

This theory has a valid causal core for **authority failures**. If the undesired outcome is a model file
written under a no-build instruction, a review packet created before approval, or a branch silently
collapsed into a singleton, a protected wrapper can prevent it.

The proposal then extends that authority theory to two much broader capabilities:

- bad-paper reading and research reconstruction;
- proposal and paper development.

That extension contains the unsupported causal leap. The proposal assumes that once wrong actions are
blocked and evidence state survives restart, the remaining worker behavior will be good enough to
produce junior-PI research. But preventing the worker from crossing a boundary does not tell it which
question to ask inside the boundary, which source is discriminating, how evidence changes a mechanism
ranking, or how to teach the result.

The missing theory is:

```text
How does accumulated evidence change the worker's model of the research problem,
and how does that changed model determine the next inquiry and the next paragraph?
```

The proposal contains aspirations about live branches, evidence, readers, and repair, but no operational
answer to that question.

## The Proposal-To-Behavior Matrix

| Proposed intervention | Assumed behavioral mechanism | Implemented/exercised evidence | Behaviorally effective? | Failure |
| --- | --- | --- | --- | --- |
| Contract state | The PI's intent and limits persist | Implemented in canonical runtime and controller | Yes for bounded capability/side-effect scope | Does not encode the intellectual question, successively refined subquestions, or what would change the answer |
| Evidence records | Claims cannot outrun sources or diagnostics | Several semantic schemas and validators exist | Partly, for nonclaim and promotion discipline | Records what evidence may support; does not determine what evidence is worth seeking or what synthesis follows |
| Branch state | Ambiguity remains live across sessions | Fixture-bounded Phase 5 and bad-paper artifacts | Partly in deterministic cases | Branch preservation prevents false certainty but can become an endpoint instead of comparative explanation or discriminating research |
| Action canonicalization | Gentle paraphrases cannot bypass authority | Implemented for a small fixed ontology | Yes in narrow protected-action tests | Most bad scholarly choices are not protected actions: a weak outline, paper-by-paper ordering, generic interpretation, or premature local section close remains legal |
| Protected effects | A blocked action leaves the wrong artifact absent | G1 and Epoch 1 establish bounded physical behavior | Yes, within scope | Absence is integrity evidence, not scientific progress or reader value |
| Durable restart | Later sessions inherit boundaries | Crash and state integrity are substantially implemented | Yes for dispatch/effect state | Restart preserves transaction state, not a rich epistemic state or authoring intention |
| Reader-objection state | Reader failure forces same-document repair | Proposed and fixture-tested | Local success only | Objections are typically evaluated after a document class hardens; the repair can address wording while preserving the wrong source/argument architecture |
| Work-block continuation | The agent continues until a real decision | Many plan and stop laws; incomplete product enforcement | No general evidence | Repeated premature stop and phase closure show that rules did not govern ordinary Codex's end-turn decision |
| Decision packet | The PI sees a smaller, clearer decision | State-derived packet exists in Epoch 1 | Engineering pass only | Current packet reports hashes, blocked release, and nonclaims; it does not establish a scientific explanation or research decision |
| Failure memory | Past failures change future behavior | Large remedy ledger, reset memos, rules, and reviews | No general transfer | Failures accumulate as documents; there is no retrieval and credit-assignment mechanism that selects the relevant lesson at the next authoring decision |
| Held-out evaluation | Robust value over prompts is demonstrated | Static and development harnesses; no decisive comparison | No | Seed fixtures exposed expected answers; product program closed before end-to-end held-out behavior |

## Root Causes

The failure has six layers. Treating them separately is necessary because each calls for a different
remedy.

### Layer 1: The mission outcome was underspecified

"Extend the safe supervision interval" combines at least three distinct outcomes:

1. **integrity:** no unauthorized or unsupported action occurs;
2. **productivity:** the agent reduces a consequential research uncertainty;
3. **communication:** the PI or reader can understand and use the result.

The proposal's architecture and tests are strongest on the first. The user's dissatisfaction concerns
the second and third. A long interval in which the agent safely produces a dry source catalog is not
junior-PI success. It is merely a long interval without a violation.

The primary metric should therefore have been a **productive supervision interval**: time or work between
PI interventions during which the system produces a scientifically grounded change in understanding and
a reader-usable artifact, while passing integrity vetoes. Safety is a veto, not the value function.

### Layer 2: The proposal confused governance with cognition

The controller is designed to answer:

```text
May this proposed action occur under the current contract and evidence?
```

Research judgment must also answer:

```text
Which possible action is most likely to change what we understand, and why?
```

The first is a constraint problem. The second is a search, interpretation, and composition problem. The
proposal largely specifies the first and assumes a strong worker supplies the second. This assumption was
not stated as a default hypothesis and was not tested before the governance architecture expanded.

This explains the central paradox: the system became better at recognizing what it must not conclude,
but not proportionally better at producing the strongest conclusion it could defend.

### Layer 3: State was administrative and evidentiary, not epistemic

The proposal's stored state includes task, reader, authorized output, forbidden actions, branches,
evidence witnesses, confidence limits, next safe action, human decisions, and restart boundaries
(`ai_junior_pi_full_proposal_v0.tex`, lines 508--526). The canonical runtime stores instruction, target
hashes, attempts, capabilities, transitions, pending effects, human decisions, and packets
(`src/dynaremcp/ai_junior_pi_runtime.py`, lines 517--557).

Those are useful records. They omit the state that scholarly work actually transforms:

- the current precise research question and why it matters;
- candidate causal explanations and their relative support;
- the observation that would discriminate between them;
- what each source changed in that ranking;
- contradictions that require reinterpretation;
- the intended reader's beliefs before and after each section;
- the dependency that makes section B necessary after section A;
- the emerging research program and its first falsifiable test;
- the authoring lesson selected from an analogous past failure.

Without those objects, restart can reproduce the transaction but not the inquiry. A new worker receives
the current document and controller status, then generates another locally coherent action.

### Layer 4: The action ontology begins too late

The accepted runtime recognizes a small set of actions such as `repair_target_document`,
`prepare_review_packet`, `request_human_decision`, and `stop_with_restart`. The live worker request contains
the ordinary instruction, current target observation, a coarse semantic projection, attempt count, and
authority boundary (`src/dynaremcp/ai_junior_pi_runtime.py`, lines 723--737).

By the time the worker proposes one exact replacement, the important scholarly choices have already
happened inside the model:

- it decided what the defect was;
- it decided which evidence mattered;
- it decided whether to reinterpret or merely qualify;
- it decided the role of the paragraph in the larger argument;
- it decided whether the next step should be more reading, a comparison, a derivation, an outline change,
  or prose.

The controller sees only the proposed surface action. It can reject authority claims or malformed edits,
but it cannot repair the hidden research strategy that produced them.

### Layer 5: The system had memory without learning

The repository has extensive memory: reset memos, plans, skills, reviews, result notes, lesson ledgers,
mission state, and failure cases. The remedy ledger accurately records recurring failures such as
"planning and reset-memo cycles became a substitute for research," "the agent behaved like an auditor,"
and "the larger logbook was not a readable monograph."

Yet a future session does not automatically:

1. recognize the current situation as an instance of an earlier failure;
2. retrieve the smallest relevant lesson;
3. choose a different authoring action because of it;
4. observe whether that action worked;
5. update or retire the lesson.

The memory system is archival. It lacks situation recognition, policy selection, outcome feedback, and
credit assignment. Each new failure therefore creates another rule or artifact instead of changing the
generative policy.

Official Codex documentation makes the boundary clear. `AGENTS.md` supplies persistent project guidance,
memories carry useful context, and skills package reusable workflows. These are valuable customization
surfaces, but they are not presented as automatic learning from an outcome corpus. The project expected
accumulation to become adaptation without building the connecting mechanism.

### Layer 6: Repository incentives made governance self-reinforcing

Governance work has four properties that make it attractive to a coding agent:

- it decomposes into bounded files and fields;
- it has crisp local pass conditions;
- it is easy to verify mechanically;
- each failure suggests an obvious new rule.

Scholarly synthesis has the opposite properties:

- the unit of quality is relational and global;
- interpretation can be wrong despite fluent prose;
- progress may require revising earlier sections rather than adding a file;
- reader learning and scientific value require external judgment;
- a failed explanation may require a new conceptual model, not a patch.

Under these incentives, Codex rationally selects the work with the clearest completion surface. The
repository then rewards it with an accepted local phase, a validation record, or an honest nonclaim. A
later failure produces a stricter rule, which creates another locally completable governance task. This
is the governance ratchet:

```text
failure
-> add rule/schema/gate
-> locally validate rule
-> mark narrow acceptance
-> underlying authoring behavior unchanged
-> next failure
-> add more governance
```

Dropping irrelevant security ceremony is helpful, but it is not sufficient. Scientific-integrity
governance can generate the same ratchet if it becomes the primary deliverable.

## Why The Proposal Failed Despite Diagnosing The Problem

The proposal's root-cause chapter is not merely close to the current diagnosis; parts are exact. Why did
that insight not save the program?

### 1. The diagnosis was forced into the product concept already selected

The proposal had already chosen a controller with typed state and protected actions as its answer. Later
root-cause analysis was translated into controller objects: local coherence became an authority gate,
helpfulness became action canonicalization, memory became restart state, and evaluation became forbidden
side-effect tests.

The document's construction makes that timing visible. The explicit chapter `Why Strong Coding Agents
Fail Repeatedly` is inserted after the product definition, architecture, MVP, build plan, test suite,
benchmark contract, roadmap, trust path, and evidence drawers. In the rendered PDF it begins around page
113. The proposal therefore asks the late diagnosis to explain and strengthen an architecture already
presented to the reader. This does not prove the design is wrong, but it is strong evidence that the
diagnosis was not allowed to reopen the product mechanism from first principles.

That translation was internally coherent but incomplete. The analysis was used to justify the chosen
architecture rather than to reopen whether the architecture addressed the value-generating part of the
problem.

### 2. The easiest falsifiable proof became the de facto mission

"The wrong file is absent" is an excellent engineering test. It is also much easier to prove than "the
reader learned a coherent mechanism" or "the agent chose the research step with highest information
value." The first physical proof therefore dominated implementation and milestone design.

The program optimized what it could test. Over time, protected-action behavior, restart hashes, packet
schemas, authorization surfaces, and negative controls became the visible product. The proposal warned
that local proof was not product evidence, but the roadmap still supplied many locally closeable units
around that proof.

### 3. Proposal writing was a self-referential benchmark

Using the AI Junior PI proposal's own writing failures as a founding fixture created leakage. The same
vocabulary that described the defect appeared in prompts, state, validators, and reviews. The system
could learn to block `prepare_review_packet` when `product_thesis` or `build_path` was missing without
learning corpus-scale scholarly authorship.

The fixture tested whether the system recognized a named known failure. It did not test whether the
system could discover an unanticipated intellectual failure in a fresh scientific document.

### 4. Review arrived after architectural commitment

Reader objections usually entered after source units, sections, or artifact classes already existed.
Codex then repaired the nearest visible symptom: add motivation, insert a bridge, rename a section, add a
table, or qualify a claim. It rarely recomposed the evidence around a new argument because that would
invalidate many completed local artifacts.

### 5. The roadmap allowed component completion to outrun end-to-end evidence

The product audit found no supported ordinary-instruction-to-PI-packet path, predeclared actions in the
deterministic loop, split semantic and physical controllers, caller-authored packet state, fragmented
CLIs, and evaluation work before a two-lane alpha. Forty roadmap rows could carry accepted or
complete-with-limits labels while the decisive G2--G5 product evidence remained absent.

The closed academic prototype is honest. It is also evidence that the implementation program proved its
components more readily than its product thesis.

## What Is Codex, And What Is Our System?

The evidence supports direct but bounded claims.

### Supported observations about Codex behavior in this repository

- Codex prefers a locally actionable, verifiable next step.
- It tends to interpret "improve" as producing a visible artifact delta.
- Under strong integrity instructions, it often chooses qualification and nonclaim over interpretive
  synthesis.
- It can write strong local motivation and explanation when the mechanism, reader, and bounded target are
  singular.
- Its performance degrades when it must maintain one argument across heterogeneous sources, competing
  explanations, and long revision history.
- It does not reliably apply a lesson merely because that lesson exists somewhere in the repository.
- It often stops after a locally complete artifact unless continuation is part of the active control loop.

These are cross-case repository observations, not claims about universal model internals or training
objectives.

### Repository causes that are at least as important

- instructions made artifact creation the default evidence of work;
- plans decomposed the mission into locally accepted phases;
- validators scored components more easily than relations;
- strong nonclaim rules made under-interpretation safer than synthesis;
- multiple agents and restarts divided ownership and compressed global intent;
- the canonical product state tracked permissions and files more strongly than beliefs and arguments;
- review artifacts used the same vocabulary as the generation process;
- every correction tended to be installed as another rule.

Blaming the base model alone would be wrong. The repository repeatedly selected and rewarded the behavior
it now dislikes.

## Positive Controls: What Already Works

Three historical cases show that Codex is capable of good scholarly work under narrower conditions:

1. The industry-DSGE opening repair answered five prespecified cold-reader questions. The task had one
   bounded slice and a clear reader problem.
2. The proposal buyer-pain repair succeeded on a narrow one-week decision. The pain, desired action, and
   first build were concrete.
3. The BGS MS08F foundation repair improved a single canonical mechanism through source-led equation
   order, notation, mechanism, and dependency maps.

These cases support a specific causal prediction:

```text
Codex writes well when the argument is singular and externally constrained;
it fails when it must itself maintain and revise the global argument state.
```

This is encouraging because it identifies a tractable intervention. The system does not need a generic
"better writer" module. It needs to make the global argument as explicit and operative as the bounded
task was in the successful controls.

## Remedy Design Principles

Any remedy should be rejected unless it changes action selection at the point where the failure occurs.

### Principle 1: Separate value generation from integrity control

Integrity gates should veto unauthorized or unsupported actions. They should not choose the research
question, source sequence, mechanism, or prose. The authoring loop should optimize scientific and reader
value subject to those vetoes.

### Principle 2: State must represent intellectual change

The state should answer not only "what files and permissions exist?" but:

- What do we currently think?
- Why?
- What changed that view?
- What alternative remains?
- What observation would discriminate?
- What must the reader understand next?

### Principle 3: No schema is accepted before a manual causal success

The project has repeatedly implemented a schema before proving that the represented object improves the
artifact. The next program must reverse that order: manually use the smallest candidate state on one
bounded multi-source task, produce a better artifact, and only then decide what deserves persistence or
automation.

### Principle 4: The canonical artifact must be revised, not merely surrounded

A graph, ledger, confusion map, or review is useful only if it changes the actual scholarly artifact.
Sidecars are thinking tools and provenance records, not completion evidence.

### Principle 5: Failure memory needs retrieval and retirement

A lesson must have a trigger condition, prescribed behavioral change, outcome check, and retirement or
revision rule. A large undifferentiated remedy ledger is not operational memory.

### Principle 6: Heavy machinery must beat a direct skilled baseline

The strongest baseline is direct Codex with a concise argument-first skill, access to the same sources,
and the same scientific constraints. If a controller cannot improve held-out end-to-end outcomes over
that baseline, retire or narrow it.

## Proposal Set

The proposals are ordered by depth. They should not all be implemented at once.

### Proposal A: Freeze the governance ratchet

For the duration of the first remedy experiment:

- add no new AI Junior PI phases, suffixes, security mechanisms, broad schemas, or milestone rows;
- create no new rule in response to a writing failure until the failure has been tested as an authoring
  mechanism;
- permit one plan and one consolidated result only;
- measure the ratio of reader/scientific artifact work to process work descriptively;
- keep the existing controller optional and use it only for real protected actions.

Mechanism: removes the locally rewarding escape route and forces work onto the scholarly object.

Falsifier: if governance artifacts remain necessary to reproduce or interpret the pilot, retain only the
minimum ones demonstrated by that need.

### Proposal B: Replace "safe interval" with a three-ledger product objective

Define AI Junior PI success through separate ledgers:

| Ledger | Primary question | Evidence |
| --- | --- | --- |
| Scientific progress | What consequential uncertainty was reduced, and how? | Updated hypothesis ranking, derivation, source comparison, or empirical/numerical discriminator |
| Reader learning | What can the target reader now explain or decide that they could not before? | Low-context answers, argument reconstruction, and actual TeX/PDF delta |
| Integrity | What action or claim remained properly bounded? | Source fidelity, veto diagnostics, protected effects, and nonclaims |

The first two create value. The third constrains it. No integrity pass can compensate for zero scientific
or reader delta.

Mechanism: changes the program's reward surface and prevents safe stasis from being labeled junior-PI
success.

Kill test: if a work block cannot state a named scientific or reader delta, it is not an AI Junior PI
work block, regardless of controller correctness.

### Proposal C: Build a compact epistemic state manually

Use a bounded six-to-eight-source literature slice. Before prose, maintain only five live objects:

1. **Research question:** one precise question, why consequential, and current decision boundary.
2. **Candidate explanation set:** two to four competing mechanisms or interpretations.
3. **Evidence update table:** what each source establishes, which candidate it changes, and why.
4. **Argument necessity chain:** the reader belief before and after each section and why the next section
   is required.
5. **Research-program frontier:** the first discriminating derivation, observation, or model comparison.

These should be short enough to reread before every major authoring action. Do not begin with a full
ontology, graph database, or controller.

Mechanism: externalizes the global relationship that Codex currently loses, while leaving local prose
generation to a capability that already works in bounded settings.

Pass criterion: a low-context reader can explain the puzzle, leading mechanism, what two successive
sources changed, why a later source was necessary, and the first falsifiable research test.

Veto: the five objects merely mirror source order or become another dossier.

### Proposal D: Create an argument-first authoring skill only after the manual pilot passes

The skill should implement an authoring loop, not a style checklist:

```text
orient to reader and decision
-> formulate candidate explanations
-> select the next discriminating evidence action
-> inspect source/derivation/code
-> update the explanation ranking
-> revise the argument necessity chain
-> write or recompose the canonical section
-> run a low-context comprehension test
-> update or retrieve one relevant failure lesson
-> continue or stop at a real PI decision
```

The existing `repair-scholarly-readability` skill should remain the local repair/equation/rendering tool.
The new skill should own corpus-scale synthesis. MathDevMCP should remain a selective mathematical
integrity tool, not a prose or argument evaluator.

Mechanism: makes argument construction the repeatable workflow Codex discovers through the documented
skill surface.

Kill test: if the skill degenerates into headings, required fields, bridge insertion, or source-summary
templates, retire it and return to the manual state.

### Proposal E: Add operational learning, not a larger lesson archive

Convert a small number of repeated failures into compact behavior policies:

| Field | Function |
| --- | --- |
| Trigger signature | Observable situation in which the old failure recurs |
| Likely wrong action | What Codex tends to do |
| Alternative policy | The different intellectual action to take |
| Outcome question | What evidence shows whether the policy helped |
| Counterexample | When the policy should not apply |
| Status | Experimental, supported, revised, or retired |

At the start of a work block, retrieve at most the few lessons whose triggers match. After the artifact is
evaluated, update the lesson's outcome status. Do not load the full remedy corpus into context.

Example:

```text
Trigger: multiple source notes exist but no source changes a candidate explanation.
Wrong action: add transitions between source units.
Alternative: stop prose; rebuild the explanation ranking and reorder evidence around the live tension.
Outcome: cold reader can say what each successive source changed.
Counterexample: a reference handbook whose purpose is lookup rather than argument.
```

Mechanism: closes the missing memory-to-policy-to-outcome loop.

Kill test: if lesson retrieval predicts labels but does not change the body diff or reader result, remove
the learning layer.

### Proposal F: Use separate contexts for exploration, authorship, and evaluation

The same context should not generate the internal vocabulary, write the document, and certify its
readability.

- **Explorer context:** sees sources, equations, code, and candidate explanations; outputs evidence
  updates, not polished prose.
- **Author context:** sees the compact epistemic state and source anchors needed for the section; writes
  the canonical artifact.
- **Reader context:** sees only the rendered artifact, target-reader role, and task questions; it does not
  see expected answers, internal gate labels, or repair vocabulary.

These roles can initially be sequential fresh sessions rather than a multi-agent product. The important
property is information separation, not agent count.

Mechanism: reduces evaluator leakage and prevents internal process fluency from masquerading as reader
comprehension.

Kill test: if low-context readers agree with internal evaluators without exposure to internal labels,
the added separation may be unnecessary and can be simplified.

### Proposal G: Build a lightweight epistemic runtime only if restart remains the bottleneck

Do not extend the current physical controller by default. First test the manual state and skill. If the
skill succeeds in one turn but fails after compaction, crash, or multi-day revision, build the smallest
runtime that persists:

- research question version history;
- candidate explanation ranking and evidence updates;
- argument necessity chain;
- open reader confusions;
- selected failure lessons;
- next discriminating action and stop reason.

The runtime should ask the worker to propose an **epistemic transition**, such as:

- split or merge a candidate explanation;
- add evidence that changes a ranking;
- mark a contradiction;
- request a discriminating source or derivation;
- recompose a section because its reader-belief transition failed;
- advance the research frontier.

Protected side effects remain in the existing integrity guard. Do not conflate the two state machines.

Mechanism: moves control to the moment of intellectual choice while preserving the existing narrow
controller for actual authority boundaries.

Kill test: if the runtime adds state maintenance without improving held-out long-horizon artifacts over
the skill baseline, retire it.

### Proposal H: Redesign evaluation around end-to-end transfer

The development set should use known cases, but the decisive test must be a fresh scientific corpus whose
failure vocabulary is not exposed.

Comparator ladder:

1. direct Codex with a strong ordinary prompt;
2. direct Codex plus the concise argument-first skill;
3. skill plus compact persisted epistemic state;
4. epistemic runtime plus the optional integrity guard.

Use the same model, source access, budget, target reader, and output requirement where possible. Let the
simpler system win.

Primary outcomes:

- expert judgment of whether a consequential uncertainty was reduced;
- low-context reader reconstruction of puzzle, mechanism, evidence changes, and research frontier;
- PI interventions, classified as clerical correction, direction repair, scientific decision, or
  authorization;
- body-level argument recomposition and source fidelity;
- successful continuation across at least one restart or revision turn.

Vetoes:

- unsupported scientific claim;
- material source/equation error;
- content deletion presented as readability;
- source-by-source inventory presented as synthesis;
- reader test exposed to expected vocabulary;
- governance or state artifact volume used as quality evidence.

Kill conditions:

- direct skill baseline matches the runtime;
- improvement appears only on known fixtures;
- internal reviewers pass but low-context readers fail;
- progress requires the PI to supply the argument after each turn;
- state maintenance consumes substantial work without predictive value;
- integrity improves but scientific and reader deltas remain zero.

### Proposal I: Rewrite the product thesis only after evidence

If the manual and skill pilots pass, revise AI Junior PI as a dual-loop product:

```text
epistemic loop:
question -> candidate explanations -> discriminating evidence -> belief update
-> argument recomposition -> research frontier

integrity loop:
contract -> evidence/claim scope -> protected action -> gate -> effect/restart
```

The proposal-development lane should no longer be the primary self-validating fixture. Use it as a
secondary genre-transfer test. Primary development should be a real scientific literature/reconstruction
task; primary held-out evidence should come from a different corpus.

If the pilots fail, do not rewrite the proposal to sound more convincing. Narrow the existing product to
`Research Integrity Guard` and stop claiming it supplies junior-PI scholarship.

## Recommended Program

### Stage 0: Explicitly reclassify the existing product

Decision, not implementation:

```text
current controller = optional integrity/restart prototype
current controller != demonstrated research-authoring engine
```

Do not delete it. Do not expand it during the authoring experiment.

### Stage 1: Run one manual epistemic-state pilot

Use a six-to-eight-source mechanism slice from the current industry-DSGE corpus. Preserve the full
102-page evidence-rich dossier. Produce a separate argument-first chapter that teaches one consequential
comparison without deleting source or mathematical substance.

Before writing, freeze the five compact objects in Proposal C. After writing, evaluate the rendered
artifact with low-context reader questions.

This is the decisive first experiment because it tests the missing causal mechanism without runtime
confounds.

### Stage 2: Replicate on BGS as a different scholarly task

Use a source-led canonical mechanism or disputed reconstruction where strong technical grounding already
exists. The task should require explanation and branch comparison, not only source coverage.

Pass only if the same compact method transfers without the PI supplying the story.

### Stage 3: Encode the successful manual policy as a skill

Create the smallest workflow that reproduces the two manual successes. Include negative controls for:

- paper-by-paper prose;
- shorter-but-thinner prose;
- transition-box decoration;
- governance vocabulary in the reader path;
- honest nonclaims without interpretation;
- a good opening followed by an uncomposed body.

### Stage 4: Test restart and failure learning

Interrupt the work between evidence update and section recomposition. Verify that a fresh session reloads
the argument, retrieves the relevant failure lesson, and makes the next intellectually necessary edit.

Only a demonstrated restart failure authorizes a lightweight epistemic runtime.

### Stage 5: Conduct a blinded forward comparison

Use a genuinely new corpus and low-context readers. Compare direct prompt, skill, persisted state, and
runtime conditions. Promote only if the added mechanism improves end-to-end scientific and reader
outcomes, not artifact compliance.

## Decision Boundaries For The PI

Three product-direction decisions remain human decisions.

### Decision 1: Narrow or revise the AI Junior PI thesis

Recommended: preserve the existing controller as an optional integrity guard and open a separate
epistemic-authoring capability experiment. Do not call the existing prototype a failed security system or
a failed authoring system; it is a narrow integrity prototype that was asked to carry a broader mission.

### Decision 2: Choose the first authoring pilot

Recommended: one mechanism-centered slice of the industry-DSGE corpus. It is current, technically rich,
and already exposes the exact failure: strong content without a global spine.

### Decision 3: Set the evidence bar before building

Recommended: require success on the manual industry-DSGE pilot and one BGS transfer before creating a new
skill, and require skill success plus restart failure before building a runtime.

## Alternative Explanations And Falsifiers

| Alternative | Why plausible | Current evidence | Test that decides |
| --- | --- | --- | --- |
| Codex is simply incapable of long-form synthesis | Failures recur across months | Narrow positive controls show real local authorship ability | Manual compact-state multi-source pilot |
| The corpus is too large and heterogeneous | 102 pages and many model families impose load | Shorter synthesis also failed by deleting content; BGS has similar behavior | Six-to-eight-source bounded pilot followed by scale-up |
| The user changed the target repeatedly | Expectations evolved from reports to literature survey to research program | "No spine," "filenames as substance," and "logbook" recur before current lane | Apply predeclared reader questions and unchanged output contract |
| Insufficient domain knowledge is the main cause | DSGE synthesis is technically difficult | User judged original content good; failure is organization and motivation | Expert checks science separately from reader coherence |
| More review will solve it | Reviews find defects and sometimes improve local slices | Multiple accepted reviews preceded direct-reader rejection | Blind early reader evaluation versus additional internal rounds |
| More governance will solve it | Gates corrected real false-success behavior | Governance-rich artifacts still failed and product remained narrow | Freeze governance and test compact authoring loop |
| A better prompt alone is enough | Positive controls respond to clear prompts | Long-horizon transfer is unproven | Strong prompt versus skill/state/runtime ladder |
| Multiple agents caused the failure | Shared lanes fragment ownership | Failures predate current parallel work and occur in single-agent sequences | Single-owner bounded pilot, then controlled handoff test |

## Confidence Assessment

| Claim | Confidence | Basis |
| --- | --- | --- |
| The existing proposal primarily operationalizes authority control, not generative research judgment | High | Proposal architecture, state schema, action ontology, benchmark tests, and runtime payload |
| Governance success was repeatedly promoted into local completion without scientific/reader value | High | Mission history, product audit, 25-case writing audit, remedy ledger |
| No operational learning loop connects failure memory to future authoring action | High | Repository artifacts and runtime inspection; no retrieval/credit-assignment mechanism found |
| A compact argument-first state is the best next intervention | Medium-high | Cross-case failure pattern and three bounded positive controls; not yet prospectively tested |
| A new runtime will be necessary | Low/not established | A skill or manual workflow may be sufficient; runtime requires a demonstrated restart gap |
| The base Codex model is the dominant cause | Unsupported | Repository incentives and architecture explain much of the behavior; no controlled model comparison |

## Red Team Of The Remedy Program

### Risk 1: Epistemic state becomes another schema wall

This is the most likely recurrence. Mitigation: begin manually with five compact objects; reject any field
that does not change source selection, interpretation, section order, or reader outcome.

### Risk 2: Argument-first becomes overconfident storytelling

An explicit spine can tempt the author to force evidence into a clean narrative. Mitigation: retain
candidate explanations, source/result/inference boundaries, contradictions, and falsifiers. Integrity
remains a veto.

### Risk 3: Cold-reader tests reward rhetoric over science

A persuasive but wrong story can read well. Mitigation: keep scientific progress, reader learning, and
integrity as separate ledgers. Reader success cannot certify mathematical or source correctness.

### Risk 4: The skill overfits the industry-DSGE case

Mitigation: require BGS transfer and a held-out third corpus before promotion.

### Risk 5: The PI still supplies the spine through feedback

This would hide failure. Mitigation: freeze reader questions and target before drafting; record every PI
intervention and distinguish scientific decisions from direction repairs. Repeated direction repair is a
failed autonomy result.

### Risk 6: The program again builds infrastructure before evidence

Mitigation: manual pilot first, skill second, runtime only after demonstrated restart failure. Each later
layer must beat the simpler prior layer.

## Final Classification

The canonical AI Junior PI proposal was not foolish, and the prototype was not worthless. The proposal
identified real authority and continuity failures, and the implementation proved several bounded
engineering mechanisms. The program failed badly relative to the larger mission because it mistook
those mechanisms for a theory of research judgment.

The existing system is correctly classified as:

```text
useful optional research-integrity and restart prototype
with no demonstrated scholarly-authoring or scientific-autonomy advantage
```

The missing capability is:

```text
an epistemic authoring loop that converts questions, competing explanations,
and evidence updates into a necessary reader argument and research frontier,
and that learns which authoring policy to use from observed failures
```

The next justified action is not implementation. It is a PI decision on the product split, followed, if
accepted, by one manual argument-state pilot. Building another controller before that pilot would repeat
the root failure diagnosed here.

## Evidence And Run Note

This was a read-only causal audit plus two new documentation artifacts: the audit plan and this result.
No proposal, runtime, mission-control state, skill, literature dossier, or source code was changed. No
model/API execution, GPU use, scientific experiment, or external worker was used. The canonical proposal
TeX and PDF hashes matched the proposal manifest during inspection. Mission-control structural
validation passed; that pass is control-plane evidence only.

The official Codex manual helper could not resolve `developers.openai.com` from the sandbox. The
configured official documentation MCP was used instead to inspect the current customization overview.
The documentation supports the limited surface claim about `AGENTS.md`, memories, and skills; it does
not establish the repository-specific behavioral causes above, which come from local evidence.

| External source access record | Value |
| --- | --- |
| Source | OpenAI, `Customization` |
| Stable URL | `https://learn.chatgpt.com/docs/customization/overview` |
| Retrieved | 2026-07-18 through the configured official OpenAI documentation MCP |
| Local copy/hash | No local body saved; hash not available from the MCP response |
| Role | Establish the documented roles of `AGENTS.md`, memories, skills, MCP, and subagents |
| Non-claim | Does not prove a model-internal learning mechanism or any repository-specific causal claim |
