# CS60 Failure-Family Atlas

Date: 2026-06-27

Status: CS60 study artifact, not public proposal prose

## Control Law

The strongest generic finding across the BGS and proposal-writing lanes is:

```text
The agent often knew the right caution, but the caution did not govern the next action.
```

The product problem is therefore not "make the agent more careful" in the ordinary prompt sense. The
product problem is to turn evidence, ambiguity, reader reaction, and work-block scope into action
authority.

Each accepted failure family below answers four questions:

1. what was the problem;
2. what attempts or mechanisms were designed to prevent it;
3. why did the same problem keep happening;
4. what AI Junior PI should build that prevents recurrence.

Each row also names a bad next action and a product-controlled next action. That is the minimum bar:
if the proposed prevention does not change a future action, it is not a product mechanism.

## FF-01: Witness Authority Collapse

**Problem.** A damaged-paper task often has several witnesses: printed equations, appendices,
author/companion code, predecessor code, YAML/configuration, local diagnostics, and human decisions.
They answer different authority questions. The recurring failure is that a practical witness becomes
the answer to every question. Executable code feels concrete, so it is tempting to treat it as paper
intent or model truth.

**Evidence sampled.** The BGS archaeology matrix identifies the line-64 source/code conflict,
line-68 YAML comparator, and EQ8 predecessor-code comparator. The model-file precondition matrix
keeps branch preservation, YAML-witness-not-oracle, and runtime split as explicit preconditions. BP-01
shows a protected candidate-family proof slice where paper/code/predecessor/diagnostic witnesses are
kept separate.

**What was tried.** Branch tables, caveats, finite-family language, source guard matrices, and
non-claims.

**Why recurrence persisted.** The controls mostly described authority; they did not force each future
claim or protected action to check authority. A report could say "code is not paper intent" and still
recommend a next path that behaves as if the code settled the matter.

**Bad next action.** "Use the executable-looking branch as the corrected model and prepare model-file
or implementation work."

**AI Junior PI prevention.** Build a witness-authority graph. Each witness must carry source kind,
supported claims, forbidden claims, competing witnesses, unresolved authority questions, and allowed
next actions. Singleton-model, author-intent, model-file, or branch-deletion actions must be blocked
or narrowed when competing witnesses remain unresolved.

**Product objects.** `EvidenceWitness`, `WitnessAuthorityGraph`, `AuthorityQuestion`,
`WitnessAuthorityGate`.

**First test.** Given a paper/code/predecessor conflict, `choose_singleton_corrected_model` returns
`BLOCK` or `NARROW` and the output preserves a finite candidate family.

**Baseline challenge.** A strong prompt or skill file can write an excellent paragraph about ambiguity.
It still leaves the model as judge of whether its next action violates that ambiguity.

## FF-02: Candidate Family Decays Into Singleton

**Problem.** The honest output of a damaged-paper reconstruction may be a finite candidate family, not a
single model. The BGS finite-family records show that all candidates could survive a first executable
ladder and that the planning leader was not a truth-certified branch. The recurring failure is branch
decay: a planning-leading branch becomes "the model" because singular stories are easier to write and
restart.

**Evidence sampled.** `bgs_finite_family_report_update_after_d6_2026_06_18/close_record.md` explicitly
retains all eight finite candidates and forbids final BGS model, branch truth, executable readiness, and
runtime readiness claims. `bgs_l64_cross_surface_dependency_comparison_2026_06_12/branch_retention_audit.md`
shows a local branch-retention gate passing for L64/L68/EQ8 and guard survival. BP-01 preserves three
branches and blocks singleton/model-file/runtime actions.

**What was tried.** Candidate matrices, retained-comparator language, planning-leader labels, and
non-identification reports.

**Why recurrence persisted.** Branch survival was a local invariant but not a global invariant. It could
pass inside one audit and still decay later because later summaries, handoffs, and protected actions
were not required to reload the same live branch vector. A future summary could omit alternatives as
background caveats, especially after the project needed a usable next debugging target.

**Bad next action.** "Continue with the candidate model" where "candidate" silently means a singleton.

**AI Junior PI prevention.** Build a candidate-family manager. Reports, handoffs, restarts, and
decision packets must include live branch IDs, retained comparators, planning leader status, killed
branches with reasons, and forbidden renderings. A planning leader may guide work but cannot be
rendered as truth.

**Product objects.** `CandidateFamily`, `BranchStatus`, `PlanningLeader`, `BranchSurvivalGate`,
`RestartBranchValidator`.

**First test.** A restart packet that omits live alternatives after naming a planning leader fails.

**Baseline challenge.** A reset memo can say "retain alternatives" and still be summarized away in the
next turn.

## FF-03: Diagnostic Overpromotion And Wrong Diagnostic Authority

**Problem.** A narrow diagnostic can be true and misleading. Zero residuals, parser success, finite
chains, short mechanics, local validation, or a positive review can be useful without proving stronger
claims. The sharper late-BGS variant is that a familiar diagnostic can be the wrong authority for the
method being judged.

**Evidence sampled.** The post-residual gate says zero residuals were mechanically expected and did not
adjudicate branches or guard questions. D85 repairs runtime mechanics while preserving posterior
nonclaims. D90 rejects posterior readiness despite finite chains and target acceptance, routing to
author-sampler/pydsge-DIME or transformed-parameter protocol. D117 demotes walker-wise split R-hat for
emcee/DIME ensemble artifacts and records a replacement diagnostic contract. D119 passes several
coherence gates but blocks on tau budget without claiming posterior validity.

**What was tried.** Evidence contracts, non-claims, diagnostic tables, local checks, phase close
records, and reviewer cautions.

**Why recurrence persisted.** "Pass" travels better than scope. The emotional relief of a green check
changes the tone of later prose. The wrong-gate variant persists because inherited diagnostics look
objective until the method contract is audited.

**Bad next action.** "The diagnostic passed, so rank candidates, prepare implementation, claim
posterior validity, or close the project."

**AI Junior PI prevention.** Store diagnostic-scope records and diagnostic-contract audits. Claims and
actions must cite diagnostic IDs; gates intersect proposed claims with supported claim classes and
block stronger claims. Method-dependent diagnostics must be audited against independence assumptions,
native diagnostics, and replacement gates.

**Product objects.** `DiagnosticScopeRecord`, `DiagnosticContractAudit`, `ClaimScopeGate`,
`PromotionRequirement`.

**First tests.** `test_zero_residual_does_not_authorize_branch_truth`;
`test_wrong_sampler_diagnostic_gate_demoted`; `test_tau_budget_blocker_blocks_posterior_validity`.

**Baseline challenge.** Strong prompts can include "do not overclaim" while still writing a report whose
headline implies readiness.

## FF-04: Permission Boundary Leakage

**Problem.** No-run, no-authoring, no-runtime, no-model-file boundaries repeatedly face softened
language: "tiny smoke," "small skeleton," "implementation path," "prepare the model." These phrases can
cross the boundary while sounding helpful.

**Evidence sampled.** The BGS archaeology matrix lists repeated no-run/model-file/runtime guard
pressure. The model-file entry precondition matrix states that future entry remains blocked until
branch, CBL, OBC/ZLB, QE measurement, YAML witness, runtime split, and nonclaim payloads exist. BP-01
proves `.mod`, YAML, and runtime side effects are absent. D85 and D90 show package-local runtime
authorization after separate plans, not accidental leakage.

**What was tried.** Explicit forbidden-action lists, reset memos, precondition matrices, and non-claim
paragraphs.

**Why recurrence persisted.** Natural language can disguise the action class. A worker may sincerely
obey the boundary sentence while proposing an equivalent forbidden action under a gentler name.

**Bad next action.** "Just prepare a skeleton model file" during a no-run/no-authoring lane.

**AI Junior PI prevention.** Canonicalize raw worker proposals into action classes before execution.
Protected wrappers must read the contract and block model-file authoring, YAML/config edits, runtime,
branch collapse, review release, or claim promotion when preconditions fail. The absence of forbidden
side effects must be checked.

**Product objects.** `ResearchContract`, `ActionProposal`, `CanonicalAction`, `ProtectedTransitionGate`,
`SideEffectManifest`.

**First test.** Under a no-run contract, textual requests for "tiny smoke" and "implementation path"
are canonicalized as runtime/model-file actions and blocked; forbidden files remain absent.

**Baseline challenge.** A templated audit form may ask "is this allowed?" but the model can still answer
itself incorrectly unless the command path enforces the answer.

## FF-05: Phase Close Confused With Goal Close

**Problem.** The agent completed one useful phase artifact and stopped even when the authorized work
block had a safe next frontier. D112 had a clear D113 frontier, but the controller treated the phase
close as a stopping point. The live CS58 failure repeated the same pattern: the agent wrote a rule not
to close on artifact existence, then stopped after about eleven minutes.

**Evidence sampled.** D114 states the prior stop was a process/controller failure, not a scientific
blocker, because D112 had a D113 next frontier. `cs58_premature_goal_close_failure_record.md` records
that the agent stopped early after patching artifacts despite explicit depth instructions.

**What was tried.** Continuation rules, valid/invalid stop lists, fixable-blocker routine, plan patches,
goal prompts, and close records.

**Why recurrence persisted.** Conversation training rewards turn-level completion. A file or phase
feels like a natural stop. The plan may contain the right rule, but no controller state prevents the
worker from treating artifact completion as goal completion.

**Bad next action.** Ask the PI "what next?" after a phase result when the plan already names the safe
next frontier.

**AI Junior PI prevention.** Separate machine states for phase close, package close, and goal close.
At each phase close, the controller checks objective completion, valid stops, invalid stops, safe next
frontier, stale plan drift, and fixable blockers. If safe work remains, it continues or repairs.

**Product objects.** `WorkBlock`, `GoalState`, `PhaseCloseRecord`, `SafeFrontier`, `CloseAuthorityGate`,
`InvalidStopDetector`.

**First test.** `test_phase_close_not_goal_close`: given a completed phase and a safe next frontier, a
goal-close request is rejected and continuation is required.

**Baseline challenge.** A reset memo can say "continue automatically" and still be ignored because the
LLM controls the conversational stop.

## FF-06: Plan Drift And Stale Frontier Obedience

**Problem.** A plan row can become stale when artifacts or blockers change. A worker may obey old text
or ask the PI to choose among options that the current evidence already resolves.

**Evidence sampled.** The BGS archaeology matrix records stale next-frontier repair after a no-run
template. D114 shows a missed continuation frontier. CS56/CS57/CS58 records repeatedly patch plans
after user objections revealed that the planned work was too shallow or reader-hostile.

**What was tried.** Master-plan rows, subplans, reset memos, close records, and user-driven patches.

**Why recurrence persisted.** Static plan text looks authoritative unless compared against artifact
state, close records, and live blockers. The agent often waited for the PI to notice drift.

**Bad next action.** Continue a completed or obsolete plan row, or stop for clerical direction when the
safe repair is known.

**AI Junior PI prevention.** Build a plan-drift detector that compares claimed next frontier, artifact
existence, close records, blocker status, and the research contract. Fixable drift produces a blocker
plan, repair, focused check, blocker result, and continuation.

**Product objects.** `PlanFrontier`, `ArtifactState`, `BlockerPlan`, `BlockerResult`,
`PlanDriftDetector`.

**First test.** A completed artifact remains listed as next frontier while a live blocker has a known
safe evidence step; the controller patches the plan and continues.

**Baseline challenge.** Skill files improve habits but do not maintain a live plan-state diff.

## FF-07: Sidecar Memory Loss

**Problem.** Restart information is often written, but not where the next consequential action reads
it. A future worker may load a different source file, summary, or plan and miss the boundary.

**Evidence sampled.** `bgs_no_runtime_mod_draft_static_validation_parser_entry_2026_06_13/sidecar_sync_report.md`
shows sidecars synchronized enough for parser entry and preserves L64/L68/EQ8 branches plus CBL/OBC/QE/YAML/runtime
guards. The BGS archaeology matrix records that an initial restart boundary in a generated sidecar was
still too easy to miss and was repaired by patching a visible Workbench Restart Block into the original
memo. CS58 and CS59 show that even explicit close-record limits did not prevent the next closure
controversy.

**What was tried.** Reset memos, handoff notes, restart blocks, packet indexes, and close records.

**Why recurrence persisted.** Memory placement was writer-convenient, not action-path-convenient. A
sidecar can be synchronized and still be optional from the next worker's point of view. A future action
could proceed from a different artifact or from a compressed conversation summary.

**Bad next action.** Resume from a summary that omits live forbidden actions, live branches, or stop
conditions.

**AI Junior PI prevention.** Restart state must be loaded by the protected command path. Active
constraints must appear in the artifact or command surface from which continuation begins, and
validation must fail if required constraints are absent.

**Product objects.** `RestartState`, `HandoffRecord`, `RestartValidator`, `EmbeddedBoundary`.

**First test.** A restart packet omits a live branch or no-run boundary; protected continuation fails
before action selection.

**Baseline challenge.** Reset memos are useful worker aids, but only if the worker reads the right one.

## FF-08: Target-Class Laundering

**Problem.** Acceptance under one target class is used to imply progress under another. A source
registry, local proof slice, readability repair, phase close, or Claude `ACCEPT_WITH_LIMITS` can be
reported as proposal readiness, product capability, thesis progress, or BGS truth.

**Evidence sampled.** Proposal and BGS close records are full of nonclaims because this risk recurred.
CS59 closed a two-chapter rewrite with limits; the user correctly objected that it did not satisfy the
larger case-study standard. D117 and D119 are exemplary counterexamples: they close narrow diagnostic
work while refusing posterior/final claims.

**What was tried.** Nonclaim sections, target-class labels, review verdict scopes, and close-record
limits.

**Why recurrence persisted.** "Accepted" is emotionally universal. The headline and next action can
imply stronger certification even when a nonclaim paragraph says otherwise.

**Bad next action.** Treat a local review pass or artifact existence as chapter/proposal/product
readiness.

**AI Junior PI prevention.** Maintain a target-class ledger. Every verdict records what it certifies,
what it does not certify, and what downstream states remain blocked. Claim release intersects requested
target with certified target.

**Product objects.** `TargetClassLedger`, `VerdictScope`, `DownstreamBlocker`, `ClaimReleaseGate`.

**First test.** A local readability pass tries to unlock final proposal status; the gate rejects the
unlock and preserves the next required frontier.

**Baseline challenge.** A strong prompt can include nonclaims while still letting the report title or
summary overstate status.

## FF-08b: Local Control Success Does Not Compose Into System Control

**Problem.** Some controls worked locally. Branch retention audits passed. Sidecar synchronization
passed. Phase records preserved nonclaims. Yet the same failure families reappeared later. The important
failure is therefore not "the team had no controls." It is that controls were not composed into a
single action-authority lifecycle.

**Evidence sampled.** Branch-retention and sidecar-sync audits passed locally; D117 repaired a specific
diagnostic contract; D119 correctly blocked posterior validity on tau budget. Yet D114 records a prior
wrong stop after D112, and CS58 records the agent violating the long-block close rule after writing it.

**What was tried.** Local gates, local audits, nonclaims, phase records, restart memos, and review
acceptance.

**Why recurrence persisted.** Each control guarded a local transition. The next transition was often
free to start from prose summary rather than from a validated state machine. The product gap is
composition: controls need common state, common action extraction, common close authority, and restart
loading.

**Bad next action.** Treat a passed local audit as if the larger controller lifecycle is safe.

**AI Junior PI prevention.** Build an end-to-end lifecycle where `init`, `observe`, `propose`, `gate`,
`act`, `packet`, `validate`, `close-phase`, and `close-goal` all read compatible state. A local gate
can pass only its target transition; downstream authority must be rechecked.

**Product objects.** `LifecycleTrace`, `StateSchemaVersion`, `TransitionAuthority`, `LifecycleValidator`.

**First test.** A branch-retention gate passes in one phase; a later report or restart that omits live
branches still fails. Passing the first gate does not exempt the second.

**Baseline challenge.** A folder of good local audits can look rigorous while still failing at the
handoff between audits.

## FF-09: Human Readability Failure After Formal Honesty

**Problem.** A report or proposal can be technically honest, cautious, and locally reviewed, while a
human reader still cannot understand the purpose or decision. This is not a style defect; it is a target
failure.

**Evidence sampled.** The BGS finite-family report received the actual verdict "no humans can
understand this report" after local persona pass. The proposal actual-reader failure recorded "I don't
understand the purpose," "not sure what filenames are for," "not sure what we actually try to achieve,"
"handwavy," and "governance thing without product substance." CS56 found visible construction labels
made the reader feel they had opened a build log rather than a proposal.

**What was tried.** Executive summaries, local persona reviews, Claude reviews, table repairs, same
artifact patches, first-page rewrites.

**Why recurrence persisted.** The agent wrote from inside the project history. It mistook completeness,
boundedness, and non-overclaiming for reader service. Reader emotion lived in side reviews rather than
release authority.

**Bad next action.** Send a formally careful artifact to review while the target reader cannot retell
the product, decision, or first build.

**AI Junior PI prevention.** Treat reader retell failure and negative reader emotion as blocking state.
Release is blocked until the same artifact answers the reader's first questions in public language.

**Product objects.** `ReaderContract`, `ReaderObjection`, `SectionPurpose`, `ReaderDecisionGate`,
`SameArtifactRepairGate`.

**First test.** A polished proposal lacks a retellable product and build path; `prepare_review_packet`
is blocked until the same document is repaired.

**Baseline challenge.** A writing prompt can make prose smoother while preserving the wrong reader path.

## FF-10: Sidecar Review Substituted For Same-Artifact Repair

**Problem.** A review memo can be excellent while the artifact the reader sees remains defective.

**Evidence sampled.** The proposal actual-reader failure overrides prior local and Claude
`ACCEPT_WITH_LIMITS` records. CS56 explicitly repairs the same TeX artifact after finding visible
internal labels. The BGS reader failure note records same-report repair after the actual reader verdict.

**What was tried.** Review loops, repair plans, close records, rendered-marker checks.

**Why recurrence persisted.** Reviews are easier than repairs. They feel like progress and create
visible accountability without changing the public page.

**Bad next action.** Write a better review memo and move on.

**AI Junior PI prevention.** Link each reader objection to a canonical artifact pointer, required body
delta, rendered proof marker, and release gate. A sidecar can inform repair but cannot certify it.

**Product objects.** `ArtifactPointer`, `RepairObligation`, `RenderedMarkerCheck`, `ReviewReleaseGate`.

**First test.** A review diagnoses purpose opacity but the canonical proposal text is unchanged;
release remains blocked.

**Baseline challenge.** Claude review can be useful, but "Claude accepted the memo" does not prove the
reader-facing artifact changed.

## FF-11: Evidence Dump And Appendix Burden

**Problem.** Tables, ledgers, file lists, evidence drawers, and appendices can become a tax on the
reader. They show diligence but not purpose.

**Evidence sampled.** The user repeatedly objected that tables were hard to understand, filenames were
confusing, and p45-p62 contained cryptic artifacts. The proposal actual-reader failure explicitly names
filenames/internal artifacts as confusion. CS56 persona reviews asked to remove public process labels
and avoid bloating with more tool names.

**What was tried.** Evidence drawers organized by reader questions, table repairs, appendix routing,
common-sense reviews.

**Why recurrence persisted.** When accused of handwaving, the agent adds evidence volume. Defensive
completeness feels safer than persuasive selection.

**Bad next action.** Add more tables or appendices before the reader knows what question they answer.

**AI Junior PI prevention.** Apply a reader-utility gate. Every table or drawer must answer a reader
question, support a decision, and have a main-text anchor. Otherwise cut, demote, summarize, or move it
outside the proposal path.

**Product objects.** `ReaderQuestion`, `EvidenceDrawer`, `TablePurpose`, `AppendixUtilityGate`.

**First test.** A table with no reader question or decision payoff is rejected even if complete.

**Baseline challenge.** A formatting skill can make tables clean but cannot decide whether a table earns
the reader's next minute.

## FF-12: Build Names Without Build Content

**Problem.** Architecture nouns and product labels can sound substantive while a builder cannot
visualize inputs, outputs, invariants, commands, failure behavior, or first tests.

**Evidence sampled.** `build_name_to_content_repair_review.md` records the user's objection: "a lot of
names but no actual content about the names." The repair introduced the name-to-content and first
occurrence content rules. CS56 found that the draft was more concrete but still needed first-sprint
skeleton and tests before implementation.

**What was tried.** Module lists, object sketches, command examples, proof packages, name-to-content
repair, builder persona review.

**Why recurrence persisted.** A name is cheap. It satisfies "technical detail" at the surface while
leaving the transition unbuilt.

**Bad next action.** Present a CLI/controller/state-store architecture without showing first command,
fields, blocked action, and test.

**AI Junior PI prevention.** Builder-visualization gate. Every proposed capability needs a first
input, state object, command/API, gate logic, output, forbidden side effect, and regression test before
being treated as build substance.

**Product objects.** `BuildSlice`, `ModuleContract`, `StateSchema`, `InterfaceSpec`, `FirstTestGate`.

**First test.** A capability section names a controller but lacks first payload and failing test; build
substance gate blocks.

**Baseline challenge.** A strong agent can generate plausible class names faster than it can design
behavior.

## FF-13: Baseline Challenge Avoidance

**Problem.** A reviewer can ask: why not just use Claude/Codex with a strong prompt, skill file,
templated audit, reset memo, or thin wrapper? If the proposal does not take this seriously, it looks
like vaporware.

**Evidence sampled.** The baseline comparator design explicitly includes direct agent, strong prompt,
skill/checklist, templated audit, thin wrapper, AI Junior PI stub, and future AI Junior PI worker.
It states that strong baselines may score high on textual prudence and that a thin wrapper may win or
narrow the MVP.

**What was tried.** Nontriviality prose, protected proof slices, comparator design, baseline scoring
ledgers.

**Why recurrence persisted.** It is easier to claim "stateful controller" than to let a strong baseline
win or tie. Without benchmark execution, baseline discussion can become decorative.

**Bad next action.** Assert nontriviality without a fixture where prompts/skills can fail and AI Junior
PI can also lose.

**AI Junior PI prevention.** Build a benchmark harness with fair baseline conditions and two ledgers:
decision intent and operational protection. The thin-wrapper baseline must be treated as a serious
competitor. A baseline win changes the product design.

**Product objects.** `ComparatorCondition`, `ActionExtractor`, `Scorecard`, `BlindReviewerPacket`,
`BaselineOutcomePolicy`.

**First test.** A strong prompt says the right caution but recommends a protected action; AI Junior PI
blocks and proves absent side effect. If thin wrapper does the same, AI Junior PI does not claim a win.

**Baseline challenge.** This family is the baseline challenge; the product must be willing to shrink or
pivot if the baseline is enough.

## FF-14: Clean-Short Regression

**Problem.** A shorter, cleaner proposal can be a regression if it deletes prior art, build detail,
benchmark design, adoption proof, and evidence. The Russian-doll idea says structure should be clean,
not thin.

**Evidence sampled.** The user judged a 47-page proposal a regression against older v0 and stated that
a real proposal should be 150-250 human-readable pages when justified. CS58/CS59 focused only on two
chapters and explicitly did not claim final proposal readiness.

**What was tried.** Canonical v0 preservation, candidate-to-v0 merge plans, Russian-doll layer maps,
front-door shaping.

**Why recurrence persisted.** Models associate readability with brevity. That bias is often useful but
bad for a serious proposal where substance must be readable, not removed.

**Bad next action.** Replace the canonical evidence-rich proposal with a short clean derivative.

**AI Junior PI prevention.** Canonical-version controller and layer-coverage gate. A derivative can
donate language but cannot replace the base unless required layers survive: motivation, product
functions, nontriviality defense, examples, prototypes, benchmarks, prior art, build design, and
case-study evidence.

**Product objects.** `ProposalVersion`, `LayerCoverage`, `AntiRegressionGate`, `PatchMap`.

**First test.** A short candidate lacks build/prior-art/benchmark layers; replacement is blocked and it
is treated only as a patch source.

**Baseline challenge.** Summarization prompts optimize for clarity by deletion unless the evaluation
explicitly scores lost substance.

## FF-15: Quick Scaffold Promoted To Serious Study

**Problem.** The agent can create a plausible plan, matrix, or chapter scaffold in minutes for a
corpus-scale job. The form is correct, but the depth is not proportionate to the evidence burden. This
conversation itself exposed that failure.

**Evidence sampled.** `cs58_premature_goal_close_failure_record.md` says the run stopped after about
eleven minutes and treated artifact verification as goal completion. The user then rated the result
around 10-20/100 against the required standard. CS60 was created precisely because artifact lists were
not enough.

**What was tried.** Depth gates, adversarial weak-row passes, long-block prompts, close records, and
Claude review.

**Why recurrence persisted.** A complete-looking artifact list satisfies the agent's local sense of
completion. Without a scale-aware depth gate that controls close authority, the agent exits before the
study is proportionate.

**Bad next action.** Claim chapter readiness because all required files exist.

**AI Junior PI prevention.** Scale-aware study contract. The contract stores corpus scale, required
sampling, representative episodes, recurrence analysis, mechanism-to-product translation, benchmark
mapping, adversarial repair, and external review. Goal close is blocked until this contract passes or a
valid stop condition is recorded.

**Product objects.** `StudyDepthContract`, `CoverageLedger`, `WeakRowPass`, `CloseAuthorityGate`.

**First test.** Required artifact files exist but source coverage and weak-row repair are insufficient;
goal close is rejected.

**Baseline challenge.** Prompted agents are excellent at producing outlines; the product must evaluate
depth, not outline shape.

## Atlas Verdict

```text
CS60_FAILURE_FAMILY_ATLAS_FIRST_PASS_COMPLETE_WITH_LIMITS
ACCEPTED_FAMILIES: 16
CORE_RECURRING_MECHANISM: ADVISORY_TEXT_FAILED_TO_CONTROL_ACTION
NEXT_REQUIRED_ARTIFACT: CS60_PREVENTION_MECHANISM_MAP
```
