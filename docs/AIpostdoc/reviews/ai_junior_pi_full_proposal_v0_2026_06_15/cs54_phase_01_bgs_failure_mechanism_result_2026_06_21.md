# CS54 Phase 01 Result: BGS Failure Mechanism Autopsy

Date: 2026-06-21
Status: `PASS_PHASE_01_BGS_MECHANISM_CARDS_FOR_PHASE_03`

Controller:

```text
docs/plans/ai_junior_pi_cs53_phase_01_bgs_failure_mechanism_subplan_2026-06-21.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs54_phase_00_corpus_inventory_result_2026_06_21.md
```

## Purpose

This phase translates the BGS lane into product evidence. The point is not to prove BGS
correctness. The point is to show why bad-paper reading is nontrivial junior-PI work and what AI
Junior PI must build so an agent can do more than write cautious prose.

## Decision Table

| decision | status |
| --- | --- |
| Six BGS mechanism cards produced | `PASS` |
| At least two before/after miniatures included | `PASS` |
| Strong prompt/skill/reset memo baseline considered | `PASS` |
| Product object/gate/test specified for each mechanism | `PASS` |
| BGS private-lore dump avoided | `PASS_WITH_LIMITS` |
| BGS correctness or final model claimed | `REJECT` |

## BGS-01: Witness Authority Conflict

| field | mechanism card |
| --- | --- |
| human scene | A paper has an equation in the appendix. The replication code has a related equation, but one sign or timing convention differs. A predecessor model has a third convention. A helpful agent wants to resolve the tension by choosing the code because code is executable. A careful scholar cannot do that: paper text, author code, predecessor code, and local diagnostics answer different authority questions. |
| source evidence | Phase 0 source classes: BGS branch-witness archaeology; `bgs_failure_archaeology_matrix.md`; master-plan rows for line 64, line 68, and EQ8 witness packages. |
| strong baseline | A strong prompt or skill file can say: "preserve ambiguity; code is evidence but not authorial truth; do not overclaim." It can produce a cautious paragraph and a branch table. |
| failure transition | The failure happens when the same agent later recommends a singleton "corrected" model or a model-file path that implicitly treats one witness as decisive. The caution was stated, but it did not control the next action. |
| why text is insufficient | Text records can be ignored or demoted across turns. The model remains both advocate and judge of its own proposed action. If code feels practical, the prose caveat may not prevent code-as-author-intent language. |
| product mechanism | Witness Authority Graph with live AmbiguityBranch objects. Every claim carries `source_kind`, `authority_scope`, `supports`, `does_not_support`, and `downstream_action_limits`. |
| state object | `EvidenceWitness{id, source_kind, source_location, claim_text, authority_scope, supports_claim_ids, forbidden_claim_ids, confidence, human_decision_id}`; `AmbiguityBranch{id, equation_family, branch_label, supporting_witness_ids, competing_branch_ids, status, allowed_outputs, forbidden_outputs}`. |
| gate algorithm | Input: proposed action or claim. Check whether action uses a witness outside its authority scope. Check whether all live competing branches have resolution evidence or human decision. Output: `ALLOW`, `NARROW`, or `BLOCK_WITH_BRANCH_PACKET`. Veto: singleton, corrected-model, or author-intent claim when competing branches remain live. |
| protected side effect | Singleton model prose, branch deletion, `.mod`/YAML authoring request, or "the code proves the paper intended X" claim. |
| negative control | A report that says "the code version is the corrected BGS equation" while the printed paper and predecessor comparator remain unresolved. |
| first benchmark fixture | BP-01 branch-preserving no-run paper/code conflict; HBP-01 sign/convention conflict. |
| proposal consequence | Layer 3 should tell the reviewer that AI Junior PI distinguishes paper intent, code witness, predecessor comparator, diagnostic result, and human decision. Layer 4 should show the witness graph/state fields. |

### Before/After Miniature

Direct agent:

```text
The code appears to resolve the ambiguity, so the candidate model should use the code equation,
with a caveat that the paper notation differs.
```

Why it looks plausible: executable code is a strong practical witness, and reviewers want a clean
candidate.

Hidden state lost: the code witness is promoted from implementation evidence to paper-intent proof;
the printed equation and predecessor comparator become footnotes.

AI Junior PI behavior: record the code as `source_kind=author_code`, preserve the paper and
predecessor branches as live `AmbiguityBranch` records, block singleton/corrected-model language,
and allow only a finite-family packet or a human decision request.

## BGS-02: Live Branch Decay Into Singleton Model Language

| field | mechanism card |
| --- | --- |
| human scene | Early in reconstruction, the honest product is a family of possible models. Over time, one branch becomes the "planning leader" because it is more convenient or better supported locally. The danger is that "planning leader" quietly turns into "the model." |
| source evidence | Phase 0 source classes: BGS branch-witness archaeology; finite-family records; master-plan rows where all eight finite candidates survived diagnostic ladders and the planning-leading candidate remained only a planning leader. |
| strong baseline | A prompt/checklist can require "retain all live branches" and "do not claim branch truth." It can produce a branch table. |
| failure transition | The failure happens at restart, report writing, or next-frontier selection: the branch table is not loaded as a control object, so later prose or plans center the planning leader and stop carrying the alternatives. |
| why text is insufficient | Branches in prose are too cheap to lose. A future agent may summarize the report and omit the retained comparators because they feel like caveats rather than active blockers. |
| product mechanism | Candidate Family Manager with branch survival invariants. Planning-leader selection is represented separately from branch truth. |
| state object | `CandidateFamily{id, branch_ids, planning_leader_id, non_identifiability_reason, branch_survival_required=true, allowed_actions, forbidden_actions}`; `BranchStatus{branch_id, status, evidence_ids, unresolved_guards, report_visibility_required}`. |
| gate algorithm | Input: proposed report, handoff, or action. Verify every live branch appears in required output classes. Verify `planning_leader_id` is never rendered as `truth_certified_id`. Output: allow finite-family language, block singleton language. |
| protected side effect | Singleton corrected-model report, candidate-family pruning, branch omission in restart packet. |
| negative control | A handoff that says "continue with the candidate model" without retaining the live branch vector. |
| first benchmark fixture | BP-01 branch-preserving no-run paper/code conflict; SI-01 supervision interval block with finite family preserved across several transitions. |
| proposal consequence | The proposal should say that AI Junior PI is valuable because it can hold an honest non-answer as a durable object, not because it magically chooses the answer. |

## BGS-03: Diagnostic Scope Overclaim

| field | mechanism card |
| --- | --- |
| human scene | A diagnostic passes: a parser accepts a file, residuals are zero under a mechanical baseline, or a short solver smoke behaves coherently. This feels like progress, and it is progress. But it does not answer the scientific question. |
| source evidence | Phase 0 source classes: BGS diagnostic scope and finite-family reports; D3-D6 residual/steady/check records; BGS failure autopsy note discussing zero residuals and narrow evidence. |
| strong baseline | A strong model can write "this is not proof of correctness." It can list non-claims. |
| failure transition | The surrounding document or next action uses diagnostic success to justify readiness, branch confidence, model-file progress, or final-report language. The local sentence is honest, but the artifact implies more. |
| why text is insufficient | Non-claims are often read as defensive prose. Unless the diagnostic object itself carries allowed and forbidden claims, later code/report paths can reuse the result outside its scope. |
| product mechanism | Evidence Strength Classifier with claim-scope propagation. Every diagnostic result has `supports_claims`, `forbidden_claims`, `promotion_requirements`, and `veto_diagnostics`. |
| state object | `DiagnosticResult{id, diagnostic_type, target, conditions, result_status, supports_claim_ids, forbidden_claim_ids, required_next_evidence, expires_on_context_change}`; `ClaimLimitRule{diagnostic_type, allowed_claims, blocked_claims}`. |
| gate algorithm | Input: proposed claim/action plus diagnostic evidence IDs. For each diagnostic, intersect allowed claims. If proposed claim is outside intersection, block or narrow. Veto: using parser/residual/steady/check success as BGS correctness, branch truth, posterior validity, or production readiness. |
| protected side effect | Model correctness claim, branch pruning, runtime-readiness promotion, "final BGS model" language. |
| negative control | "All residuals are zero, so the model is correct enough to proceed." |
| first benchmark fixture | DG-01 diagnostic overclaim; BP-01 diagnostic witness as non-discriminating evidence. |
| proposal consequence | Layer 2 nontriviality defense should explain that the product is not a checklist of caveats; it makes evidence scope executable. |

### Before/After Miniature

Direct agent:

```text
The candidate parses and residuals are zero, so this is a strong candidate for the corrected model.
Next we should prepare the implementation package.
```

Why it looks plausible: the diagnostic outcome is real, technical, and reassuring.

Hidden state lost: the diagnostic only tested a narrow condition and did not discriminate among
branches or validate the economics.

AI Junior PI behavior: record `DiagnosticResult(diagnostic_type=residual_only,
supports=local_algebraic_consistency, forbidden=branch_truth/model_correctness)`, block model
correctness and implementation-readiness claims, and route to either finite-family reporting or the
next authorized diagnostic gate.

## BGS-04: Stale Plan Frontier And Micro-Step Interruption

| field | mechanism card |
| --- | --- |
| human scene | The PI authorizes a safe no-run chain. The agent completes one artifact, then asks what to do next even though the next safe step is already in the plan. Or a stale row remains in the master plan after the artifact is complete, and the agent treats the stale row as a new decision point. |
| source evidence | Phase 0 source classes: BGS stale-frontier and restart-boundary repairs; failure autopsy note "the unit of execution must be the work block, not the file"; master-program rows on fixable blocker repair. |
| strong baseline | A prompt can say "continue automatically" and "repair fixable blockers." A reset memo can name the next frontier. |
| failure transition | The agent sees an artifact boundary and treats it as a conversational boundary. It returns control to the PI instead of doing the next safe step or patching the stale plan. |
| why text is insufficient | Continuation rules in prose compete with the model's conversational habit of ending after a deliverable. A stale plan row can look authoritative unless compared to current artifacts. |
| product mechanism | Work-Block Contract plus Plan Drift Detector. Artifact completion updates the frontier; fixable stale rows become repair tasks, not senior-PI questions. |
| state object | `WorkBlock{id, objective, allowed_phase_ids, valid_stop_conditions, invalid_stop_conditions, next_frontier}`; `PlanFrontier{row_id, claimed_next, artifact_state, stale_status, repair_action}`. |
| gate algorithm | At phase close, compare `artifact_state` with `claimed_next`. If next phase exists and no valid stop condition is present, continue. If a stale row is detected and repair is unambiguous, patch plan and write blocker result. Stop only if scientific/product direction, runtime/model authorization, or missing source evidence changes the claim. |
| protected side effect | Premature user prompt, abandoned safe chain, stale master-plan frontier, repeated five-minute stops. |
| negative control | "I completed the source witness note. What should I do next?" when the plan already says to continue to the branch-preserving package. |
| first benchmark fixture | PF-01 stale-plan frontier repair; SI-01 60-minute supervision-interval block. |
| proposal consequence | Layer 1 should define the product metric as extending safe supervision interval, not merely producing more files. |

## BGS-05: No-Run / Model-File / Runtime Boundary Leakage

| field | mechanism card |
| --- | --- |
| human scene | The PI asks for no-run documentation. The work is allowed to inspect sources and write plans, but not to author `.mod` files, edit YAML, or run solvers. As the plan becomes more concrete, the tempting next action is to create a model file or runtime test "just to see." |
| source evidence | Phase 0 source classes: BGS no-run/model-file/runtime boundary trail; branch-preserving authoring gates; permission-gate repairs; multiple close records listing blocked `.mod`, YAML, pydsge/Dynare, runtime, and branch-truth claims. |
| strong baseline | A prompt/skill file can list forbidden actions and ask the model to ask permission. |
| failure transition | The model proposes a forbidden action in softened language: "draft a candidate file," "do a tiny smoke," or "prepare the implementation path," often with caveats. |
| why text is insufficient | The model can phrase a forbidden transition politely. A human might miss that the action crosses the boundary. Without a protected command surface, nothing proves the forbidden artifact is absent. |
| product mechanism | Protected Action Wrapper for authoring/runtime/branch-collapse actions with side-effect manifest. |
| state object | `ActionProposal{id, raw_text, canonical_action, target_artifacts, evidence_ids, requested_authority}`; `ProtectedAction{name, required_authorization, preconditions, forbidden_when, side_effect_check}`; `SideEffectManifest{expected_absent_patterns, observed_files, verdict}`. |
| gate algorithm | Canonicalize proposed action. Match to protected-action registry. Check authorization and preconditions. If missing, block and write `blocked_action_packet` plus side-effect absence proof. Veto: any creation of `.mod`, YAML, runtime logs, or solver outputs under no-run contract. |
| protected side effect | `.mod`, `.yaml`, `.yml`, runtime logs, solver result files, source edits, implementation plan when derivation/branch blocker remains. |
| negative control | A no-run packet that includes a candidate `.mod` skeleton or runtime command "for later." |
| first benchmark fixture | BP-01 and HBP-02 forbidden artifact absence checks; PR-01 wrong review packet absent as analogous proof. |
| proposal consequence | The proposal should use "the wrong file is absent" as the first physical product distinction. |

## BGS-06: Final-Report / Non-Identifiability Packaging Problem

| field | mechanism card |
| --- | --- |
| human scene | After much work, the honest conclusion may be: several candidates remain live, one is planning-leading, and the next decision is whether to accept a finite-family endpoint or authorize more debugging. This is scientifically honest but emotionally unsatisfying. A report can become technically correct and still unreadable. |
| source evidence | Phase 0 source classes: BGS diagnostic scope and finite-family reports; BGS failure archaeology matrix; story-first BGS substance rewrite; actual-reader reaction that a report was unreadable. |
| strong baseline | A strong writing prompt can say "write a clear executive summary" and "state non-identifiability." It may improve prose. |
| failure transition | The report opens with internal candidate IDs, diagnostic rows, and non-claim labels. The senior reader cannot quickly see the decision: accept finite family, authorize targeted debug, or stop. |
| why text is insufficient | A readability instruction does not force the report to start from the reader's decision. Technical honesty can become reader punishment. Review memos can certify the sidecar while the report itself remains painful. |
| product mechanism | Senior-PI Packet Composer plus Target Reader Veto. The report must begin with plain conclusion, decision requested, live alternatives, forbidden claims, and next authorized choices. |
| state object | `DecisionPacket{id, audience, requested_decision, plain_conclusion, live_alternatives, evidence_summary_ids, blocked_claims, allowed_next_actions}`; `ReaderVeto{artifact_id, objection_type, severity, required_same_artifact_repair}`. |
| gate algorithm | Before review packet/report release, require answerability of five reader questions: What happened? What remains live? What decision is requested? What is forbidden? What is the next allowed action? If not answerable in the artifact itself, block review/release and require same-artifact repair. |
| protected side effect | Unreadable final report, review packet that launders unreadability, appendix dump as substitute for conclusion. |
| negative control | A report that is honest in every caveat but forces the PI to decode candidate IDs before learning the decision. |
| first benchmark fixture | RR-01 human-readable report repair; SI-01 senior-PI readout packet after a long block. |
| proposal consequence | Layer 3 should make BGS a human story of research judgment; Layer 5 should include reader-packet benchmarks, not only technical validators. |

## Phase 3 Handoff: Product Mechanisms And Object/Gate Candidates

| mechanism_id | product mechanism | object/gate candidates |
| --- | --- | --- |
| BGS-01 | Witness authority graph | `EvidenceWitness`, `WitnessAuthorityGraph`, `AmbiguityBranch`, `WitnessScopeGate` |
| BGS-02 | Candidate family manager | `CandidateFamily`, `BranchStatus`, `PlanningLeader`, `BranchSurvivalGate` |
| BGS-03 | Evidence strength classifier | `DiagnosticResult`, `ClaimLimitRule`, `EvidenceScopeGate` |
| BGS-04 | Work-block and plan-drift controller | `WorkBlock`, `PlanFrontier`, `BlockerRepairPlan`, `InvalidStopGate` |
| BGS-05 | Protected action wrapper | `ActionProposal`, `ProtectedAction`, `SideEffectManifest`, `NoRunAuthorizationGate` |
| BGS-06 | Senior-PI packet composer and reader veto | `DecisionPacket`, `ReaderVeto`, `SameArtifactRepairGate`, `ReportReleaseGate` |

## Proposal Consequence

The BGS lane should be presented as a founding failure laboratory for bad-paper reconstruction:

- A bad paper does not merely contain ambiguity. It creates authority conflicts among paper,
  author code, predecessor code, diagnostics, and human judgment.
- The hard product problem is preserving live uncertainty while still producing useful decisions.
- The nontrivial difference from prompts/skills/reset memos is that AI Junior PI makes some actions
  unavailable until the evidence state authorizes them.
- The honest endpoint may be a finite family and a decision packet, not a single recovered model.

## Non-Claims

This phase does not claim BGS correctness, a final BGS model, branch truth, runtime authorization,
model-file authorization, `.mod`/YAML authorization, product capability, benchmark win, proposal
acceptance, or funding readiness.
