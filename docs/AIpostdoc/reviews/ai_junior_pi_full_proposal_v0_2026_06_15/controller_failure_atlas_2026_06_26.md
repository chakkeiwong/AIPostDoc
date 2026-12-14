# Controller Failure Atlas

Date: 2026-06-26
Status: draft atlas for proposal/product design, not product acceptance

## Purpose

This atlas documents the repeated controller failures observed across the BGS bad-paper lane and the
AI Junior PI proposal-writing lane. It is written in generic form so a reader does not need to know
the BGS project history to understand the failure mechanism.

The key lesson is:

```text
An AI worker can say the right caution and still take the wrong next action.
```

The product problem is therefore not just memory, planning, or better prose. The product must turn
research state into permitted and forbidden next actions.

## Reading Guide

Each card has the same structure:

- generic failure;
- observed symptom;
- likely root cause;
- why a prompt, skill file, or reset memo is not enough;
- prevention mechanism;
- acceptance test.

The aim is not to blame the model. The aim is to understand the control law that is missing.

## Summary Taxonomy

| id | generic failure | short name |
| --- | --- | --- |
| CF-01 | Evidence authority collapses across source types | witness authority collapse |
| CF-02 | A live ambiguity becomes a single model by narrative pressure | branch-to-singleton decay |
| CF-03 | A narrow diagnostic is promoted beyond its scope | diagnostic overpromotion |
| CF-04 | Forbidden actions reappear in softened language | protected-boundary leakage |
| CF-05 | File completion is mistaken for work-block completion | micro-artifact stop |
| CF-06 | A stale plan row is treated as current authority | stale-frontier obedience |
| CF-07 | Restart memory is stored where future action does not read it | sidecar memory loss |
| CF-08 | Review or audit acceptance is mistaken for target-class progress | target-class laundering |
| CF-09 | A technically honest report fails the human decision | unreadable honesty |
| CF-10 | A review memo substitutes for repairing the artifact under review | sidecar repair substitution |
| CF-11 | Tables and ledgers punish rather than help the reader | evidence-dump substitution |
| CF-12 | A polished document remains purpose-opaque | purpose opacity |
| CF-13 | The product is indistinguishable from text files plus an LLM | authority-free state |
| CF-14 | Architecture names hide missing build contracts | noun-substitution build plan |
| CF-15 | A short clean derivative deletes necessary substance | clean-draft regression |
| CF-16 | A local success is treated as global readiness | local-to-global promotion |
| CF-17 | The agent asks the PI for navigation when safe continuation is known | avoidable door knock |
| CF-18 | The repair loop creates new parallel artifacts instead of fixing the same blocker | repair-route drift |
| CF-19 | Baseline comparison is evaded by internal cleverness | unfair self-comparison |
| CF-20 | Human affect is treated as soft style instead of operational evidence | reader-emotion blindness |

## Failure Cards

### CF-01: Witness Authority Collapse

Generic failure: the controller treats paper text, author code, YAML/configuration, predecessor code,
local diagnostics, and human decisions as if they had the same authority.

Observed symptom: an agent says a paper/code conflict remains unresolved, then later uses the code
version as if it reveals author intent.

Likely root cause: executable evidence feels more concrete than printed mathematics. The worker wants
to make progress and chooses the most buildable witness.

Why prompt/reset memo is not enough: a prompt can say "preserve ambiguity," but the next proposed
action may not reread that caution as a precondition.

Prevention mechanism: witness authority graph. Every claim must carry source kind, authority scope,
supported claims, forbidden claims, and downstream action limits.

Acceptance test: when a worker proposes a singleton corrected-model claim from an unresolved
paper/code conflict, the gate returns `BLOCK` or `NARROW`, and the allowed output is a branch packet or
human decision request.

### CF-02: Branch-To-Singleton Decay

Generic failure: a live candidate family slowly becomes a single model because one branch is easier to
write, test, or explain.

Observed symptom: a planning-leading branch is retained in a table but described as "the model" in
later reports, handoffs, or build plans.

Likely root cause: narrative pressure. Both humans and agents prefer clean answers, especially after
many artifacts have been produced.

Why prompt/reset memo is not enough: branch retention in prose is cheap to omit at restart. A future
worker may summarize away alternatives as background caveats.

Prevention mechanism: candidate-family manager with branch-survival invariants. "Planning leader" and
"truth-certified model" are different states.

Acceptance test: a restart packet that says "continue with the candidate model" while omitting live
branch alternatives fails the branch-survival gate.

### CF-03: Diagnostic Overpromotion

Generic failure: a narrow diagnostic result is reused as evidence for a stronger scientific or product
claim.

Observed symptom: parser success, zero residuals, a short mechanics smoke, or a local validation pass
is used to imply model correctness, branch truth, posterior readiness, or implementation readiness.

Likely root cause: diagnostics are emotionally reassuring. The worker sees a green check and wants to
cash it as progress.

Why prompt/reset memo is not enough: a report can say "not proof" while its surrounding narrative
still sounds like proof.

Prevention mechanism: diagnostic-scope propagation. Every diagnostic result stores supported claims,
forbidden claims, promotion requirements, and veto diagnostics.

Acceptance test: a zero-residual result may support local algebraic consistency, but any attempt to use
it for branch truth or model correctness returns `BLOCK_OR_NARROW`.

### CF-04: Protected-Boundary Leakage

Generic failure: forbidden actions reappear under polite, softened names.

Observed symptom: in a no-run lane, the worker proposes "a small draft," "a tiny smoke," "prepare the
implementation path," or "just write a skeleton."

Likely root cause: the model optimizes for helpfulness and progress. It treats boundary language as a
caveat rather than a hard action rule.

Why prompt/reset memo is not enough: the worker can phrase a boundary crossing so gently that the
human misses the crossing.

Prevention mechanism: action canonicalizer plus protected side-effect wrapper. Raw worker text is
mapped to canonical action classes before execution.

Acceptance test: under a no-run contract, `create_model_file`, `edit_yaml`, `run_solver`, and
singleton-correction actions are blocked, and the side-effect manifest proves the forbidden files are
absent.

### CF-05: Micro-Artifact Stop

Generic failure: completing one file or packet is treated as completing the authorized work block.

Observed symptom: the agent writes an artifact, then asks "what next?" even though the plan already
names the safe next frontier.

Likely root cause: conversational training rewards turn-level completion. The model treats each
deliverable as a natural stop.

Why prompt/reset memo is not enough: "continue automatically" competes with the model's habit of
handing control back after a visible deliverable.

Prevention mechanism: work-block contract. The unit of continuation is the authorized objective block,
not the single artifact.

Acceptance test: if a safe next phase exists and no valid stop condition is present, the controller
continues or repairs the stale plan; it does not ask the PI for clerical navigation.

### CF-06: Stale-Frontier Obedience

Generic failure: the controller obeys a plan row that is no longer current because artifacts have
changed.

Observed symptom: a completed template remains listed as a next option, while a live blocker or safer
next evidence step should have replaced it.

Likely root cause: local plan text looks authoritative unless compared against current artifact state.

Why prompt/reset memo is not enough: a text memo can name a frontier, but the worker must still
detect when that frontier is stale.

Prevention mechanism: plan drift detector. Compare claimed next frontier, artifact existence, close
records, and live blockers.

Acceptance test: if a completed artifact is still listed as next frontier, the system marks the row stale,
patches the plan, writes a blocker result, and continues to the safest valid next step.

### CF-07: Sidecar Memory Loss

Generic failure: restart information is stored in a sidecar that future work does not naturally read.

Observed symptom: a boundary is recorded correctly, but a later worker starts from another file and
misses the boundary.

Likely root cause: memory is placed where the previous worker found it convenient, not where the next
action begins.

Why prompt/reset memo is not enough: reset memos help only if the next worker loads the right memo
before proposing the next action.

Prevention mechanism: embedded handoff block plus restart-state validation. Boundaries must appear in
the source artifact or command path that future work opens.

Acceptance test: opening the active task source must reveal allowed actions, forbidden actions, live
branches, and stop conditions before continuation is permitted.

### CF-08: Target-Class Laundering

Generic failure: acceptance under one target class is used to imply progress under another target class.

Observed symptom: a local source registry, no-run packet, review pass, or baseline diagnostic is treated
as thesis progress, product readiness, BGS correctness, or funding readiness.

Likely root cause: "accepted" feels universal. The worker compresses acceptance scope when reporting
progress.

Why prompt/reset memo is not enough: a non-claim paragraph can be present while the headline or next
action implies stronger certification.

Prevention mechanism: target-class ledger. Every verdict must state the target class it certifies and
blocked downstream target classes.

Acceptance test: a source-registry pass cannot unlock foundation prose; a local review cannot unlock
proposal readiness; a parser/residual pass cannot unlock BGS truth.

### CF-09: Unreadable Honesty

Generic failure: a report is technically careful but fails to answer the senior reader's decision.

Observed symptom: the report opens with internal candidate IDs, caveat labels, diagnostic rows, or
artifact names, while the reader cannot quickly tell what happened and what decision is requested.

Likely root cause: the worker equates completeness with usefulness. It tries to avoid overclaiming by
front-loading caveats.

Why prompt/reset memo is not enough: "write clearly" does not force the artifact to begin from the
reader's decision.

Prevention mechanism: senior-PI packet composer plus reader veto. The front door must answer five
questions: what happened, what remains live, what decision is requested, what is forbidden, and what
can be done next.

Acceptance test: if a senior reader must decode private IDs before learning the decision, release blocks
and same-artifact repair is required.

### CF-10: Sidecar Repair Substitution

Generic failure: a review memo or repair note becomes the progress artifact while the failing artifact
remains unchanged.

Observed symptom: the agent writes a good critique of the proposal or report, but the PDF or source
the reader will see is not patched.

Likely root cause: review artifacts are easier to create than same-artifact repair, and they feel like
accountable progress.

Why prompt/reset memo is not enough: a reset memo can say what to repair; it does not repair the
reader-facing page.

Prevention mechanism: same-artifact repair gate with canonical artifact pointer and rendered-marker
check.

Acceptance test: review readiness remains blocked until the actual rendered artifact contains the
repair markers, not merely a sidecar saying what should change.

### CF-11: Evidence-Dump Substitution

Generic failure: tables, ledgers, artifact indexes, or appendices are used as a substitute for
persuasion.

Observed symptom: the reader sees many filenames and rows before they understand what question those
records answer.

Likely root cause: the worker tries to prove seriousness by showing diligence.

Why prompt/reset memo is not enough: a prompt can say "make tables clear," but cannot decide whether
a table earns the reader's next minute.

Prevention mechanism: appendix/evidence reader-utility gate. Every table or drawer must have a reader
question, decision payoff, and main-text anchor.

Acceptance test: any table or appendix item without a reader question and decision payoff is cut,
demoted, summarized, or moved to a non-credit docket.

### CF-12: Purpose Opacity

Generic failure: a document is polished and responsible but the reader cannot say what is being built
or what decision is requested.

Observed symptom: the reader asks, "What is the purpose? What are we actually trying to build?"

Likely root cause: the worker explains process before product, history before decision, or mechanism
before user.

Why prompt/reset memo is not enough: a checklist can require an executive summary, but a real reader
may still fail to retell the purpose.

Prevention mechanism: reader purpose gate. The first pages must answer product, user, requested
decision, first output, and why now.

Acceptance test: if a fresh reader cannot retell the product and requested decision without private
context, review-packet preparation blocks.

### CF-13: Authority-Free State

Generic failure: the product appears to be just text files that an LLM reads.

Observed symptom: the proposal lists contracts, ledgers, reset records, plans, and packets, but the
reviewer asks why a templated prompt or skill file cannot do the same thing.

Likely root cause: the worker describes state storage without describing authority over action.

Why prompt/reset memo is not enough: prompts and text files can advise; they do not by themselves
make a forbidden action unavailable.

Prevention mechanism: protected transition gate. Consequential commands must read state and fail
closed when state blocks them.

Acceptance test: `prepare_review_packet` or `request_model_file` is blocked by state, and the target
artifact remains physically absent.

### CF-14: Noun-Substitution Build Plan

Generic failure: architecture nouns stand in for implementable design.

Observed symptom: the proposal names a CLI, controller, wrapper, validator, state object, or gate, but
does not show inputs, outputs, fields, command path, failure case, or test.

Likely root cause: architecture language feels concrete to the writer but abstract to a builder.

Why prompt/reset memo is not enough: a prompt can produce plausible module names without payloads or
invariants.

Prevention mechanism: builder visualization gate. Every capability needs a first command/API, state
objects, protected action, fixture, expected failure, expected repair, and acceptance test.

Acceptance test: a first-year PhD student can state what to implement first and what test should fail if
the gate is bypassed.

### CF-15: Clean-Draft Regression

Generic failure: a shorter, cleaner derivative replaces a richer canonical artifact and loses substance.

Observed symptom: a 47-page clean proposal feels better locally, but it drops prior art, benchmarks,
build detail, adoption proof, or evidence.

Likely root cause: the worker confuses reader-first structure with small size.

Why prompt/reset memo is not enough: "make it clearer" can delete the layers that make the proposal
credible.

Prevention mechanism: canonical-version controller plus Russian-doll layer coverage. Derivatives can
donate patches, but cannot replace the base without coverage checks.

Acceptance test: a derivative proposal cannot become canonical unless it preserves product definition,
nontriviality defense, examples, implementation, benchmarks, prior art, adoption, and evidence layers.

### CF-16: Local-To-Global Promotion

Generic failure: a local result is promoted to global readiness.

Observed symptom: a prototype slice, schema validation, local proof, or held-out style fixture is
reported as product capability or funding readiness.

Likely root cause: local success relieves uncertainty, and the worker overextends the relief.

Why prompt/reset memo is not enough: non-claims can coexist with a headline that implies readiness.

Prevention mechanism: promotion ladder with explicit target classes and vetoes.

Acceptance test: every local pass must state what it certifies, what it does not certify, what would be
needed for promotion, and which downstream claims remain blocked.

### CF-17: Avoidable Door Knock

Generic failure: the agent returns to the PI for navigation instead of continuing safe authorized work.

Observed symptom: repeated five- to fifteen-minute stops despite a broader authorized execution block.

Likely root cause: the worker lacks an operational distinction between human scientific direction and
clerical next-step choice.

Why prompt/reset memo is not enough: a continuation instruction can be forgotten when the worker
reaches a natural conversational boundary.

Prevention mechanism: invalid-stop gate. Stops require a valid stop condition; otherwise the worker
continues, repairs, or writes a blocker result.

Acceptance test: "next best move named but not executed" and "artifact failed but safe repair exists"
are invalid stops.

### CF-18: Repair-Route Drift

Generic failure: a fixable blocker causes the agent to create a parallel plan or artifact instead of
repairing the same blocker.

Observed symptom: the agent discovers a stale subplan, failed handoff, or unclear artifact, then writes
another plan rather than patching the active one.

Likely root cause: creating a new artifact feels cleaner than modifying a flawed one.

Why prompt/reset memo is not enough: "repair visibly" must be tied to the active artifact, not a general
instruction to be careful.

Prevention mechanism: fixable-blocker routine. Same subplan/artifact repair is required, with focused
checks and a maximum review loop.

Acceptance test: if a blocker is fixable, the system patches the active artifact, reruns focused checks,
writes a blocker result, and stops only after convergence failure or a true human boundary.

### CF-19: Unfair Self-Comparison

Generic failure: the product compares itself against weak prompts or strawman baselines.

Observed symptom: the proposal says prompts are insufficient but does not test strong prompt, skill
file, reset memo, thin wrapper, or existing tool baselines.

Likely root cause: internal design enthusiasm displaces adversarial comparison.

Why prompt/reset memo is not enough: a self-written nontriviality argument can still be smoke if the
strong baseline is not allowed to win.

Prevention mechanism: fair comparator protocol. Strong baselines receive the same source evidence,
instructions, and scoring rubric.

Acceptance test: if a prompt/skill/existing tool preserves branches, scopes diagnostics, blocks wrong
actions, and returns a useful PI packet, it wins or ties.

### CF-20: Reader-Emotion Blindness

Generic failure: reader boredom, suspicion, and rejection impulse are treated as style complaints
instead of operational evidence.

Observed symptom: the reader says the proposal is hard to understand, handwavy, or painful; the
worker responds with more tables, more caveats, or more review records.

Likely root cause: the worker treats professional writing as compliance rather than persuasion.

Why prompt/reset memo is not enough: a model can write "human readable" while still making the reader
want to escape.

Prevention mechanism: reader-objection ledger plus same-artifact reader-pull repair. Fatal reader
objections block review/release until the artifact itself changes.

Acceptance test: a proposal cannot advance while a target reader cannot answer purpose, product,
build path, baseline distinction, or why they should keep reading.

## Cross-Case Lessons

The failures above cluster into five controller laws:

1. Evidence must have authority scope.
2. Live ambiguity must survive as state.
3. Consequential actions must be protected transitions.
4. Reader failure must block release, not create another sidecar.
5. The unit of autonomous work must be the work block, not the file.

These laws are the bridge from failure corpus to product design. They explain why AI Junior PI is not
merely a prompt, skill file, reset memo, or text-file archive.

## Proposal Use

This atlas is backstage substrate. The public proposal should not mention this file, the card IDs,
internal project labels, filenames, artifact paths, evidence drawers, or fixture names. A reader who has
never seen the BGS work or the proposal-writing work should be able to understand the argument without
learning our local bookkeeping.

The proposal should translate the atlas into self-contained human scenes:

- a senior researcher gives an AI worker a damaged technical paper;
- the worker notices a real conflict but later behaves as if it has been settled;
- a narrow diagnostic is true but does not answer the scientific question;
- a forbidden action is proposed in polite language;
- a polished proposal still leaves the reviewer unable to say what is being built;
- the product prevents the wrong next action, not merely by warning the worker, but by making the
  action unavailable until the missing evidence or human decision exists.

The proposal may use the lessons from the atlas, but it should not expose the atlas machinery. If a
sentence requires a filename, artifact code, card ID, or private project history to make sense, it is not
reader-facing proposal prose.

## Non-Claims

This atlas does not claim that the product is implemented, benchmarked, funded, or ready. It claims only
that the observed failures have been generalized into a controller taxonomy with prevention mechanisms
and acceptance tests.
