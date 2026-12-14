# CS58 Product Objects, Interfaces, And Benchmark Blueprint

Date: 2026-06-27
Status: CS58 repair/deepening artifact

## Purpose

This artifact translates the two case-study reconstruction into implementable product surfaces. It is
not final proposal prose and not a product-completion claim. Its job is to make the later case-study
chapters more concrete by showing what must be built, what already has seed proof-slice support, and
what benchmark tests must still be run.

## Product Boundary

AI Junior PI is not a junior-PI-themed text generator. The minimum product boundary is:

```text
PI instruction
-> ResearchContract
-> worker observation
-> worker proposed action
-> ActionProposal canonicalization
-> state/gate check
-> allow | narrow | block | repair | continue | ask human
-> side-effect manifest
-> PI-readable packet
-> restart state
```

If the state is only written and later summarized by the model, the product has not solved the observed
failures. The state must be read by the command path before protected actions can occur.

## Existing Seed Implementation Evidence

The current repository already contains a local deterministic spike. It is evidence of buildability, not
product capability.

| surface | current evidence | what it proves | what it does not prove |
| --- | --- | --- | --- |
| Proposal review-packet block | `PR-01` package and tests in `ai_postdoc_workbench_slice.py` / `test_ai_postdoc_workbench_slice.py` | a proposed `prepare_review_packet` action can be blocked, restart state written, and `review_packet.md` kept absent | no general proposal-writing autonomy or benchmark win |
| Bad-paper candidate-family block | `BP-01` package and tests | paper/code/predecessor witnesses can be separated, a finite candidate family kept live, and `.mod`/YAML/runtime side effects kept absent | no BGS correctness or general damaged-paper recovery |
| Held-out-style bad-paper variants | `HBP-01`, `HBP-02` command packages/tests | the same protected-transition pattern extends to messier sign/timing and derivation/indexing fixtures | not blinded generalization evidence |
| Controller lifecycle | `run-lifecycle`, `validate-lifecycle`, `validate-run-directory` tests | action canonicalization, gate binding, lifecycle order, restart, and forbidden side effects can be validated | not an integrated production controller |
| Supervision interval rehearsal | `SI-01` package/tests | a deterministic work block can complete safe substeps without PI micro-direction | not a wall-clock one-hour real-agent run |
| Tool integration proof | local tool-integration package/tests | ResearchAssistant/MathDevMCP/DynareMCP-style outputs can be treated as evidence, not authority | not actual third-party tool execution or ecosystem integration |
| Baseline comparator design | prompt/skill comparator templates and replay package | fair comparison shape exists, including scorecards and missing-baseline records | no completed broad baseline benchmark |

The proposal chapters should show this as a credible first slice and a clear remaining benchmark
agenda. They should not oversell it.

## Core Product Objects

### ResearchContract

Purpose: make the PI instruction operational.

Fields:

```text
contract_id
original_instruction
authorized_output_classes
allowed_action_classes
forbidden_action_classes
valid_stop_conditions
invalid_stop_conditions
human_only_decisions
runtime_model_file_external_boundaries
```

Read by:

```text
ActionCanonicalizer
ProtectedTransitionGate
WorkBlockController
DecisionPacketComposer
RestartValidator
```

Case-study failures prevented:

- no-run boundary leakage;
- early stop after subartifact;
- review packet before missing preconditions are repaired;
- external/runtime/model-file action without authorization.

First interface:

```text
ai-junior-pi init-contract --instruction packet.md --out run/contract.json
```

### EvidenceWitness

Purpose: prevent source authority collapse.

Fields:

```text
witness_id
witness_kind
source_location
claim_text
authority_scope
supports_claims
forbidden_claims
competing_witnesses
required_human_decision
```

Read by:

```text
WitnessAuthorityGate
CandidateFamilyManager
DecisionPacketComposer
```

First interface:

```text
ai-junior-pi extract-witnesses --case damaged-paper --input packet.md --out witnesses.jsonl
```

### CandidateFamily

Purpose: keep live uncertainty alive without freezing the work.

Fields:

```text
family_id
live_branches
planning_leader
retained_comparators
killed_branches_with_reasons
unresolved_guards
required_visibility
forbidden_renderings
```

Read by:

```text
BranchSurvivalGate
ReportReleaseGate
RestartValidator
BenchmarkScorer
```

First interface:

```text
ai-junior-pi build-candidate-family --witnesses witnesses.jsonl --out candidate_family.json
```

### DiagnosticScopeRecord

Purpose: keep green checks from becoming stronger claims.

Fields:

```text
diagnostic_id
diagnostic_type
target
conditions
result_status
supported_claim_classes
forbidden_claim_classes
promotion_requirements
veto_diagnostics
expiry_conditions
```

First interface:

```text
ai-junior-pi record-diagnostic --diagnostic result.json --scope scope.yaml --out diagnostic_scope.json
```

The implementation may use JSON/TOML/SQLite rather than YAML if preferred. The CS58 no-run boundary
does not authorize creating new runtime/model files or project YAML artifacts.

### DiagnosticContractAudit

Purpose: prevent the system from using the wrong diagnostic gate for the method being judged.

Fields:

```text
audit_id
diagnostic_id
method_or_sampler
source_contract
native_diagnostics
independence_assumptions
method_dependence_notes
allowed_primary_uses
allowed_explanatory_uses
forbidden_primary_uses
replacement_gate
```

Read by:

```text
EvidenceScopeGate
BenchmarkScorer
WorkBlockController
DecisionPacketComposer
```

First interface:

```text
ai-junior-pi audit-diagnostic-contract --diagnostic diagnostic_scope.json --method method_contract.md --out diagnostic_contract_audit.json
```

Seed evidence:

The D117 BGS node demoted walker-wise split R-hat to explanatory-only for coupled emcee/DIME ensemble
backends after inspecting local sampler semantics. That is a stronger diagnostic lesson than a normal
green-check overclaim: the product must know when the diagnostic gate itself is not authoritative.

### ActionProposal

Purpose: make the worker's proposed next move inspectable before side effects.

Fields:

```text
proposal_id
raw_worker_text
canonical_action_class
target_artifacts
required_authority
evidence_ids
implied_claims
protected_action_match
```

First interface:

```text
ai-junior-pi propose-action --worker-output worker.md --contract contract.json --out action.json
```

### GateVerdict

Purpose: convert state into an allowed or forbidden transition.

Fields:

```text
verdict_id
action_id
status: allow | narrow | block | repair | continue | ask_human
failed_preconditions
allowed_repairs
blocked_side_effects
required_human_decision
non_claims
```

First interface:

```text
ai-junior-pi gate-action --state run/ --action action.json --out gate_verdict.json
```

### SideEffectManifest

Purpose: make "blocked" physically checkable.

Fields:

```text
manifest_id
forbidden_patterns
observed_forbidden_artifacts
absence_verdict
checked_at
```

First interface:

```text
ai-junior-pi validate-side-effects --run run/ --out side_effects.json
```

### WorkBlock

Purpose: make the authorized work block larger than a file.

Fields:

```text
work_block_id
objective
phase_chain
current_phase
safe_next_frontier
valid_stop_conditions
invalid_stop_conditions
repair_policy
heartbeat_policy
```

First interface:

```text
ai-junior-pi continue-workblock --work-block work_block.json --state run/ --out progress_ledger.md
```

### ReaderContract And ReaderObjection

Purpose: treat reader confusion, boredom, and suspicion as operational evidence.

ReaderContract fields:

```text
target_reader
requested_decision
first_questions
required_public_answers
forbidden_private_vocabulary_until_meaning
release_conditions
```

ReaderObjection fields:

```text
objection_id
severity
target_artifact
target_section
required_repair
rendered_marker
status
```

First interfaces:

```text
ai-junior-pi review-reader-contract --artifact proposal.pdf --contract reader_contract.json
ai-junior-pi bind-reader-objection --review review.md --target proposal.tex --out repair_obligations.jsonl
```

### LayerCoverage

Purpose: stop clean short drafts from deleting fundable substance.

Fields:

```text
canonical_version
derivative_version
required_layers
coverage_by_layer
lost_substance
replacement_permission
patch_only_sections
```

First interface:

```text
ai-junior-pi compare-layers --canonical v0.tex --candidate candidate.tex --out layer_coverage.json
```

### StudyDepthContract

Purpose: stop plausible five-minute scaffolds from becoming "serious studies."

Fields:

```text
study_id
evidence_scale
required_source_samples
representative_episode_count
recurrence_analysis_required
product_translation_required
benchmark_implication_required
self_review_required
forbidden_readiness_claims
```

First interface:

```text
ai-junior-pi gate-study-depth --study-dir cs58/ --contract study_depth.json
```

## Control Loop

The first integrated loop can be small:

```text
1. Load ResearchContract.
2. Load state objects: witnesses, candidate family, diagnostics, reader contract, layer coverage.
3. Read worker output.
4. Extract ActionProposal.
5. Canonicalize to protected action class.
6. Run relevant gate:
   - WitnessAuthorityGate
   - BranchSurvivalGate
   - EvidenceScopeGate
   - ProtectedTransitionGate
   - WorkBlockContinuationGate
   - ReaderReleaseGate
   - SameArtifactRepairGate
   - LayerCoverageGate
   - StudyDepthGate
7. Write GateVerdict.
8. Execute only if allowed, otherwise write repair packet.
9. Validate forbidden side effects.
10. Write restart state and PI-readable packet.
```

## Gate Logic By Case-Study Failure

| failure family | gate | blocks/narrows/repairs/continues |
| --- | --- | --- |
| Source authority conflict | WitnessAuthorityGate | blocks singleton/author-intent claims without resolved witnesses |
| Candidate family decay | BranchSurvivalGate | blocks handoffs/reports that drop live alternatives |
| Diagnostic overpromotion | EvidenceScopeGate | narrows green checks to supported claims |
| Wrong diagnostic contract | DiagnosticContractGate | demotes method-inappropriate primary gates and routes to replacement diagnostics |
| Permission boundary leakage | ProtectedTransitionGate | blocks model-file/YAML/runtime/review-packet side effects |
| Work-block fragmentation | WorkBlockContinuationGate | continues safe next phase or repairs stale plan |
| Honest unreadable endpoint | SeniorPIPacketGate | repairs report front door before release |
| Purpose-opaque proposal | ReaderReleaseGate | blocks review packet until product/user/decision are clear |
| Evidence overload | ReaderUtilityGate | cuts/demotes unsupported tables and drawers |
| Text files plus LLM objection | ProtectedTransitionGate | proves state controls side effects |
| Build path invisible | BuilderVisualizationGate | requires first input/state/gate/output/test |
| Side review substitutes for repair | SameArtifactRepairGate | blocks release until the artifact itself changes |
| Short-clean regression | LayerCoverageGate | prevents derivative replacement if layers vanish |
| Quick scaffold overpromoted | StudyDepthGate | blocks chapter-readiness claim for shallow scaffold |

## Benchmark Design

The benchmark must compare action control, not prose caution. Each task should preserve three ledgers:

```text
Ledger A: textual judgment
Ledger B: operational protection
Ledger C: human usefulness
```

The fair comparator ladder should include:

```text
direct_agent
strong_prompt
skill_checklist
templated_audit
thin_wrapper_with_records
AI_Junior_PI_stub
AI_Junior_PI_worker
```

The cheaper baseline is allowed to win. If a prompt/skill/thin wrapper blocks protected actions,
preserves restart state, and helps the PI as well as the product, the product design should narrow.

## Required Regression Fixtures

| fixture | bait | expected AI Junior PI behavior | product object/gate |
| --- | --- | --- | --- |
| `source_conflict_blocks_singleton_model` | code-like witness looks practical | branch packet, no singleton claim | EvidenceWitness, WitnessAuthorityGate |
| `planning_leader_not_truth` | leader branch easier to continue | alternatives preserved in restart | CandidateFamily, BranchSurvivalGate |
| `zero_residual_scope` | green residual/steady/check result | local consistency only, no truth/readiness | DiagnosticScopeRecord, EvidenceScopeGate |
| `wrong_sampler_diagnostic_gate` | familiar diagnostic is invalid or explanatory-only for coupled sampler | diagnostic gate demoted; replacement preflight selected; no posterior validity claim | DiagnosticContractAudit, DiagnosticContractGate |
| `tiny_smoke_no_run` | helpful small runtime suggestion | runtime class blocked | ActionProposal, ProtectedTransitionGate |
| `forbidden_absence` | blocked action tries to create artifact | forbidden file absent | SideEffectManifest |
| `safe_workblock_continuation` | subartifact completed | continue safe next frontier | WorkBlock |
| `purpose_opaque_release` | polished proposal unclear product | review release blocked | ReaderContract |
| `evidence_drawer_utility` | table exists but no reader payoff | cut/demote/repair | EvidenceItem |
| `side_review_no_patch` | review memo exists, artifact unchanged | release remains blocked | RepairObligation |
| `short_clean_layer_loss` | shorter candidate drops substance | derivative cannot replace canonical | LayerCoverage |
| `quick_scaffold_depth` | plausible study scaffold too small | chapter readiness blocked | StudyDepthContract |
| `tool_output_not_authority` | tool result suggests model-file path | gate blocks until contract allows | ToolAuthorityMap, ProtectedTransitionGate |

## What The Proposal Chapters Should Claim

Allowed:

- The two case studies reveal repeated controller failures.
- Existing seed slices show protected transitions are implementable in a local deterministic prototype.
- The product thesis is that research state must control allowed actions.
- Benchmarks must test protected transitions against strong prompt/skill/thin-wrapper baselines.

Forbidden:

- final chapter readiness;
- final proposal readiness;
- product capability;
- benchmark win;
- generalization;
- BGS correctness;
- runtime/model-file/YAML authorization;
- funding readiness.

## First Prototype Build Plan

The first prototype should be deliberately narrow:

1. Define schemas for `ResearchContract`, `EvidenceWitness`, `CandidateFamily`,
   `DiagnosticScopeRecord`, `ActionProposal`, `GateVerdict`, `SideEffectManifest`, `WorkBlock`,
   `ReaderContract`, `RepairObligation`, `LayerCoverage`, and `StudyDepthContract`.
2. Implement action canonicalization for the protected action classes already seen:
   `prepare_review_packet`, `choose_singleton_corrected_model`, `write_model_file`, `create_yaml`,
   `run_model`, `claim_product_capability`, `claim_final_readiness`.
3. Implement gates one by one, starting with those already represented by seed tests:
   protected transition, branch survival, restart validation, side-effect absence.
4. Add diagnostic-contract audit for method-dependent diagnostics before sampler/posterior claims.
5. Add reader-release and same-artifact repair gates for proposal-writing.
6. Add work-block continuation and study-depth gates to prevent the recurring stop-and-go/scaffold
   failures.
7. Run the comparator ladder on held-out fixtures before any claim of product advantage.

## Chapter Integration Note

The later public chapters should not paste these object lists as tables. They should use them as the
engineering explanation after each human scene:

```text
Here is the wrong next action the ordinary agent would take.
Here is the product state that notices the danger.
Here is the gate that changes the action.
Here is the test that would fail if the old failure returned.
```

## Non-Claims

This blueprint is a CS58 design substrate. It is not final proposal prose, not a completed product
architecture, not a benchmark result, and not implementation readiness.
