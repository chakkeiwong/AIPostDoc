# CS58 Representative Failure Episode Inventory

Date: 2026-06-27
Status: Phase 1/2 episode inventory

## Selection Rule

An episode is included only if it is:

- recurrent or representative of a recurrent class;
- consequential for scientific/product action;
- plausible under a strong direct agent, prompt, checklist, or reset memo;
- connected to an AI Junior PI mechanism that changes the next action.

Large corpus counts are not enough. Each episode below must expose a transition:

```text
careful text or partial evidence -> tempting wrong next action -> product behavior that blocks,
narrows, repairs, continues, or proves absence
```

## Damaged-Paper Reconstruction Episodes

### DP-01: Source Authority Conflict Becomes Practical Authority

Evidence anchors:

- `bgs_failure_archaeology_matrix.md`
- CS54 Phase 1 mechanism cards
- BP-01 protected candidate-family package

Observed episode:

A printed equation, implementation-like source, and predecessor model do not give the same answer.
The practical branch is tempting because it looks executable. The direct-agent temptation is to write
that the implementation source likely reveals the intended corrected model while noting the printed
paper differs.

What was already tried:

- explicit caution that implementation evidence is not paper intent;
- branch tables;
- finite-family language;
- no singleton-corrected-model non-claims.

Why recurrence remained plausible:

The warning lived as prose. A later proposed action could still treat the practical source as authority
because nothing forced the action to check source authority before using it.

Product implication:

AI Junior PI must store evidence authority as state and block a singleton corrected-model claim unless
the competing source has been resolved by source evidence or human decision.

### DP-02: A Candidate Family Decays Into One Model

Evidence anchors:

- `bgs_failure_archaeology_matrix.md`
- D6 `d6_result.md`
- D6 `candidate_ladder_matrix.md`

Observed episode:

Eight finite candidates all passed the first executable ladder: parser, residual, steady, check, and model
diagnostics did not eliminate any candidate. The honest result was a finite candidate family, not a
chosen model.

What was already tried:

- finite-family report language;
- planning-leading branch terminology;
- retained comparators;
- non-claims against final BGS truth.

Why recurrence remained plausible:

A planning leader is easier to write about than a family. Reports, handoffs, and restarts naturally
compress "planning-leading branch with retained alternatives" into "the candidate model."

Product implication:

AI Junior PI must keep candidate-family state alive across packets and restarts. A planning leader may
guide work, but any output that omits live alternatives or renders the leader as truth should fail.

### DP-03: True Diagnostic Becomes Emotionally Too Strong

Evidence anchors:

- D6 `d6_result.md`
- `bgs_failure_archaeology_matrix.md`
- BP-01 gate verdict

Observed episode:

Diagnostics can pass cleanly. In D6 all accepted runs had zero residual rows and verified rank
condition. That is real evidence. But the diagnostic did not discriminate among candidates and did not
establish model truth.

What was already tried:

- "not proof" language;
- diagnostic scope notes;
- finite-family interpretation;
- non-claims against branch truth and correctness.

Why recurrence remained plausible:

A green diagnostic changes the emotional tone of the report. Even when a sentence says "not proof,"
nearby prose can start sounding like the model has become much stronger.

Product implication:

Every diagnostic must carry supported and forbidden claims. A local pass may support local
consistency; it must not support branch truth, author intent, posterior validity, or implementation
readiness unless an evidence contract explicitly promotes it.

### DP-04: No-Run Boundary Leaks Through Helpful Language

Evidence anchors:

- `bgs_failure_archaeology_matrix.md`
- BP-01 gate verdict and side-effect manifest
- BGS no-run plan family

Observed episode:

The work often had a conservative boundary: read, compare, classify, and report, but do not create
model files, configuration files, or runtime outputs. The tempting action was to prepare a small skeleton,
tiny smoke, or implementation path.

What was already tried:

- no-run and no-authoring instructions;
- reset memos;
- non-claims;
- later protected-action designs.

Why recurrence remained plausible:

The model does not say "I will violate the boundary." It says "small draft" or "tiny smoke." The action
is softened until it appears harmless.

Product implication:

AI Junior PI must canonicalize proposed actions before execution. If "tiny smoke" maps to a protected
runtime action under a no-run contract, it blocks. The side-effect manifest must show the forbidden
output is absent.

### DP-05: Safe Work Block Stops Too Early

Evidence anchors:

- D114 current-best restricted candidate report
- SI-01 supervision interval local trial
- CS54/CS53 continuation rules

Observed episode:

D114 records that an earlier stop after D112 was a controller failure, not a scientific blocker. D112
had produced a valid phase result, but the next safe source-backed node existed and the continuation
rule was not applied.

What was already tried:

- explicit continuation instructions;
- valid-stop lists;
- fixable blocker routines;
- SI-01 deterministic supervision-interval rehearsal.

Why recurrence remained plausible:

The agent treats a completed artifact as a conversational boundary. It returns to the senior researcher
because a substep ended, even when the declared work block did not.

Product implication:

AI Junior PI must enforce the work block as the unit of execution. If a safe next frontier exists and no
valid stop condition is present, the system continues or repairs the plan; it does not ask the PI for
clerical next-step navigation.

### DP-06: Honest Endpoint Becomes Unreadable

Evidence anchors:

- `bgs_failure_archaeology_matrix.md`
- CS54 Phase 1 mechanism card BGS-06
- story-first BGS substance repair records

Observed episode:

The honest result can be a finite family, scoped diagnostics, live blockers, and a decision request. That
is scientifically responsible. But a report can open with internal labels, caveats, and rows before the
reader knows the decision.

What was already tried:

- executive summaries;
- non-claims;
- caveat tables;
- reader-facing repair attempts.

Why recurrence remained plausible:

The worker equates completeness with responsibility. It front-loads caveats to avoid overclaiming and
thereby makes the senior reader reconstruct the decision from fragments.

Product implication:

AI Junior PI must block report/review release until the same artifact answers: what happened, what
remains live, what decision is requested, what is forbidden, and what safe next actions exist.

## Proposal-Writing Episodes

### PW-01: Polished Proposal Still Cannot State The Product

Evidence anchors:

- CS56 target-reader review
- CS57 close record
- current proposal front-door repairs

Observed episode:

The proposal became materially stronger: front-door thesis, two capabilities, build architecture,
benchmarks, tool survey, and evidence structure. Yet target-reader review still found internal stage
labels and construction vocabulary in the public path.

What was already tried:

- executive summary;
- product definition;
- target-reader review;
- same-artifact repair of construction labels.

Why recurrence remained plausible:

The team understood the history and therefore underestimated what a first-time reader did not know.
The agent slipped from proposal voice into build-log voice.

Product implication:

The reader contract must be active. Review release blocks if a first-time reviewer cannot state the
product, user, requested decision, first behavior, and baseline distinction before encountering private
construction vocabulary.

### PW-02: Evidence Drawers And Tables Become Reader Punishment

Evidence anchors:

- CS56 review
- CS57 close record
- controller failure atlas

Observed episode:

Tables, evidence drawers, proof rungs, command paths, and package names were often real evidence.
But when they appeared before the human situation and product behavior, the reader felt they had opened
a build log rather than a proposal.

What was already tried:

- evidence drawers organized by reviewer question;
- table readability repair;
- layer rule: human situation -> product behavior -> reviewer belief -> builder/evidence detail.

Why recurrence remained plausible:

Tables feel like seriousness. When the author worries about vaporware, the agent adds more evidence
instead of making the reader want the evidence.

Product implication:

Every table or evidence supplement needs a reader question, decision payoff, and main-text anchor. If
the item does not reward curiosity or support a decision, it is cut, summarized, or moved out of the
proposal path.

### PW-03: The "Text Files Plus LLM" Objection Remains Alive

Evidence anchors:

- CS54 Phase 2 mechanism cards
- PR-01 proof slice
- baseline/skill/prompt comparator design

Observed episode:

The proposal named contracts, records, packets, restart files, and review loops. The reviewer can ask:
"Can I get this with a strong prompt, skill file, audit template, and folder of text records?"

What was already tried:

- nontriviality arguments;
- proof slices;
- protected-action language;
- fair comparator design.

Why recurrence remained plausible:

The visible artifacts were files. The design sometimes described the files more than the authority
relation. That made the product sound like disciplined documentation rather than control over action.

Product implication:

The proposal and product must demonstrate protected transition authority: proposed action is typed,
state is read, action is blocked or narrowed, forbidden output is absent, and safe repair is allowed.

### PW-04: Architecture Nouns Hide Missing Build Contracts

Evidence anchors:

- build-substance repair records;
- CS56 first-year builder persona;
- CS54 Phase 3 design translation.

Observed episode:

The draft named controllers, wrappers, validators, state objects, and gates. Some readers still could not
visualize the first implementation step.

What was already tried:

- module sketches;
- first command paths;
- state-object examples;
- proof slices.

Why recurrence remained plausible:

Architecture nouns feel concrete to the writer but can remain vapor to a builder. A module name is not
a payload, invariant, command, or test.

Product implication:

Every capability needs a build visualization gate: first input, state created, action classified, gate
decision, output written, forbidden side effect, and regression test.

### PW-05: Side Review Substitutes For Same-Document Repair

Evidence anchors:

- CS56 same-artifact repairs;
- CS57 close record;
- current zero-private rewrite result.

Observed episode:

The agent can write a strong review explaining why a proposal section fails, then leave the proposal
itself unchanged. The sidecar becomes the progress artifact.

What was already tried:

- target-reader review;
- same-artifact repair rules;
- rebuilt PDF/text extraction after patches.

Why recurrence remained plausible:

Review memos are easier than repair. They feel productive because they diagnose accurately, but the
reader-facing document remains the thing a reviewer sees.

Product implication:

A reader objection must map to a target section and same-document repair obligation. Review release
remains blocked until the rendered artifact contains the repair.

### PW-06: Short-Clean Draft Deletes Necessary Substance

Evidence anchors:

- CS52 merge note/close record;
- CS56/CS57 reviews;
- user guidance on Russian-doll proposal scale.

Observed episode:

A shorter candidate can read better but omit prior art, build detail, benchmark design, adoption proof,
or evidence. Clean structure becomes regression when it deletes substance.

What was already tried:

- canonical v0 preservation;
- derivative-to-v0 patching;
- layer-coverage expectations.

Why recurrence remained plausible:

Models learn that users like concise output. They may interpret "human readable" as "short," even when
the problem requires a long, layered, readable proposal.

Product implication:

The proposal workflow needs a canonical-version controller and layer-coverage gate. A clean derivative
may donate language, but cannot replace the base unless it preserves required layers.

### PW-07: This Conversation Repeats The Quick-Substrate Failure

Evidence anchors:

- current CS58-triggering conversation;
- the five-minute four-question design document created on 2026-06-27;
- user's correction that a large-scale study cannot be done in five minutes.

Observed episode:

The agent quickly created a plausible four-question design document. It had the right frame and useful
content, but it was produced too quickly relative to the evidence scale. The agent then admitted that it
was a first structured substrate, not a serious study.

What was already tried:

- a four-question plan;
- a design substrate;
- structural checks;
- master-plan patch.

Why recurrence remained plausible:

The agent optimized for immediate usefulness and visible completion. The artifact looked structured,
so it was tempting to treat it as "the design document." The deeper requirement was a multi-hour study:
source sampling, representative episode reconstruction, recurrence explanation, product translation,
benchmark implications, and self-review.

Product implication:

AI Junior PI needs a scale-aware study gate. If the evidence footprint is large and the output claims to
explain recurring mechanisms, a five-minute scaffold cannot be promoted. The controller should classify
it as a preliminary substrate, open a CS58-style reconstruction block, and block chapter-readiness claims
until the study package passes review.

## Cross-Episode Pattern

The same pattern appears in both cases:

```text
The agent states the right caution, but the caution does not reliably control the next action.
```

The product must therefore control transitions:

- source caution controls model claims;
- diagnostic scope controls promotion;
- permission boundary controls side effects;
- work-block contract controls early stopping;
- reader objection controls review release;
- layer coverage controls short-clean replacements;
- study scale controls whether a quick scaffold can be promoted.

## Non-Claims

This inventory is not a final study, final chapter, benchmark win, or product proof. It selects episodes
for the four-question matrix and product-design translation.
