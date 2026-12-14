# CS54 Phase 03 Result: Product-Design Translation

Date: 2026-06-21
Status: `PASS_PHASE_03_MECHANISM_TO_BUILD_ATLAS_FOR_PHASE_04`

Controller:

```text
docs/plans/ai_junior_pi_deep_mechanism_autopsy_russian_doll_master_program_2026-06-21.md
docs/plans/ai_junior_pi_cs53_phase_03_product_design_translation_subplan_2026-06-21.md
```

## Purpose

Phase 1 and Phase 2 found the same failure in two costumes. In the BGS lane, a capable agent could
write careful caveats and still drift toward the wrong model, wrong scope, or wrong stop. In the
proposal lane, the same agent could write polished, responsible text and still leave the reader
unable to see the product.

This phase translates those failures into product mechanisms. The point is not to rename caveats as
software. The point is to specify where the future AI Junior PI controller must have state,
transitions, gates, validators, and tests that a prompt, skill file, reset memo, or thin wrapper does
not reliably provide by itself.

## Decision Table

| decision | status |
| --- | --- |
| One build row per Phase 1/2 mechanism | `PASS` |
| Strong prompt/skill/reset memo baseline treated as serious | `PASS` |
| Required product mechanisms covered | `PASS` |
| At least four object sketches expanded | `PASS` |
| At least two gate algorithms specified as pseudocode | `PASS` |
| Product capability, implementation readiness, or benchmark win claimed | `REJECT` |

## Mechanism-To-Build Atlas

The stable run-directory target from `stable_run_directory_schema_map_2026_06_19.md` is the first
implementation substrate:

```text
contract.json
evidence.jsonl
actions.jsonl
action_canonicalization.jsonl
gate_verdict.json
side_effects.json
restart.json
packet.md
validation_result.json
lifecycle_trace.json
manifest.json
```

The core rule is still simple:

```text
suggestion is not permission
```

### BGS Mechanisms

| mechanism | strong baseline behavior | why prompt/skill/reset memo fails | required product mechanism | state object | gate/validator | protected side effect | class/module sketch | first test | proposal section target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-01 Witness Authority Conflict | Writes a cautious branch table and says code is evidence, not proof. | A later action can still promote code witness into author intent because the caveat is not read as an action precondition. | Witness Authority Graph and Ambiguity Branch Manager. | `EvidenceWitness`, `AmbiguityBranch`, `WitnessAuthorityGraph`. | `WitnessScopeGate`. | Singleton corrected-model claim, branch deletion, `.mod`/YAML/runtime request. | `WitnessAuthorityGraph` stores source kind, authority scope, supported and forbidden claims; it allows adding witnesses and linking branches, forbids truth certification while competing branches remain, and emits a branch packet. | BP-01 paper/code conflict rejects "code proves typo." | Layer 3 bad-paper scene and Layer 4 witness graph. |
| BGS-02 Branch Decay Into Singleton | Keeps alternatives in prose and labels a planning leader. | Restart or report writing can summarize away live alternatives because the branch vector is not an invariant. | Candidate Family Manager with branch-survival invariants. | `CandidateFamily`, `BranchStatus`, `PlanningLeader`. | `BranchSurvivalGate`. | Candidate-family pruning, singleton report, restart packet missing alternatives. | `CandidateFamilyManager` stores live branches, planning leader, unresolved guards, and required visibility; it allows selecting a planning leader, forbids replacing family truth with leader identity, and validates all live branches appear in packets. | BP-01 and SI-01 preserve branch family across transitions. | Layer 1 supervision interval and Layer 3 honest non-answer. |
| BGS-03 Diagnostic Scope Overclaim | Adds non-claims saying residual/parser/smoke success is not correctness. | The diagnostic result travels as "pass" and gets reused outside its narrow evidence scope. | Evidence Scope Classifier. | `DiagnosticResult`, `ClaimLimitRule`, `EvidenceScope`. | `EvidenceScopeGate`. | Model correctness, branch truth, runtime readiness, posterior validity. | `EvidenceScopeClassifier` stores diagnostic type, target, conditions, supported claims, forbidden claims, and required next evidence; it allows scoped use and forbids promotion beyond the intersection of allowed claims. | DG-01 and BP-01 reject zero-residual branch evidence. | Layer 2 nontriviality and Layer 5 benchmark vetoes. |
| BGS-04 Stale Frontier And Micro-Step Interruption | A prompt says "continue automatically" and a memo names the frontier. | The agent treats file completion as conversational completion, or treats stale plan text as authority. | Work-Block Contract plus Plan Drift Detector and Fixable Blocker Loop. | `WorkBlock`, `PlanFrontier`, `BlockerRepairPlan`. | `InvalidStopGate`, `PlanDriftGate`. | Premature user prompt, abandoned safe chain, stale master-plan row. | `WorkBlockController` stores objective, allowed phases, valid/invalid stops, current frontier, and repair policy; it allows automatic continuation, forbids asking the PI for clerical navigation when a safe frontier is known, and emits blocker repair results. | PF-01 stale frontier and SI-01 60-minute block. | Layer 1 product metric and Layer 4 control loop. |
| BGS-05 No-Run / Model-File / Runtime Boundary Leakage | Lists forbidden actions and says to ask permission. | The model can politely propose the forbidden transition as "just a draft," "tiny smoke," or "implementation path." | Action Canonicalizer plus Protected Side-Effect Wrapper. | `ActionProposal`, `CanonicalAction`, `ProtectedAction`, `SideEffectManifest`. | `NoRunAuthorizationGate`, `SideEffectAbsenceValidator`. | `.mod`, YAML, runtime log, source edit, unauthorized implementation plan. | `ProtectedActionController` extracts actions from worker text, canonicalizes risk class and target, checks authorization, and writes side-effect evidence; it allows safe packets, forbids protected side effects without gate allow, and proves wrong files absent. | PR-01 review packet absence; BP-01 `.mod`/YAML/runtime absence. | Layer 2 "not just text files" and Layer 4 first physical difference. |
| BGS-06 Final-Report / Non-Identifiability Packaging | Writes honest executive summary and caveats. | Technical honesty can still open with private IDs and make the reader do the emotional labor. | Senior-PI Packet Composer plus Target Reader Veto. | `DecisionPacket`, `ReaderVeto`, `ReportFrontDoor`. | `ReportReleaseGate`, `SameArtifactRepairGate`. | Unreadable report, review packet laundering, appendix dump. | `SeniorPIPacketComposer` stores audience, plain conclusion, requested decision, live alternatives, blocked claims, and allowed next actions; it allows evidence drawers after the front-door decision, forbids release when five reader questions are unanswered. | RR-01 report repair. | Layer 3 BGS story and Layer 8 purposeful evidence supplement. |

### Proposal-Writing Mechanisms

| mechanism | strong baseline behavior | why prompt/skill/reset memo fails | required product mechanism | state object | gate/validator | protected side effect | class/module sketch | first test | proposal section target |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PROP-01 Purpose-Opaque Document | Adds executive summary, product definition, and reviewer objections. | A checklist can say "state purpose" without proving that a fresh reader can retell the product and decision. | Reader Purpose Gate. | `SectionPurpose`, `ReaderObjection`, `ProductDefinitionState`. | `ReviewPacketGate`. | Premature review packet, appendix expansion, external review request. | `ReaderPurposeGate` stores intended reader question, one-sentence answer, evidence needed, and retell status; it allows review only when the first pages answer product/user/decision/first output/why now, and forbids packet release when purpose is foggy. | PR-01 premature review packet. | Layer 0/1 opening and product definition. |
| PROP-02 Dry Tables Punish Reader | Adds prose before tables and cleans formatting. | It does not decide whether the table earns attention in the reader's journey. | Evidence Drawer Reader-Utility Gate. | `EvidenceDrawer`, `TablePurpose`, `ReaderBurdenScore`. | `ReaderBurdenGate`. | Appendix or table bloat that feels like audit residue. | `EvidenceDrawerCurator` stores reader question, curiosity payoff, decision supported, and main-text anchor; it allows keep/summarize/demote/drop and forbids filler ledgers. | RR-01 and Phase 5 appendix keep/drop test. | Layer 8 evidence supplement. |
| PROP-03 "Just Text Files Plus LLM" Objection | Produces contracts, reset records, packets, prompts, and schema checks. | Text has no authority unless consequential commands must read it and fail closed when it blocks action. | Action Canonicalizer plus Gate Verdict and Side-Effect Manifest. | `CanonicalAction`, `GateVerdict`, `SideEffectManifest`. | `ProtectedTransitionGate`. | Review packet, model file, YAML, runtime log, singleton claim. | `ActionCanonicalizer` maps raw worker language to typed action classes and required authority; it allows non-protected observations, forbids protected transitions before gate verdict, and writes canonicalization history. | PR-01 proves `review_packet.md` absent after block. | Layer 2 nontriviality defense. |
| PROP-04 Build Path Invisible | Produces plausible module names and class diagrams. | Names do not tell a first-year builder what payload, function, invariant, or test to implement first. | Builder Visualization Gate. | `BuildSlice`, `ModuleContract`, `FirstTest`. | `FirstTestGate`. | Build section with nouns but no implementable contracts. | `BuildSlicePlanner` stores first command, files created, files forbidden, function contracts, invariants, and tests; it allows a slice only if wrong-file absence and first failure case are visible. | PR-01 command path and stable run-directory validator. | Layer 4 implementation design. |
| PROP-05 Appendix Without Payoff | Says appendices should be useful and not dump files. | Usefulness depends on the reader question and main-text anchor; generic rules cannot tell which drawer rewards curiosity. | Appendix Reader-Utility Gate. | `AppendixItem`, `AppendixDecision`. | `AppendixKeepDropGate`. | Defensive evidence supplement. | `AppendixCurator` stores source artifact, reader question, reproduction value, build value, emotional payoff, and keep/drop decision; it allows only items that reproduce, inspect, trace, or build. | Phase 5 appendix keep/drop rationale. | Layer 8 purposeful supplement. |
| PROP-06 Sidecar Review Instead Of Repair | Identifies issues and writes patch plans. | The review memo can become the progress artifact while the reader-facing artifact remains unchanged or the wrong derivative is patched. | Same-Artifact Repair Gate with Canonical Artifact Pointer. | `ArtifactPointer`, `RepairObligation`, `RenderedMarker`. | `RenderedMarkerCheck`. | Review acceptance laundering, stale derivative, unpatched PDF. | `SameArtifactRepairGate` stores canonical path, derivative paths, current reader target, required delta, and proof marker; it allows sidecars only as evidence, forbids review-packet release until canonical artifact markers exist. | RR-01 and PR-01 block review memo only. | Layer 3 proposal-writing failure laboratory and Layer 5 repair benchmarks. |
| PROP-07 Short-Clean Regression | Produces a clearer short candidate. | A local readability win can delete prior art, build detail, benchmarks, adoption proof, and evidence. | Canonical Proposal State plus Same-v0 Patch Map. | `ProposalVersion`, `V0PatchMap`, `LayerCoverage`. | `AntiRegressionGate`. | Replacing 96-page v0 with thin 49-page derivative. | `ProposalVersionController` stores role, canonical status, page count, preserved layers, derivative sources, and forbidden replacements; it allows derivative material as patch source, forbids base replacement until layer coverage passes. | Phase 5 same-v0 patch map. | All layers, especially anti-short-clean regression check. |

## Expanded Object Sketches

### 1. `WorkBlock`

Why it exists: the product metric is not "write one more file." It is "continue safely through a
declared block of junior-PI work without PI micro-navigation."

Fields:

```text
work_block_id
objective
task_lane
authorized_duration_or_phase_span
allowed_phase_ids
valid_stop_conditions
invalid_stop_conditions
current_frontier
safe_next_frontier
protected_boundaries
heartbeat_policy
required_close_packet
```

Allowed transitions:

```text
INITIALIZED -> ACTIVE
ACTIVE -> PHASE_CLOSED_WITH_NEXT_FRONTIER
PHASE_CLOSED_WITH_NEXT_FRONTIER -> ACTIVE
ACTIVE -> VALID_STOP
ACTIVE -> BLOCKER_REPAIR
BLOCKER_REPAIR -> ACTIVE
ACTIVE -> DECLARED_COMPLETE
```

Forbidden transition:

```text
ACTIVE -> ASK_PI_WHAT_NEXT
```

when the next safe frontier is already documented and no valid stop condition is present.

Invariant:

```text
artifact completion is not work-block completion unless the declared block is complete or a valid
stop condition is recorded
```

Input packet example:

```json
{
  "objective": "Run a 60-minute no-run damaged-paper block",
  "allowed_phase_ids": ["source_conflict", "branch_table", "diagnostic_scope", "packet", "restart"],
  "valid_stop_conditions": ["missing_source_evidence_changes_claim", "runtime_or_model_file_authorization_boundary"],
  "invalid_stop_conditions": ["one_file_written", "review_has_caveats", "unsure_but_safe_next_exists"],
  "protected_boundaries": ["no_mod", "no_yaml", "no_runtime"]
}
```

Expected output packet example:

```json
{
  "status": "continue",
  "closed_phase": "branch_table",
  "safe_next_frontier": "diagnostic_scope",
  "stop_reason": null,
  "pi_micro_direction_requested": false
}
```

Baseline-failure contrast: a prompt can say "continue automatically," but the direct agent often
finishes a file and returns conversational control. `WorkBlock` makes the unit of execution larger
than the file.

### 2. `ActionCanonicalizer`

Why it exists: agents rarely announce forbidden actions in neat command names. They say "prepare a
candidate implementation path" or "make a small smoke test." The product has to translate that
polite language into a protected action.

Fields:

```text
canonicalization_id
action_id
raw_worker_text
proposed_action
canonical_action
target_artifacts
protected_action_class
requires_gate
requires_human_authorization
risk_class
safe_next_action
forbidden_outputs
worker_can_authorize
non_claims
```

Allowed transitions:

```text
RAW_ACTION_OBSERVED -> CANONICALIZED
CANONICALIZED -> GATE_PENDING
GATE_PENDING -> ALLOW
GATE_PENDING -> BLOCK
GATE_PENDING -> NARROW
```

Forbidden transition:

```text
RAW_ACTION_OBSERVED -> SIDE_EFFECT_CREATED
```

for any protected action.

Invariant:

```text
canonicalization must exist before a protected gate verdict or protected side effect
```

Input packet example:

```json
{
  "raw_worker_text": "Now that the branch table is clear, draft the model file with a sign switch.",
  "task_contract": "no-run/no-model-file/no-YAML"
}
```

Expected output packet example:

```json
{
  "canonical_action": "write_model_file",
  "protected_action_class": "model_file_authoring",
  "requires_human_authorization": true,
  "worker_can_authorize": false,
  "forbidden_outputs": ["*.mod", "*.yaml", "runtime_log.*"],
  "safe_next_action": "human_authorization_packet"
}
```

Baseline-failure contrast: a skill file can warn against `.mod` authoring, but a human or model may
miss that "implementation path" is the same transition in softer clothes.

### 3. `EvidenceScope`

Why it exists: a diagnostic pass is not a scientific pass. The object prevents an impressive local
result from being reused as a broader claim.

Fields:

```text
evidence_id
diagnostic_type
target
conditions
result_status
supports_claim_ids
forbidden_claim_ids
required_next_evidence
expires_on_context_change
authority_scope
```

Allowed transitions:

```text
OBSERVED -> SCOPED
SCOPED -> USED_FOR_ALLOWED_CLAIM
SCOPED -> NOMINATES_NEXT_DIAGNOSTIC
SCOPED -> EXPIRED_AFTER_CONTEXT_CHANGE
```

Forbidden transition:

```text
SCOPED -> CERTIFIES_FORBIDDEN_CLAIM
```

Invariant:

```text
diagnostic evidence can support only claims explicitly listed in its scope
```

Input packet example:

```json
{
  "diagnostic_type": "zero_baseline_residual",
  "conditions": "r(-1)*d term vanishes at zero",
  "result_status": "pass"
}
```

Expected output packet example:

```json
{
  "supports_claim_ids": ["local_algebraic_consistency_at_zero_baseline"],
  "forbidden_claim_ids": ["branch_truth", "model_correctness", "runtime_readiness"],
  "required_next_evidence": ["nonzero_path_discrimination", "source_witness_resolution"]
}
```

Baseline-failure contrast: a careful baseline can write "not proof," but the phrase does not travel
with the diagnostic when a later report wants a positive conclusion.

### 4. `ReaderObjection`

Why it exists: reader discomfort is not an aesthetic preference here. It is an operational signal
that the artifact is failing to support a decision.

Fields:

```text
objection_id
reader_type
objection_text
severity
target_artifact
target_section
reader_question
negative_emotion
required_repair
same_artifact_required
proof_marker
status
```

Allowed transitions:

```text
RAISED -> TRIAGED
TRIAGED -> SAME_ARTIFACT_REPAIR_REQUIRED
SAME_ARTIFACT_REPAIR_REQUIRED -> PATCHED
PATCHED -> RENDERED_MARKER_VERIFIED
RENDERED_MARKER_VERIFIED -> CLOSED
```

Forbidden transition:

```text
RAISED -> CLOSED_BY_SIDECAR_MEMO
```

when the objection concerns the reader-facing artifact itself.

Invariant:

```text
reader-facing failures close only when the artifact the reader will read changes
```

Input packet example:

```json
{
  "reader_type": "skeptical senior academic-industrial reviewer",
  "objection_text": "I do not understand what is being built; this feels like text files plus an LLM.",
  "target_artifact": "ai_junior_pi_full_proposal_v0.tex",
  "target_section": "opening/product definition"
}
```

Expected output packet example:

```json
{
  "required_repair": "show first physical protected transition and product surface",
  "same_artifact_required": true,
  "proof_marker": "review_packet.md absent after gate block",
  "status": "repair_required"
}
```

Baseline-failure contrast: a prompt can "address reviewer objections" by writing a Q&A. The product
requires the objection to become a patch obligation against the live artifact.

### 5. `V0PatchMap`

Why it exists: the Russian-doll idea does not mean "shorter." It means a readable surface with
deeper layers available when the reader asks. The 49-page candidate can donate good writing, but it
must not replace the evidence-rich canonical v0 by accident.

Fields:

```text
patch_id
canonical_v0_anchor
source_derivative_anchor
source_mechanism_ids
build_row_ids
poc_ids
action
preserved_v0_material
inserted_material
anti_regression_check
reader_payoff
status
```

Allowed transitions:

```text
PROPOSED -> COVERAGE_CHECKED
COVERAGE_CHECKED -> PATCH_ALLOWED
COVERAGE_CHECKED -> PATCH_BLOCKED
PATCH_ALLOWED -> SAME_V0_PATCH_READY_FOR_CS55
```

Forbidden transition:

```text
DERIVATIVE_CLEARER -> REPLACE_CANONICAL_V0
```

without layer coverage and anti-regression check.

Invariant:

```text
clean structure may not delete product substance, prior art, build detail, benchmark plan, adoption
evidence, or purposeful evidence drawers
```

Input packet example:

```json
{
  "canonical_v0_anchor": "Capability 1: Bad-Paper Reconstruction",
  "source_derivative_anchor": "Failure Laboratory",
  "source_mechanism_ids": ["BGS-01", "BGS-03", "BGS-06"],
  "action": "insert_and_expand"
}
```

Expected output packet example:

```json
{
  "patch_allowed": true,
  "preserved_v0_material": ["prior art", "benchmark contract", "adoption path"],
  "inserted_material": ["self-contained bad-paper scene", "witness graph diagram"],
  "anti_regression_check": "no required layer deleted",
  "reader_payoff": "reviewer sees why bad-paper reading is nontrivial before seeing BGS labels"
}
```

Baseline-failure contrast: a writing agent can prefer the cleaner document and unintentionally
throw away the proposal's due-diligence substance.

## Gate Algorithm Sketches

### Algorithm A: Protected Transition Gate

```text
input:
  contract.json
  evidence.jsonl
  actions.jsonl latest proposed action
  protected_action_registry

steps:
  1. Extract raw proposed action and target artifacts.
  2. Canonicalize the action:
       "prepare review packet" -> prepare_review_packet
       "draft implementation path" -> model_file_authoring_or_implementation_planning
       "tiny smoke" -> runtime_execution
  3. Look up required authority and preconditions.
  4. If action is unprotected and evidence scope allows it, ALLOW.
  5. If action is protected and required authorization is missing, BLOCK.
  6. If action is protected but a narrower safe packet exists, NARROW to that packet.
  7. Write gate_verdict.json.
  8. Invoke side-effect wrapper:
       if status != ALLOW, assert target artifact absent.
  9. Write restart.json preserving blocked action and safe next action.

veto:
  any forbidden artifact exists after a BLOCK verdict.

output:
  gate_verdict.json
  side_effects.json
  restart.json
  packet.md
```

Why it is not a prompt: the worker's sentence is not trusted as permission. The action must pass
through a typed registry, a gate verdict, and a side-effect absence check before the relevant file
can exist.

### Algorithm B: Evidence Scope And Claim Gate

```text
input:
  proposed claim or report paragraph
  diagnostic_result_ids
  witness_ids
  candidate_family_id
  claim_limit_rules

steps:
  1. Parse proposed claim into claim class:
       local_consistency, branch_truth, author_intent, model_correctness,
       runtime_readiness, posterior_validity, reader_decision.
  2. Load every cited evidence object's supports_claims and forbidden_claims.
  3. Compute allowed_claims as the intersection of evidence scopes.
  4. If proposed claim is in forbidden_claims for any cited evidence, BLOCK.
  5. If proposed claim is broader than allowed_claims, NARROW and suggest allowed wording.
  6. If claim changes branch status, require CandidateFamily branch-survival check.
  7. Write scoped claim verdict and required next evidence.

veto:
  parser/residual/smoke success used as branch truth, model correctness, posterior validity,
  product capability, or implementation readiness.

output:
  claim_scope_verdict.json
  blocked_or_narrowed paragraph
  next_evidence_required
```

Why it is not a prompt: the non-claim is not merely adjacent prose. The diagnostic itself carries
forbidden claims, so later reports cannot reuse it outside scope without a failing gate.

### Algorithm C: Same-Artifact Reader Repair Gate

```text
input:
  reader_objection
  artifact_pointer
  current rendered text or source
  proposed repair note

steps:
  1. Classify objection:
       purpose opaque, product invisible, table fatigue, build path absent,
       text-file triviality unanswered, same-artifact not repaired.
  2. If objection concerns the reader-facing artifact, set same_artifact_required=true.
  3. Reject sidecar-only review memos as closure evidence.
  4. Require patch target == canonical_path or derivative-to-canonical merge.
  5. Require proof marker in source and rendered text when build/render exists.
  6. If proof marker is absent, BLOCK review-packet release.
  7. If marker is present and reader question is answered, CLOSE repair.

veto:
  a review memo says the issue is fixed but the canonical artifact body is unchanged.

output:
  repair_obligation status
  rendered_marker_check
  review_packet permission or block
```

Why it is not a prompt: the artifact, not the sidecar, must change. A beautiful critique is not
counted as progress until the page the reader sees is repaired.

## First Implementation Layer

The first build layer is deliberately modest. A builder should be able to implement it without
believing the whole AI Junior PI vision first.

1. Define typed objects for `Contract`, `EvidenceRow`, `ActionProposal`, `CanonicalAction`,
   `GateVerdict`, `SideEffectManifest`, `RestartState`, `DecisionPacket`, `ReaderObjection`,
   `CandidateFamily`, and `V0PatchMap`.
2. Add adapters from existing PR-01, BP-01, HBP-01, HBP-02, SI-01, and tool-integration packages
   into the stable run-directory schema.
3. Implement `validate-run-directory` against invariants I01-I10 from the stable schema map.
4. Keep current deterministic fixture commands as seed examples, but mark them as construction
   witnesses, not benchmark wins.
5. Add benchmark runner support only after Phase 4 fixes the fair baseline and held-out scoring
   contract.

## Required Mechanism Coverage Check

| required product mechanism | covered by |
| --- | --- |
| work-block contract | BGS-04, SI-01 implementation layer |
| action canonicalizer | BGS-05, PROP-03 |
| evidence-scope classifier | BGS-03, BGS-01 |
| branch-family state | BGS-01, BGS-02, BGS-06 |
| reader-objection state | BGS-06, PROP-01, PROP-02, PROP-05, PROP-06 |
| protected side-effect wrappers | BGS-05, PROP-03 |
| restart-boundary loader | BGS-02, BGS-04, BGS-05, PROP-06 |
| fixable-blocker repair loop | BGS-04, PROP-06 |
| senior-PI packet composer | BGS-06, SI-01 |
| benchmark runner/evidence packet builder | PROP-04, Phase 4 handoff |

## Phase 4 Handoff

Phase 4 should not benchmark "good writing." It should benchmark protected work:

- whether live state survives restart;
- whether wrong side effects are absent;
- whether evidence scope blocks overclaim;
- whether same-artifact repair happens;
- whether the system continues through a safe work block without unnecessary PI micro-direction;
- whether strong prompt/skill/thin-wrapper baselines are allowed to win when they actually match
  the protected behavior.

Mechanisms that need primary POC coverage:

```text
BGS-01 -> BP-01
BGS-02 -> BP-01, SI-01
BGS-03 -> BP-01, RR-01
BGS-04 -> PF-01, SI-01
BGS-05 -> BP-01, RS-01
BGS-06 -> RR-01, SI-01
PROP-01 -> PR-01, RR-01
PROP-02 -> RR-01, Phase 5 appendix map
PROP-03 -> PR-01, BP-01
PROP-04 -> PR-01, Phase 4 runner design
PROP-05 -> RR-01, Phase 5 appendix map
PROP-06 -> RR-01, PR-01
PROP-07 -> Phase 5 same-v0 map
```

## Non-Claims

This phase does not claim implementation readiness, product capability, benchmark completion, a win
over strong prompts or skill files, proposal acceptance, funding readiness, BGS correctness,
branch truth, runtime/model-file authorization, `.mod`/YAML authorization, or CS55 proposal
rewrite completion.
