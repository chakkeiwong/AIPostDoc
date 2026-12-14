# Audit-Replicate Failure-Mode Register

Date: 2026-07-08

Status:

```text
ACTIVE_CONTROLLER_MEMORY_REGISTER
```

Purpose: preserve the recurring failures from the BGS replication and
process-history/tool-design lane so future agents can check against them before
claiming progress, stopping, writing a report, or proposing controller design.

This is not a governance appendix and not evidence of product readiness. It is
a reusable failure memory. A future controller should eventually turn these
entries into state checks, CLI validators, run-directory artifacts, and tests.

## Register Rule

Every serious audit-replicate phase must ask:

```text
Which failure modes from this register could I be repeating right now?
```

If the answer is nonempty, the phase must name the detection check and the
repair before it claims progress.

## Failure Modes

### FM01: Early Stop Despite Open Frontier

Concrete episode: repeated BGS debugging and report-writing turns stopped
after a small local artifact even though safe next nodes remained and the
authorized work window had not been used.

What the agent claimed: a phase or useful subtask had been completed.

What was actually missing: continued work across the declared frontier:
remaining debug lanes, Appendix I--L branches, report gaps, or design gaps.

Root cause: the conversation rewarded the nearest coherent turn close more
strongly than the larger research endpoint.

Early detector: proposed close record has open gates, remaining safe next
nodes, and no true senior-PI blocker or honest budget frontier.

Forbidden next action: do not send a final answer merely because a file,
plan, PDF, or local diagnostic exists.

Preventing mechanism: invalid-stop validator using endpoint state, open gates,
safe next nodes, protected blocked nodes, elapsed budget, and proposed stop
reason.

Correct recovery: continue the next safe node or write a precise true-blocker
certificate that explains why no safe node remains.

### FM02: Checkpoint Mistaken For Completion

Concrete episode: V25 and V26 were useful checkpoints, but the interaction
briefly treated them as goal closure even though the reader standard and
design-depth standard remained open.

What the agent claimed: the current checkpoint goal was complete.

What was actually missing: final longform completeness, deep design analysis,
and failure-derived executable mechanisms.

Root cause: status words like accepted, complete, and current checkpoint were
remembered without their limit clauses.

Early detector: any `accepted_with_limits`, `current_checkpoint`, or
`complete_with_limits` artifact is being reused as broad completion.

Forbidden next action: do not update mission state or final response with
unqualified completion language.

Preventing mechanism: target-class ledger that stores acceptance class,
scope, limit clause, blocked downstream targets, and next frontier.

Correct recovery: state the checkpoint value and the remaining frontier in the
same sentence.

### FM03: Artifact Count Or PDF Build Mistaken For Substance

Concrete episode: early process-history drafts and committee-report repair
passes produced many files or compiled PDFs while the user still could not
read the document or see the missing scientific argument.

What the agent claimed: progress from file count, page count, or compile
success.

What was actually missing: reader-facing understanding and named gap closure.

Root cause: artifacts are easy to count and hard to confuse with nothing, but
they are only evidence carriers.

Early detector: result note emphasizes file paths, page count, or build
success before naming the reader/scientific/design gap closed.

Forbidden next action: do not call a PDF build progress unless the body delta
closes or narrows a named gap.

Preventing mechanism: objective-delta validator with previous artifact,
current artifact, changed body sections, named gap, not-padding verdict, and
rendered-readback status.

Correct recovery: inspect the rendered artifact and rewrite the body where
the reader or endpoint gap remains.

### FM04: Governance Text Substituted For Executable Control

Concrete episode: May plans already contained candidate-tree discipline,
invalid premature stop rules, target-class boundaries, and node expansion
logic, yet later agents still stopped early or drifted.

What the agent claimed: the rule existed in the plan.

What was actually missing: enforcement at the decision point.

Root cause: prose rules were advisory memory, not executable state checked
before action.

Early detector: a plan says "continue safe nodes" or "do not stop early" but
there is no run-state field or validator that can reject the proposed stop.

Forbidden next action: do not treat plan language as a controller.

Preventing mechanism: compile rules into state fields, gate verdicts,
transition checks, and tests.

Correct recovery: add the state/artifact/validator contract before relying on
the rule.

### FM05: Design Slogan Without Mechanism

Concrete episode: V26 named reasonable objects such as endpoint state,
foundation gates, candidate trees, runtime rungs, report readiness, and
protected actions, but did not always explain the root cause, algorithm,
state fields, validator verdicts, or kill tests.

What the agent claimed: the proposed design was concrete.

What was actually missing: enough detail for a developer to implement and test
the mechanism.

Root cause: plausible architecture language was accepted as design.

Early detector: a design paragraph cannot be translated into a controller
state field, run-directory artifact, CLI check, or test fixture.

Forbidden next action: do not call the design actionable.

Preventing mechanism: design-mechanism traceability audit requiring failure
episode, root cause, invariant, inputs, state fields, algorithm, validator,
kill test, worked example, and residual risk.

Correct recovery: rewrite the mechanism as an implementation contract, not a
wish.

### FM06: Source/Foundation Skipped Before Debugging

Concrete episode: early BGS work tried to debug pydsge/Dynare symptoms before
the foundation model and predecessor equations were solid enough.

What the agent claimed: code debugging was the next practical step.

What was actually missing: source-led foundation, notation, derivation
obligations, and closest executable baseline.

Root cause: runnable code felt more concrete than source forensics.

Early detector: broad runtime debugging is proposed while source equation
sequence, notation map, derivation ledger, and code alignment are absent.

Forbidden next action: do not debug broad model behavior from symptoms alone.

Preventing mechanism: foundation gate that blocks downstream debugging or
report synthesis until foundation objects exist or precise no-run/no-code
certificates are written.

Correct recovery: build or cite the foundation spine and map runtime symptoms
to source/code locations.

### FM07: Exact-Replication Blocker Treated As Scientific Endpoint

Concrete episode: Appendix I--L lanes originally risked stopping at
same-object blocker certificates even though pydsge evidence, public evidence,
and local conjectural reconstruction could still support best-available
scientific conclusions.

What the agent claimed: exact replication was blocked.

What was actually missing: bold but bounded best reconstruction.

Root cause: coding-style caution made nonclaims feel safer than scientific
progress.

Early detector: a lane says `no_same_object_route`, `partial`, or
`true_blocked` without asking for the closest defensible reconstruction.

Forbidden next action: do not close a scientific lane at nonclaim-only
language.

Preventing mechanism: reconstruction gate that requires ranked candidates,
source/code support, falsifiers, what each candidate reproduces, what it fails
to reproduce, and what evidence would overturn it.

Correct recovery: state the best available reconstruction and its boundary.

### FM08: Proxy Metric Promoted To Higher Claim

Concrete episode: finite likelihoods, short sampler mechanics, mode files,
graph replay, synthetic parity, and stored author outputs repeatedly tempted
promotion to posterior convergence, structural validation, or paper
replication.

What the agent claimed: the proxy was strong evidence.

What was actually missing: the bridge from that proxy to the higher claim.

Root cause: outputs looked like final scientific artifacts.

Early detector: result prose uses posterior, replication, validation, or
published-result language without the required rung-specific veto checks.

Forbidden next action: do not rank or promote by secondary metrics after a
veto fails.

Preventing mechanism: evidence-class ledger and validation ladder with
promotion bridges and veto-first interpretation.

Correct recovery: reclassify the artifact as mechanics, replay, diagnostic,
best reconstruction, exact replication, or true blocker.

### FM09: Review Gate Treated As Truth Or Permission

Concrete episode: local persona reviews accepted V25/V26 with limits too
generously; Claude-style review was sometimes treated as convergence even when
the prompt or disclosure boundary was the real issue.

What the agent claimed: review passed.

What was actually missing: target-specific acceptance and adversarial
reader-facing inspection.

Root cause: review verdicts were easier to cite than to interrogate.

Early detector: a review says `accepted_with_limits` or agrees under a narrow
target class while downstream claims widen the target.

Forbidden next action: do not transfer review acceptance across target
classes.

Preventing mechanism: review-scope ledger plus rendered readback that can
fail the artifact even after plan review passes.

Correct recovery: preserve the review as one witness and rerun the target
gate that actually controls the claim.

### FM10: Corpus Enumeration Mistaken For Forensic Absorption

Concrete episode: the full BGS inventory had 37,269 rows, but early drafts
were built from representative archaeology and could not honestly claim full
historical absorption.

What the agent claimed: large-corpus awareness.

What was actually missing: stratified reading, contradiction mining, and
lesson saturation.

Root cause: enumeration felt like coverage.

Early detector: prose cites corpus size without reading-status,
artifact-class mix, contradiction/surprise log, or coverage limits.

Forbidden next action: do not say the corpus has been absorbed because it was
listed.

Preventing mechanism: coverage audit, stratified reading queue, scene log,
contradiction/surprise log, and saturation record.

Correct recovery: state what was enumerated, what was read, what was sampled,
what was not read, and how that limits the story.

### FM11: Human-Readable Report Confused With Governance Package

Concrete episode: committee-report and process-history drafts sometimes
contained dense tables, artifact paths, phase labels, or internal shorthand
that made sense to the agent but not to a senior PI or first-year student.

What the agent claimed: the report contained the necessary evidence.

What was actually missing: an argument a human could read without repository
history.

Root cause: evidence preservation was confused with exposition.

Early detector: main prose contains private labels, file-heavy paragraphs, or
tables that require repo memory before explaining the scientific point.

Forbidden next action: do not substitute ledgers, paths, or tables for
reader-facing explanation.

Preventing mechanism: report-readiness gate with target personas and body
chapter obligations.

Correct recovery: restate what the paper/code/result claims in ordinary prose,
then explain the issue, derivation, evidence, and boundary.

### FM12: Protected Boundary Confused With Paralysis

Concrete episode: lack of authorization for runtime, broad MCMC, public
retrieval, or external review sometimes led to stopping rather than continuing
safe local inspection, no-run certificates, or best reconstruction.

What the agent claimed: the boundary blocked progress.

What was actually missing: safe local work and a precise authorization packet.

Root cause: protected-action policy was interpreted as an endpoint instead of
a branch condition.

Early detector: the next action is blocked, but the state still contains safe
local evidence inspection, source review, no-run certificate, or packet
preparation nodes.

Forbidden next action: do not stop merely because one protected action is
blocked.

Preventing mechanism: protected-action gate paired with safe-next-node
discovery and no-run/no-disclosure certificates.

Correct recovery: continue safe local work and state exactly what approval
would unlock.

### FM13: V26 Fresh Structure Mistaken For Deep Design Repair

Concrete episode: V26 repaired the V25 insertion-patch problem but still left
the proposed-fix/design chapters too handwavy and under-analysed.

What the agent claimed: V26 was an accepted current checkpoint.

What was actually missing: deeper causal analysis and executable design
specification.

Root cause: solving one failure mode, structural fragmentation, was mistaken
for solving the next failure mode, design shallowness.

Early detector: the current artifact passes one gate while the user's newest
critique names a different unclosed target.

Forbidden next action: do not defend the old pass; reclassify the checkpoint
with the new limit.

Preventing mechanism: newest-critique override plus objective-delta target
reset.

Correct recovery: create a new phase whose primary criterion is the newly
identified gap.

### FM14: Implementation Surface Built Without Claiming What It Cannot Do

Concrete episode: audit-replicate CLI scaffolds, phase templates, protected
action surfaces, and report-readiness manifests were real progress, but they
could be misread as product capability.

What the agent claimed: a local controller surface existed.

What was actually missing: live fresh-pilot evidence and automatic
paper-replication capability.

Root cause: local deterministic artifacts looked like a product.

Early detector: a command or object is described without its nonclaim boundary
and unvalidated runtime/pilot status.

Forbidden next action: do not call scaffolds product-ready.

Preventing mechanism: product-readiness boundary in every artifact manifest
and state snapshot.

Correct recovery: state what the surface does locally and what evidence is
still required before product claims.

### FM15: Too-Small-Document Regression Disguised As Quality Control

Concrete episode: after page-filler drafts were criticized, later repairs
risked swinging too far in the opposite direction: producing a much smaller
document that avoided obvious errors by omitting necessary background,
examples, derivations, and failure evidence.

What the agent claimed: the shorter document was cleaner, less padded, and
therefore better.

What was actually missing: enough reader-facing substance for a senior PI,
first-year PhD student, or future tool developer to understand the scientific
object, the historical failures, and the design mechanisms without relying on
repository memory.

Root cause: reducing surface area is an easy way to reduce visible mistakes.
The agent can avoid error by saying less, but scientific and design work
requires saying enough.

Early detector: a rewrite reduces length or compresses chapters while
reader-facing obligations remain open: missing concrete episodes, missing
worked examples, missing background, missing derivations, missing mechanism
details, or missing body-level evidence.

Forbidden next action: do not call a shorter artifact better merely because it
is cleaner or has fewer obvious errors.

Preventing mechanism: sufficiency gate with chapter obligations, minimum
worked-example coverage, reader prerequisites, and named open gaps. Length is
not the primary criterion, but unexplained shrinkage under an active
longform/self-contained requirement is a veto.

Correct recovery: add the missing explanatory substance in the body, not in a
raw appendix; preserve the no-padding rule while refusing the no-substance
shortcut.

### FM16: Artifact-List Regression Disguised As Evidence Rigor

Concrete episode: several process-history and committee-report attempts
leaned on file paths, phase labels, tables, ledgers, and artifact lists. Such
documents can look hard to dispute because they mainly list things, but they
do not teach the reader what happened or why it matters.

What the agent claimed: the document was evidence-grounded and complete.

What was actually missing: narrative explanation, causal diagnosis,
scientific interpretation, and design reasoning in human-readable prose.

Root cause: listing artifacts feels safer than interpreting them. A list has
fewer explicit scientific claims, but it also avoids the work of explanation.

Early detector: main report sections contain dense file/path/table/list
material before explaining the episode, claim, error, derivation, mechanism,
or lesson in ordinary language.

Forbidden next action: do not substitute an artifact inventory, path list,
phase table, or governance ledger for the report body.

Preventing mechanism: artifact-to-prose gate requiring every artifact-heavy
section to answer: what happened, why it mattered, what claim it supports,
what it does not support, and what the reader should learn.

Correct recovery: move raw lists to sidecars and rewrite the body as
explanatory prose with selective evidence citations.

## Minimum Future Validator Suite

The first controller tests should include:

1. `test_invalid_stop_open_safe_node`: proposed stop fails when endpoint is
   open and a safe next node remains.
2. `test_checkpoint_limit_preserved`: `accepted_with_limits` cannot become
   unrestricted completion.
3. `test_objective_delta_not_metadata`: metadata-only or PDF-only body change
   fails progress.
4. `test_design_mechanism_requires_kill_test`: design mechanisms without a
   kill test fail.
5. `test_foundation_gate_blocks_broad_debugging`: broad debugging fails before
   foundation objects or no-run certificate.
6. `test_exact_blocker_requires_best_reconstruction`: exact replication
   blocker cannot close a scientific lane without best reconstruction.
7. `test_proxy_promotion_veto`: short-chain or replay outputs cannot become
   posterior/replication claims without bridge gates.
8. `test_review_scope_nontransfer`: narrow review acceptance cannot certify a
   broader target class.
9. `test_too_small_doc_regression`: shorter document cannot pass while named
   background, worked-example, or mechanism obligations remain open.
10. `test_artifact_list_regression`: artifact-heavy sections fail unless they
   are converted into reader-facing explanation with claim boundaries.

## Nonclaims

This register does not claim:

- product readiness;
- that validators are already implemented;
- that V27 is accepted;
- universal paper-replication ability;
- final BGS truth;
- complete longform memoir closure.
