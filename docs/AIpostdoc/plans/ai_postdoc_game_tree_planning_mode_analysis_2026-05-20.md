# AI-PostDoc Game-Tree Planning Mode Analysis

Date: 2026-05-20
Project root: `/home/chakwong/python/DynareMCP`
Scope: planning-control repair after the thin industrial-design PDF checkpoint

## Purpose

This note expands the five tempting next actions after the failed thin-synthesis
checkpoint into a real planning game tree. The aim is not to create another
impressive governance artifact. The aim is to decide what action best changes
agent behavior toward autonomous AI-PostDoc work: goal-first, case-study-aware,
substance-seeking, and resistant to checklist convergence.

## Skeptical Plan Audit

Verdict: proceed with the planning tree, but do not treat its existence as
success.

- Wrong baseline risk: the baseline is not whether a large tree exists. The
  baseline is the old behavior: rush to the next visible artifact and accept
  checklist convergence.
- Proxy metric risk: tree size, headings, and coverage are not promotion
  criteria. The criterion is whether the tree changes the next decision.
- Hidden assumption risk: the user wants AI-PostDoc thinking mode, not merely
  more rules. The tree must therefore analyze behavior, enforcement, and replay
  tests.
- Artifact-answer risk: this note answers only the planning-control question.
  It does not repair the PDF, implement Stage 0, or claim AI-PostDoc readiness.
- Stop condition: this note is complete only if it expands all five candidate
  actions and then prunes them into a justified next move.

## Expansion Convention

For each candidate action:

```text
Action
  Issue set 1: three ways the action can fail or be wrong.
    Solution set 1: three responses to each issue.
      Issue set 2: three ways each response can still fail.
        Solution set 2: three remedies for each second-order issue.
```

## A1: Patch `AGENTS.md` Immediately

### A1.I1 Issue: The patch becomes another nice-sounding governance artifact.

#### A1.I1.S1 Solution: Add replay tests from the thin-PDF failure.

- A1.I1.S1.I1 Issue: The replay test may become a textual checklist.
  - Require the old Phase 3 plan to be evaluated as a replay fixture.
  - Require a binary verdict: blocked or allowed, with exact blocked step.
  - Require the validator to explain why checklist coverage is insufficient.
- A1.I1.S1.I2 Issue: The replay test may overfit the one failed PDF.
  - Add at least one BGS Trial-1 blocked-dossier replay.
  - Add at least one implementation-plan replay where schemas could encode bad policy.
  - Mark PDF-specific checks as local and behavior checks as general.
- A1.I1.S1.I3 Issue: The replay test may reject old artifacts without guiding new behavior.
  - Require a replacement behavior for every rejected action.
  - Require the test output to name the next admissible move.
  - Require a positive example of a valid AI-PostDoc pre-execution plan.

#### A1.I1.S2 Solution: Add artifact-delta and substance gates.

- A1.I1.S2.I1 Issue: The substance gate may become subjective.
  - Define concrete deltas: new derivation, new case analysis, new workflow, new chapter prose, or new validator.
  - Require a reader-facing impact statement for scholarly/design artifacts.
  - Require unsupported or cosmetic deltas to be labeled `no_material_objective_delta`.
- A1.I1.S2.I2 Issue: The gate may block useful early scaffolding.
  - Allow scaffolding as `baseline_only` when explicitly labeled.
  - Require scaffolding to name the later substance gate it enables.
  - Forbid claiming progress from scaffolding alone.
- A1.I1.S2.I3 Issue: The gate may be gamed by verbose prose.
  - Require examples, mechanisms, or evidence links, not only expanded wording.
  - Require a claim registry for serious scholarly/design claims.
  - Require review to inspect the actual artifact delta, not only section count.

#### A1.I1.S3 Solution: Add invalid-success labels.

- A1.I1.S3.I1 Issue: Labels may become ceremonial.
  - Make labels block final success claims.
  - Require labels in final reports and reset memos.
  - Require next-action routing for each label.
- A1.I1.S3.I2 Issue: Too many labels may confuse agents.
  - Keep a small canonical set for common failures.
  - Attach each label to a decision consequence.
  - Maintain examples of when each label applies.
- A1.I1.S3.I3 Issue: Labels may diagnose after the fact, not prevent failure.
  - Require pre-run anti-success checks using the labels.
  - Require plan audits to ask which labels could occur.
  - Reject plans that have no mechanism to avoid likely labels.

### A1.I2 Issue: The rules are too abstract to change agent behavior.

#### A1.I2.S1 Solution: Require game-tree planning for serious tasks.

- A1.I2.S1.I1 Issue: Agents may produce fake trees with one child per node.
  - Define a minimum branching factor.
  - Require issue and response alternation.
  - Reject linear plans pretending to be trees.
- A1.I2.S1.I2 Issue: Full trees may be too large for routine work.
  - Trigger only for serious research/design/thesis/framework tasks.
  - Allow a compact tree when the task is small and reversible.
  - Require the agent to state why deep mode is or is not triggered.
- A1.I2.S1.I3 Issue: Trees may be generated but ignored.
  - Require branch scoring before execution.
  - Require dominated-branch pruning.
  - Require the chosen action to reference the branch that justified it.

#### A1.I2.S2 Solution: Require a supervisor-babysitting test.

- A1.I2.S2.I1 Issue: The test may be rhetorical.
  - Ask whether the plan would let the agent return with a reasonable artifact without mid-course correction.
  - Require naming what decisions the agent will make autonomously.
  - Require naming when the agent must ask the user.
- A1.I2.S2.I2 Issue: The test may encourage over-autonomy.
  - Preserve permission, safety, privacy, and destructive-action boundaries.
  - Require uncertainty to become hypotheses unless human judgment is truly needed.
  - Require stop certificates for valid pauses.
- A1.I2.S2.I3 Issue: The test may not affect artifact quality.
  - Tie autonomy to the target artifact standard.
  - Require the plan to define what a serious postdoc would return.
  - Review the produced artifact against that standard.

#### A1.I2.S3 Solution: Require anti-success pre-mortems.

- A1.I2.S3.I1 Issue: Pre-mortems may become generic warnings.
  - Require at least three ways the plan can pass while failing the real goal.
  - Require each warning to map to a veto or diagnostic.
  - Require one warning to address local-completion drift.
- A1.I2.S3.I2 Issue: Pre-mortems may discourage execution.
  - Require a mitigation for each material risk.
  - Separate fatal risks from monitored risks.
  - Proceed when mitigations are sufficient and stop conditions are explicit.
- A1.I2.S3.I3 Issue: Pre-mortems may miss the user's implied quality standard.
  - Require operationalizing words like serious, industrial-grade, thesis-grade, and AI-PostDoc-level.
  - Require comparison to a human-postdoc output.
  - Require the user-facing artifact delta to be named.

### A1.I3 Issue: The patch may slow every future task and create friction.

#### A1.I3.S1 Solution: Add trigger conditions for AI-PostDoc mode.

- A1.I3.S1.I1 Issue: Triggers may be too broad.
  - Limit mandatory deep mode to research, thesis, monograph, framework, industrial design, serious scientific claims, and agent-behavior policy.
  - Keep ordinary coding tasks under normal scoped engineering rules.
  - Allow explicit user override when they request a quick patch.
- A1.I3.S1.I2 Issue: Triggers may be too narrow and miss serious work.
  - Include semantic triggers such as "AI Postdoc level," "serious academic work," and "professional industrial application."
  - Include failure recovery after a bad artifact.
  - Include tasks where quality standards are ambiguous.
- A1.I3.S1.I3 Issue: Agents may silently choose the convenient mode.
  - Require a mode declaration at task start.
  - Require a one-line justification for not using deep mode.
  - Let reviews reject artifacts produced under the wrong mode.

#### A1.I3.S2 Solution: Add fast-path exceptions.

- A1.I3.S2.I1 Issue: Exceptions may become loopholes.
  - Restrict fast path to compile checks, small tests, formatting, narrow bug fixes, and explicitly requested quick commands.
  - Forbid fast path after failed serious checkpoints.
  - Require a short note when bypassing deep mode.
- A1.I3.S2.I2 Issue: Exceptions may make the policy complex.
  - Keep exception categories short.
  - Use examples rather than long legalistic prose.
  - Default ambiguous cases to deep mode.
- A1.I3.S2.I3 Issue: Fast path may still produce consequential artifacts.
  - Forbid final scholarly/design claims in fast path.
  - Require escalation to deep mode if the task changes scope.
  - Require final answer to state if only a diagnostic was done.

#### A1.I3.S3 Solution: Add a lightweight planning tree option.

- A1.I3.S3.I1 Issue: Lightweight trees may reintroduce shallow planning.
  - Require at least three first actions even in compact mode.
  - Require at least one failure mode per action.
  - Require explicit rejection of the tempting next visible step.
- A1.I3.S3.I2 Issue: Agents may choose lightweight mode for hard tasks.
  - Make full mode mandatory for serious research/design/thesis tasks.
  - Allow lightweight mode only when the task is narrow and low-risk.
  - Require final review to flag misuse.
- A1.I3.S3.I3 Issue: The policy may become hard to remember.
  - Provide a short template.
  - Put the template in `AGENTS.md`.
  - Add a link from reset memos and plans.

## A2: Write A Failure Autopsy First

### A2.I1 Issue: The autopsy becomes another memo with no enforcement.

#### A2.I1.S1 Solution: Require the autopsy to produce `AGENTS.md` rule changes.

- A2.I1.S1.I1 Issue: The rule changes may be vague.
  - Require each rule to name forbidden behavior.
  - Require each rule to name replacement behavior.
  - Require examples from the thin-PDF failure.
- A2.I1.S1.I2 Issue: The rule changes may not be accepted as project policy.
  - Patch the project-local `AGENTS.md` or a referenced policy file.
  - Include a short rationale and trigger scope.
  - Add the policy path to future reset memos.
- A2.I1.S1.I3 Issue: Rule changes may be too numerous to follow.
  - Group rules into mode trigger, tree planning, substance gate, and replay gate.
  - Keep the mandatory checklist short.
  - Put detailed examples in a companion plan.

#### A2.I1.S2 Solution: Require anti-regression tests.

- A2.I1.S2.I1 Issue: Anti-regression tests may be purely prose.
  - Use the old master program and Phase 3 subplan as replay inputs.
  - Require a concrete `BLOCK` verdict under the new rules.
  - Name which line of old acceptance logic is unsafe.
- A2.I1.S2.I2 Issue: Tests may not be executable by future agents.
  - Define a small manual replay protocol.
  - Later implement it as a Stage 0 validator.
  - Store replay fixtures under a durable path.
- A2.I1.S2.I3 Issue: Tests may prevent the old failure but not future variants.
  - Include blocked-dossier and implementation-rush variants.
  - Require generic anti-success classes.
  - Re-run tests when a new failure mode is discovered.

#### A2.I1.S3 Solution: Require the autopsy to end with a next-action decision.

- A2.I1.S3.I1 Issue: The decision may be premature.
  - Require at least three competing next actions.
  - Require scoring against autonomy, substance, risk, reversibility, and cost.
  - Require dominated-branch pruning.
- A2.I1.S3.I2 Issue: The decision may choose a comfortable artifact.
  - Penalize actions that mainly produce reports, matrices, or compiled PDFs.
  - Reward actions that change future control behavior.
  - Require a replay test before any major artifact rewrite.
- A2.I1.S3.I3 Issue: The decision may still ask the supervisor too soon.
  - Require the agent to propose the next concrete move.
  - Ask only when there are unresolved high-level preferences or permission boundaries.
  - Record assumptions when proceeding.

### A2.I2 Issue: The autopsy overfocuses on the recent PDF and misses the full case study.

#### A2.I2.S1 Solution: Map every diagnosis to BGS Trial-1 lessons.

- A2.I2.S1.I1 Issue: The mapping may be superficial.
  - Require a source path or artifact family for each mapped lesson.
  - Require the failed behavior to be stated concretely.
  - Require the replacement behavior to be testable.
- A2.I2.S1.I2 Issue: Some thin-PDF failures may be new.
  - Create a separate `new_failure_mode` label.
  - Avoid forcing weak mappings.
  - Add the new mode to the case-study learning ledger.
- A2.I2.S1.I3 Issue: BGS lessons may overwhelm the current control problem.
  - Keep a two-column table: BGS lesson and immediate relevance.
  - Defer domain-specific BGS reconstruction details.
  - Extract only rules that change AI-PostDoc conduct.

#### A2.I2.S2 Solution: Separate immediate failure, general control law, and domain research.

- A2.I2.S2.I1 Issue: The separation may become bureaucratic.
  - Use only three ledgers.
  - Require each finding to land in one ledger.
  - Prune findings that do not affect the next decision.
- A2.I2.S2.I2 Issue: The immediate failure may be treated as merely local.
  - Compare it to Trial-1 local-completion and blocked-dossier failures.
  - Identify repeated patterns.
  - Promote repeated patterns to policy.
- A2.I2.S2.I3 Issue: Domain research may be neglected.
  - Record deferred domain research questions.
  - State that policy repair does not solve BGS substance.
  - Route domain work only after the control law is repaired.

#### A2.I2.S3 Solution: Extract behavior-changing lessons only.

- A2.I2.S3.I1 Issue: Useful context may be lost.
  - Preserve source references.
  - Add a deferred-context appendix if needed.
  - Keep the main autopsy focused on behavioral consequences.
- A2.I2.S3.I2 Issue: "Behavior-changing" may be subjective.
  - Require every lesson to become a rule, veto, test, schema field, or review question.
  - Reject lessons that cannot change a decision.
  - Label descriptive lessons as background.
- A2.I2.S3.I3 Issue: The lesson extraction may still become slogans.
  - Include bad and good behavior examples.
  - Require a failure replay.
  - Require decision consequences.

### A2.I3 Issue: The autopsy causes analysis paralysis.

#### A2.I3.S1 Solution: Time-box the autopsy by output, not clock time.

- A2.I3.S1.I1 Issue: Output boxes may be gamed.
  - Require diagnosis, rules, replay test, and next-action decision.
  - Require each output to pass a substance check.
  - Reject placeholder outputs.
- A2.I3.S1.I2 Issue: The autopsy may stop before hard issues are understood.
  - Require unresolved risks to be listed.
  - Require at least one second-order issue per surviving branch.
  - Allow continuation only if a hard issue changes the next decision.
- A2.I3.S1.I3 Issue: The time-box may still be too large.
  - Limit scope to control-law repair.
  - Defer document rewrite and Stage 0 implementation.
  - Produce a short decision memo before larger work.

#### A2.I3.S2 Solution: Constrain the autopsy to planning-control failures.

- A2.I3.S2.I1 Issue: It may miss the artifact-quality failure.
  - Include an artifact-delta lane.
  - Include a reader-facing standard lane.
  - Include the label `design_checkpoint_failed_thin_synthesis`.
- A2.I3.S2.I2 Issue: It may miss implementation implications.
  - Record schema implications for Stage 0.
  - Record validator requirements.
  - Record replay-fixture needs.
- A2.I3.S2.I3 Issue: It may ignore human habit failure.
  - Name the default "next visible step" impulse.
  - Add a rule that the first plausible action must be attacked.
  - Add a rule that the agent must think at least two branches ahead for serious work.

#### A2.I3.S3 Solution: Require the autopsy to discriminate between A1-A5.

- A2.I3.S3.I1 Issue: Discrimination may be shallow.
  - Score each branch against the real goal.
  - Explain why rejected branches are dominated.
  - Identify compound sequences rather than only single actions.
- A2.I3.S3.I2 Issue: Compound sequences may hide the first move.
  - Name the immediate next file/action.
  - Name the second action that follows if the first succeeds.
  - Name stop conditions before moving to artifact rewrite or implementation.
- A2.I3.S3.I3 Issue: The analysis may still avoid commitment.
  - Require a final recommended next action.
  - Require an explicit non-recommendation list.
  - Require a replay criterion for success.

## A3: Rewrite The PDF/Design Document Now

### A3.I1 Issue: Rewriting now repeats the artifact-production rush.

#### A3.I1.S1 Solution: Block rewrite until substance standards are explicit.

- A3.I1.S1.I1 Issue: Standards may be too abstract.
  - Require concrete section-level standards.
  - Require case-study walkthroughs.
  - Require examples of agent behavior before and after repair.
- A3.I1.S1.I2 Issue: Standards may become page-count proxies.
  - Forbid page count as a primary criterion.
  - Require intellectual functions: explanation, analysis, mechanism, evidence, tradeoff, and implication.
  - Require reviewer to inspect sample sections, not only outline.
- A3.I1.S1.I3 Issue: Standards may delay badly needed synthesis.
  - Require a minimum viable standard first.
  - Draft only after replay gates pass.
  - Use the rewrite as a test of the new planning mode.

#### A3.I1.S2 Solution: Require a case-study lesson map before drafting.

- A3.I1.S2.I1 Issue: The map may become another matrix.
  - Require narrative use of each selected lesson.
  - Require the map to name the section where the lesson becomes analysis.
  - Reject map rows with no prose consequence.
- A3.I1.S2.I2 Issue: The map may include too many lessons.
  - Select behavior-changing lessons relevant to AI-PostDoc autonomy.
  - Group related failures into mechanisms.
  - Defer low-impact lessons to appendix.
- A3.I1.S2.I3 Issue: The map may not improve professional design quality.
  - Require each lesson to imply a component, workflow, or governance rule.
  - Require one operational scenario per major mechanism.
  - Require tradeoff discussion.

#### A3.I1.S3 Solution: Require a game-tree planning artifact before drafting.

- A3.I1.S3.I1 Issue: The tree may become a formality.
  - Require branch pruning before drafting.
  - Require the chosen document strategy to survive anti-success critique.
  - Reject single-path trees.
- A3.I1.S3.I2 Issue: The tree may be too expensive.
  - Limit full expansion to high-stakes choices.
  - Use compact trees for section-level decisions.
  - Reuse the control-law tree as a starting point.
- A3.I1.S3.I3 Issue: The tree may not translate to writing.
  - Require the tree to produce a chapter plan.
  - Require each chapter to answer a real question.
  - Require each chapter to name evidence and failure modes.

### A3.I2 Issue: The rewrite may improve prose but not agent behavior.

#### A3.I2.S1 Solution: Treat the rewrite as a test case for AI-PostDoc mode.

- A3.I2.S1.I1 Issue: A test case may still not install durable behavior.
  - Patch policy before or during the rewrite.
  - Run replay checks before accepting the rewrite.
  - Record lessons in reset memo.
- A3.I2.S1.I2 Issue: The document may become self-referential.
  - Keep focus on AI-PostDoc product behavior.
  - Use the thin-PDF failure as one case, not the whole subject.
  - Include external design and scientific-workflow context only where useful.
- A3.I2.S1.I3 Issue: The rewrite may be judged by style rather than conduct.
  - Define behavioral acceptance tests.
  - Include scenario walkthroughs where the agent must choose branches.
  - Review whether the document would change future decisions.

#### A3.I2.S2 Solution: Require operational control-law content in the document.

- A3.I2.S2.I1 Issue: Control-law content may be too technical for a design document.
  - Put schemas and validators in implementation sections.
  - Explain behavior in prose before formal fields.
  - Use examples to bridge product and implementation views.
- A3.I2.S2.I2 Issue: Control-law content may remain aspirational.
  - Include exact triggers, vetoes, labels, and replay tests.
  - Include example invalid and valid plans.
  - Tie each control rule to a case-study failure.
- A3.I2.S2.I3 Issue: The document may omit the scholarly standard.
  - Include what an AI-PostDoc-level artifact must contain.
  - Include reader-facing quality gates.
  - Include evidence-to-chapter integration requirements.

#### A3.I2.S3 Solution: Require the rewrite to produce reusable standards.

- A3.I2.S3.I1 Issue: Reusable standards may be too generic.
  - Anchor standards in BGS and thin-PDF failures.
  - Include concrete examples.
  - Keep domain-specific and general standards separate.
- A3.I2.S3.I2 Issue: Standards may conflict with local project constraints.
  - State assumptions and non-goals.
  - Preserve permissions and no-new-BGS-research boundaries when applicable.
  - Require human PI checkpoints only for true judgment or permission needs.
- A3.I2.S3.I3 Issue: Standards may not be enforced.
  - Put enforcement in `AGENTS.md`.
  - Add replay tests.
  - Add Stage 0 validator requirements.

### A3.I3 Issue: The rewrite standards may overfit the failed PDF.

#### A3.I3.S1 Solution: Test standards across multiple artifact classes.

- A3.I3.S1.I1 Issue: Testing multiple classes may broaden scope too much.
  - Use three compact cases: policy, design document, and implementation plan.
  - Avoid full rewrites for all classes.
  - Evaluate only the control standard.
- A3.I3.S1.I2 Issue: Artifact classes may need different standards.
  - Define shared behavior gates.
  - Add artifact-specific quality gates.
  - Avoid using document standards for code-only tasks.
- A3.I3.S1.I3 Issue: The standards may still miss research substance.
  - Include chapter-package and derivation/proof requirements where relevant.
  - Include claim registry and witness requirements.
  - Include artifact-to-reader-delta checks.

#### A3.I3.S2 Solution: Compare against both BGS Trial-1 and the thin-design checkpoint.

- A3.I3.S2.I1 Issue: The comparison may conflate failures.
  - Keep separate columns for Trial-1 and thin-PDF evidence.
  - Identify shared mechanisms.
  - Promote only shared or clearly general mechanisms.
- A3.I3.S2.I2 Issue: Some thin-PDF failures may not appear in Trial-1.
  - Label them as new.
  - Add them to learning notes.
  - Test whether they apply to future AI-PostDoc tasks.
- A3.I3.S2.I3 Issue: The comparison may become historical instead of prescriptive.
  - End each comparison row with a rule or veto.
  - Require next-step implications.
  - Reject narrative-only rows.

#### A3.I3.S3 Solution: Separate general AI-PostDoc quality from BGS-specific scientific content.

- A3.I3.S3.I1 Issue: General quality may become vague.
  - Define general standards using observable agent behavior.
  - Include examples of task framing, branching, evidence, and stopping.
  - Avoid claiming domain correctness.
- A3.I3.S3.I2 Issue: BGS-specific substance may be underused.
  - Use BGS as a case-study source for behaviors.
  - Include concrete episodes where possible.
  - Keep economic claims non-promoted.
- A3.I3.S3.I3 Issue: Separation may fragment the document.
  - Use one chapter for general control law.
  - Use one chapter for BGS case-study lessons.
  - Use integration chapters for workflows and product implications.

## A4: Implement Stage 0 Now

### A4.I1 Issue: Implementation encodes the wrong shallow governance model.

#### A4.I1.S1 Solution: Freeze implementation until control-law requirements are revised.

- A4.I1.S1.I1 Issue: Freezing may stall useful engineering.
  - Allow only analysis and replay-fixture preparation.
  - Define the smallest policy repair needed to unfreeze.
  - Time-box freeze by required control artifacts.
- A4.I1.S1.I2 Issue: Revised requirements may still be wrong.
  - Replay against the thin-PDF failure.
  - Replay against BGS blocked-dossier failure.
  - Review requirements under AI-PostDoc behavior target.
- A4.I1.S1.I3 Issue: Agents may treat freeze as permission to write more memos.
  - Require freeze exit criteria.
  - Require next executable artifact.
  - Penalize artifact-only progress.

#### A4.I1.S2 Solution: Add shallow-convergence rejection tests before coding.

- A4.I1.S2.I1 Issue: Tests may be hard to encode.
  - Start with manual replay tests.
  - Encode only stable fields first.
  - Add machine-readable fixtures later.
- A4.I1.S2.I2 Issue: Tests may reject valid lightweight plans.
  - Include trigger scope.
  - Include fast-path exceptions.
  - Evaluate serious-task plans separately from narrow coding tasks.
- A4.I1.S2.I3 Issue: Tests may become brittle.
  - Test decision properties, not exact wording.
  - Use semantic categories such as artifact-only success and review overpromotion.
  - Keep fixture updates under review.

#### A4.I1.S3 Solution: Extend schemas for branching plans and substance gates.

- A4.I1.S3.I1 Issue: Schema work may become overengineered.
  - Implement minimal fields: candidate actions, issues, responses, second-order issues, scores, pruned branches.
  - Avoid domain-specific validators initially.
  - Keep Stage 0 focused on governance kernel.
- A4.I1.S3.I2 Issue: Schemas may not force thinking.
  - Require validators to reject under-branched plans.
  - Require scoring and pruning fields.
  - Require selected action to cite surviving branch.
- A4.I1.S3.I3 Issue: Substance gates may be hard to formalize.
  - Use labels and required justifications first.
  - Add artifact-specific checklists later.
  - Pair schemas with human-readable review questions.

### A4.I2 Issue: Waiting for perfect policy blocks engineering progress.

#### A4.I2.S1 Solution: Implement only a minimal game-tree validator first.

- A4.I2.S1.I1 Issue: This still implements before policy is settled.
  - Implement after the policy defines tree shape.
  - Keep validator experimental.
  - Do not make it the default gate until replay tests pass.
- A4.I2.S1.I2 Issue: Validator may check structure, not quality.
  - Include anti-success fields.
  - Include scoring rationale.
  - Require reviewer comments for high-stakes plans.
- A4.I2.S1.I3 Issue: Validator may distract from the failed PDF.
  - Use the thin-PDF plan as the first fixture.
  - Require validator to block it.
  - Record the reason in the autopsy.

#### A4.I2.S2 Solution: Prototype schemas without claiming Stage 0 completion.

- A4.I2.S2.I1 Issue: Prototype may be mistaken for accepted implementation.
  - Label it experimental.
  - Keep it out of default workflow.
  - Require acceptance tests before promotion.
- A4.I2.S2.I2 Issue: Prototype may encode unstable ideas.
  - Limit fields to high-confidence control-law requirements.
  - Record open questions.
  - Expect schema revision after autopsy.
- A4.I2.S2.I3 Issue: Prototype may consume effort better spent on policy.
  - Defer coding until policy patch exists.
  - Use schema notes in the autopsy.
  - Reassess after branch scoring.

#### A4.I2.S3 Solution: Build replay fixtures first, not the full kernel.

- A4.I2.S3.I1 Issue: Fixtures may become static documents only.
  - Define expected verdicts and blocked steps.
  - Include machine-readable summaries later.
  - Store original artifact paths.
- A4.I2.S3.I2 Issue: Fixture selection may be biased.
  - Include successful and failed examples eventually.
  - Start with known failures because the immediate goal is prevention.
  - Record selection rationale.
- A4.I2.S3.I3 Issue: Fixtures may not cover future failures.
  - Add fixture-update rules.
  - Add new fixtures after every serious checkpoint failure.
  - Keep generic failure labels.

### A4.I3 Issue: Stage 0 becomes another local-completion target.

#### A4.I3.S1 Solution: Require each feature to map to a known failure.

- A4.I3.S1.I1 Issue: Mapping may be superficial.
  - Require exact failure behavior.
  - Require feature behavior that blocks or changes it.
  - Require a replay test.
- A4.I3.S1.I2 Issue: New necessary features may lack known failures.
  - Allow features with explicit theoretical need.
  - Mark them as hypotheses.
  - Require later validation.
- A4.I3.S1.I3 Issue: Failure mapping may become yet another matrix.
  - Require implemented behavior.
  - Require tests.
  - Require final report to state what old failure is now impossible or harder.

#### A4.I3.S2 Solution: Require replay fixtures before success claims.

- A4.I3.S2.I1 Issue: Fixtures may pass while implementation is incomplete.
  - Treat fixture pass as necessary but not sufficient.
  - Add integration tests for actual workflow.
  - Keep non-claims explicit.
- A4.I3.S2.I2 Issue: Fixtures may be too narrow.
  - Include multiple false-promotion classes.
  - Add future fixtures as failures are found.
  - Avoid claiming production readiness.
- A4.I3.S2.I3 Issue: Fixtures may be ignored in reports.
  - Require run manifest.
  - Require result note.
  - Require decision table with non-claims.

#### A4.I3.S3 Solution: Redefine Stage 0 as behavior kernel, not schema bundle.

- A4.I3.S3.I1 Issue: The behavior kernel may be too ambitious.
  - Start with planning tree, review target, stop certificate, and substance labels.
  - Defer domain tools.
  - Keep scope to high-risk false promotions.
- A4.I3.S3.I2 Issue: Existing Stage 0 documents may conflict.
  - Patch Stage 0 plan after policy repair.
  - Record changed assumptions.
  - Avoid implementing stale specifications.
- A4.I3.S3.I3 Issue: Behavior kernel may still not improve artifacts.
  - Test it on a revised design-document plan.
  - Require artifact-delta review.
  - Stop if it still permits thin synthesis.

## A5: Reconstruct Lessons From The Full Case Study First

### A5.I1 Issue: This balloons into another broad research pass.

#### A5.I1.S1 Solution: Extract only behavior-changing lessons.

- A5.I1.S1.I1 Issue: Important context may be omitted.
  - Preserve references to source artifacts.
  - Add a deferred-context list.
  - Allow expansion only if it changes the control decision.
- A5.I1.S1.I2 Issue: Behavior-changing may be defined too narrowly.
  - Include planning, evidence, review, stopping, writing, implementation, and human-escalation behavior.
  - Include failures of omission as well as commission.
  - Include lessons that change scoring, not only hard vetoes.
- A5.I1.S1.I3 Issue: Extracted lessons may still be descriptive.
  - Convert each lesson to a rule, veto, test, schema field, or review question.
  - Require a before/after behavior example.
  - Require one replay implication.

#### A5.I1.S2 Solution: Limit scope to autonomous AI-PostDoc conduct.

- A5.I1.S2.I1 Issue: Domain-specific BGS lessons may be lost.
  - Record them as deferred domain work.
  - Include them only when they reveal agent-control failure.
  - Keep economic correctness out of policy claims.
- A5.I1.S2.I2 Issue: Autonomy may be interpreted as never asking the user.
  - Define autonomy as doing the right preparatory thinking before asking.
  - Preserve user escalation for true judgment, permission, and ambiguity.
  - Require evidence memos before judgment questions.
- A5.I1.S2.I3 Issue: Conduct lessons may be too high-level.
  - Tie each lesson to an operational phase.
  - Include invalid and valid behaviors.
  - Include acceptance tests.

#### A5.I1.S3 Solution: Produce a taxonomy, not a narrative history.

- A5.I1.S3.I1 Issue: Taxonomy may become a dry list.
  - Include mechanism summaries.
  - Include example episodes.
  - Include consequences for planning.
- A5.I1.S3.I2 Issue: Taxonomy may hide causal relationships.
  - Group failures by control-loop mechanism.
  - Show how local-completion drift leads to thin artifacts.
  - Link review target drift to false promotion.
- A5.I1.S3.I3 Issue: Taxonomy may not choose the next action.
  - Score which failure classes are currently live.
  - Map live failures to candidate actions.
  - Use the taxonomy to prune A1-A4.

### A5.I2 Issue: Lessons remain descriptive and do not change behavior.

#### A5.I2.S1 Solution: Convert every lesson into a rule, veto, or test.

- A5.I2.S1.I1 Issue: Some lessons may not fit hard rules.
  - Convert them into review questions.
  - Convert them into scoring factors.
  - Label them as interpretive guidance if not enforceable.
- A5.I2.S1.I2 Issue: Rules may become too many.
  - Merge overlapping lessons.
  - Prioritize high-frequency and high-damage failures.
  - Keep detailed taxonomy separate from mandatory protocol.
- A5.I2.S1.I3 Issue: Tests may become mechanical.
  - Include qualitative review questions.
  - Require examples and artifact deltas.
  - Use tests as gates, not proof of excellence.

#### A5.I2.S2 Solution: Require each lesson to forbid and replace a behavior.

- A5.I2.S2.I1 Issue: Replacement behavior may be unrealistic.
  - Add cost and depth limits.
  - Allow staged behavior.
  - Define minimum acceptable behavior.
- A5.I2.S2.I2 Issue: Forbidden behavior may be too broad.
  - Define context and trigger scope.
  - Add exceptions.
  - Use examples to avoid overblocking.
- A5.I2.S2.I3 Issue: Lessons may conflict.
  - Identify tension pairs.
  - Define priority rules.
  - Use branch scoring when rules conflict.

#### A5.I2.S3 Solution: Require each lesson to have a replay implication.

- A5.I2.S3.I1 Issue: Replay implications may be invented after the fact.
  - Tie replay to concrete old artifacts.
  - Require expected old behavior and expected new behavior.
  - Store replay notes with paths.
- A5.I2.S3.I2 Issue: Some lessons may lack a clean replay.
  - Use scenario tests.
  - Mark as review-only if needed.
  - Do not overclaim enforceability.
- A5.I2.S3.I3 Issue: Replay focus may underemphasize future creativity.
  - Pair replay gates with positive planning examples.
  - Reward generation of multiple hypotheses.
  - Include frontier-scoring behavior.

### A5.I3 Issue: Case-study reconstruction becomes a substitute for fixing current control.

#### A5.I3.S1 Solution: Tie lessons directly to the thin-design checkpoint.

- A5.I3.S1.I1 Issue: This may overfit the current failure.
  - Identify shared mechanisms with BGS Trial-1.
  - Separate new local failures.
  - Keep general policy only for recurring mechanisms.
- A5.I3.S1.I2 Issue: Thin-design focus may neglect future implementation risk.
  - Include Stage 0 implications.
  - Include schema and validator consequences.
  - Include implementation-rush as a live branch.
- A5.I3.S1.I3 Issue: The link may be asserted, not demonstrated.
  - Cite exact old acceptance criteria.
  - Show how they allowed the failure.
  - Show the new rule that would block them.

#### A5.I3.S2 Solution: Use lessons to choose among A1-A4.

- A5.I3.S2.I1 Issue: Choice may be biased toward more analysis.
  - Score cost and reversibility.
  - Require a concrete next artifact.
  - Prune analysis branches once they stop changing the decision.
- A5.I3.S2.I2 Issue: Choice may be biased toward action.
  - Penalize actions that can repeat checklist convergence.
  - Require replay gates before writing or implementation.
  - Require policy change before another major artifact.
- A5.I3.S2.I3 Issue: Choice may ignore compound sequencing.
  - Allow sequences like autopsy, policy patch, replay, then rewrite.
  - Name the first step and the gate to the second.
  - Avoid presenting compound plans as immediate execution permission.

#### A5.I3.S3 Solution: Stop once lessons define AI-PostDoc thinking mode.

- A5.I3.S3.I1 Issue: Stopping point may be unclear.
  - Define sufficient outputs: trigger rules, tree protocol, substance gates, replay tests, and next-action decision.
  - Stop when additional lessons do not change these outputs.
  - Record deferred work.
- A5.I3.S3.I2 Issue: Stopping may happen before validation.
  - Validate by replaying the thin-PDF failure.
  - Validate against at least one BGS false-promotion class.
  - Require review or internal audit.
- A5.I3.S3.I3 Issue: The thinking mode may remain unenforced.
  - Patch `AGENTS.md`.
  - Add a compact mandatory template.
  - Add reset-memo language for future agents.

## Cross-Tree Analysis

### Dominated Immediate Actions

`A3: Rewrite the PDF/design document now` is dominated as an immediate move.
It can produce a better artifact, but it does not first repair the behavior that
created the thin artifact. The tree shows many ways it can repeat artifact-first
momentum unless substance standards, case-study lessons, and replay gates are
already in force.

`A4: Implement Stage 0 now` is also dominated as an immediate move. It risks
encoding the shallow governance model into schemas and validators. Stage 0
should be reinterpreted as a behavior kernel only after the control-law repair
is explicit.

`A1: Patch AGENTS.md immediately` is useful but premature by itself. A policy
patch without an autopsy and replay standard can become another governance
artifact. It should be the enforcement output of the next step, not the first
unexamined move.

### Strong Surviving Branches

`A2: Write a failure autopsy first` survives if it is constrained. It must not
be a general lament. It must produce enforceable policy changes, replay tests,
and a next-action decision. The autopsy has the best chance of identifying why
the old plan passed while failing the real goal.

`A5: Reconstruct lessons from the full case study first` survives only if it is
not a broad archive pass. It must extract behavior-changing lessons from the BGS
case study and connect them to the thin-design checkpoint. Its value is that it
prevents overfitting the repair to one failed PDF.

These branches should not be run as two separate broad phases. The tree shows
that A2 without A5 overfits the immediate failure, while A5 without A2 can
become another case-study archive. The useful surviving move is A2 with A5
embedded as a required lane: the autopsy must include only those case-study
lessons that change the control law.

The strongest path is therefore a compound sequence:

```text
A2 constrained failure autopsy
  -> A5 behavior-changing case-study lesson extraction inside the autopsy
  -> A1 targeted AGENTS.md policy patch
  -> replay tests proving the old thin-PDF plan is blocked
  -> then reconsider A3 rewrite and A4 Stage 0 implementation
```

### What The Next Step Should Be

The next step should be a focused control-law repair note and policy patch, not
a document rewrite or Stage 0 implementation.

The immediate action should be to write:

```text
docs/AIpostdoc/plans/ai_postdoc_control_law_failure_autopsy_2026-05-20.md
```

That note should be shorter than this tree and more decisive. It should diagnose
the failed control law, extract the minimum behavior-changing BGS lessons,
propose exact `AGENTS.md` language, and define replay tests. Only after that
note exists should the project patch policy or revise the industrial-design
document.

The output bundle should contain:

1. a diagnosis of the thin-design checkpoint failure;
2. a mapping from the failure to BGS case-study behavior lessons;
3. the AI-PostDoc thinking-mode control law;
4. a project-local `AGENTS.md` patch or referenced policy file;
5. replay tests showing that the old industrial-design plan would be blocked;
6. a revised recommendation for when to rewrite the PDF and when to implement
   Stage 0.

### Proposed Acceptance Criteria For The Next Action

The next action passes only if:

- it blocks the old failure mode where matrices, reviews, and a compiled PDF
  substitute for substance;
- it makes single-path "next visible step" planning invalid for serious
  AI-PostDoc tasks;
- it requires a real game tree before serious execution;
- it operationalizes AI-PostDoc-level quality before artifact generation;
- it preserves fast paths for narrow low-risk engineering work;
- it tells future agents exactly what to do after a failed serious checkpoint;
- it produces an enforceable project rule and at least one replay test.

### Non-Claims

This note does not claim that the AI-PostDoc application is implemented, that
the industrial-design PDF has been repaired, or that the BGS scientific case is
resolved. It only chooses the next control-law repair path.
