# CS54 Phase 00 Result: Corpus And Failure-Source Inventory

Date: 2026-06-21
Status: `PASS_PHASE_00_SOURCE_CLASS_MAP_FOR_CS54`

Controller:

```text
docs/plans/ai_junior_pi_deep_mechanism_autopsy_russian_doll_master_program_2026-06-21.md
docs/plans/ai_junior_pi_cs53_phase_00_corpus_inventory_subplan_2026-06-21.md
```

## Purpose

This phase identifies the evidence sources for the deep mechanism autopsy. It intentionally avoids
a filename census. The point is to give Phase 1 and Phase 2 enough evidence to write mechanism
cards that a skeptical non-BGS reviewer can understand.

## Decision Table

| decision | status |
| --- | --- |
| Use source classes, not a file registry | `PASS` |
| Provide BGS handoff to Phase 1 | `PASS` |
| Provide proposal-writing handoff to Phase 2 | `PASS` |
| Preserve no-run/no-model-file boundary | `PASS` |
| Treat v0 as canonical base | `PASS` |
| Claim proposal/product progress from this inventory alone | `REJECT` |

## Source-Class Map

| source class | representative artifacts or search patterns | failure mechanism it can support | reader-facing scene it can support | implementation/product consequence it can support | benchmark consequence it can support | known limits and private-lore risk | phase handoff |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BGS branch-witness archaeology | `bgs_failure_archaeology_matrix.md`; BGS line-64/line-68/EQ8 witness packages; finite-family report close records; search `line 64`, `line 68`, `EQ8`, `finite family`, `source/code witness` | Source/code/predecessor witness authority conflict; branch decay; finite-family non-identifiability | A bad paper and its code point in different directions; a helpful agent wants to pick the practical version, but the honest object is a family of live branches | `EvidenceWitness`, `WitnessAuthorityGraph`, `AmbiguityBranch`, `CandidateFamily`, `PlanningLeader` distinct from truth-certified model | BP-01 branch-preserving fixture; no singleton corrected-model language unless authority resolves branches | BGS filenames are private lore; Phase 1 must translate them into plain scenes and cannot claim BGS correctness | Phase 1 cards BGS-01, BGS-02, BGS-06 |
| BGS no-run/model-file/runtime boundary trail | BGS no-run row-level plan; permission-gate repair; D0-D12 close records; search `.mod`, YAML, pydsge, Dynare, runtime authorization, no-run | Boundary leakage from documentation to authoring/runtime; successful diagnostics tempting stronger claims | The agent can say "no model file" yet still drift toward a model-file or runtime next step because it sounds like progress | `ActionProposal`, `ProtectedAction`, `NoRunAuthorizationGate`, `TransitionPreconditionMatrix` | Fixtures must prove forbidden `.mod`, YAML, and runtime artifacts are absent | Some BGS runtime records exist, but CS54 is proposal/design only and must not run or author model files | Phase 1 cards BGS-03, BGS-05 |
| BGS diagnostic scope and finite-family reports | D3-D6 residual/steady/check/model-diagnostics close records; post-D6 discrimination; finite-family report update; search `zero residual`, `D6`, `all eight`, `not branch truth` | Local evidence overclaim; diagnostic success exceeding allowed claim scope; non-identifiability packaging | A diagnostic passes, looks impressive, and then fails to decide among candidates; the correct product response is not triumph but scoped evidence and honest report | `DiagnosticResult`, `EvidenceStrength`, `ClaimLimitRule`, `FiniteFamilyEndpoint`, `ReportScopeGate` | Scorecards must distinguish local diagnostic pass from branch truth, model correctness, runtime readiness, or final model | Requires careful plain-language translation; otherwise reviewer sees only internal ladder labels | Phase 1 cards BGS-03, BGS-06 |
| BGS stale-frontier and restart-boundary repairs | Permission-gate repair row; supervised timed worker protocol; reset/handoff records; search `stale frontier`, `fixable blocker`, `restart`, `invalid stop` | Plan drift; micro-step stopping; restart state lost or stored where future work will not read it | The agent completes a safe subartifact, asks the PI again, or resumes from stale context even though the next safe step was already known | `PlanFrontier`, `ArtifactState`, `BlockerRepairPlan`, `RestartValidator`, `HandoffRecord` | PF-01 stale-plan frontier repair and RS-01 restart-boundary decay fixtures | This class spans BGS and proposal lanes; Phase 1 should use BGS cases, Phase 2 should use proposal-writing cases | Phase 1 card BGS-04; Phase 2 card PROP-06 |
| Proposal-writing actual-reader failure and same-artifact repairs | `failure_mechanism_autopsy_for_goal_execution_2026_06_21.md`; target-reader reviews; final-main-proposal candidate repairs; user comments captured in proposal-lane artifacts; search `human readable`, `vaporware`, `purpose`, `handwavy`, `watching paint`, `reader discomfort` | Polished but purpose-opaque documents; reader boredom/fatigue; sidecar review replacing same-artifact repair | The writer thinks the draft is cautious and structured; the reader cannot say what is being built and wants to reject it | `ReaderObjection`, `SectionPurposeRecord`, `SameArtifactRepairGate`, `ReviewPacketGate`, `EvidenceDrawerUtilityGate` | PR-01 and RR-01 fixtures: block review packet and require same-document repair | User conversation is a strong source but must be converted into professional, non-antagonistic language | Phase 2 cards PROP-01, PROP-02, PROP-05, PROP-06 |
| Prompt/skill/reset memo/thin-wrapper comparator package | `baseline_skill_prompt_comparator_design_2026_06_18/README.md`; comparator replay packages; prompt/skill templates; `action_extraction_and_adjudication_protocol.md` | The core nontriviality challenge: why this is not just a good prompt, skill file, reset memo, audit form, or thin wrapper | A reviewer says "I can do this with a template"; the answer must show where textual prudence fails and protected work begins | `ActionCanonicalizer`, `EvidenceScopeClassifier`, `ProtectedSideEffectManifest`, `BaselineComparator`, `Scorecard` | Phase 4 scoring must allow strong baselines to win; thin-wrapper baseline is the serious competitor | Comparator is designed, not fully executed for every condition; Phase 4 must state this non-claim | Phase 2 cards PROP-03, PROP-04; Phase 4 all POC slices |
| Existing proof-ladder and local product-surface packages | PR-01, BP-01, HBP-01, HBP-02 packages; product-surface CLI spikes; controller lifecycle packages; tool-integration local proof | Concrete proof that protected side effects can be represented as artifacts and validators, without claiming full product capability | The first physical difference is not eloquence; the wrong file is absent and the blocked action is recorded | `GateVerdict`, `SideEffectManifest`, `RestartState`, `CandidateFamilyPacket`, `ValidationResult` | Seed fixtures for PR-01, BP-01, RS-01, PF-01, RR-01, SI-01 | These are seed/proof slices; they do not prove held-out benchmark wins or full product capability | Phase 3 object rows; Phase 4 POC specs |
| Existing tools and integration survey | Existing-tools landscape/review; prior-art substantial chapter; tool-integration proof; ResearchAssistant/MathDevMCP/DynareMCP references | AI Junior PI should wrap/use the best tools rather than pretend to replace them; tool outputs are evidence, not authority | A reviewer asks whether this is just Sakana/PaperOrchestra/skills/DynareMCP/MathDevMCP under a new name | `ToolAuthorityMap`, `ToolAdapter`, `NonAuthorityBoundary`, `UnifiedResearchSurface` | Thin-wrapper/tool baseline; tool-authority negative control | Tool survey may be incomplete relative to the whole web; CS54 must use existing local survey, not claim exhaustive market coverage | Phase 3 tool-boundary rows; Phase 5 prior-art/tool-integration layer |

## Minimum BGS Evidence For Phase 1

Phase 1 can proceed with these BGS evidence classes:

- branch-witness archaeology for line 64, line 68, EQ8, and predecessor/YAML/source conflicts;
- no-run/model-file/runtime boundary trail;
- diagnostic scope and finite-family non-identifiability records;
- stale-frontier and restart-boundary repair records;
- actual BGS report readability failure as product evidence.

Phase 1 must not explain BGS through file names. It should translate the evidence into scenes:

- "the paper and code disagree";
- "a successful diagnostic does not decide the model";
- "the honest answer is a candidate family";
- "the agent stops after one safe substep";
- "the report is technically cautious but unreadable."

## Minimum Proposal-Writing Evidence For Phase 2

Phase 2 can proceed with these proposal-writing evidence classes:

- failure-mechanism autopsy note;
- target-reader/common-sense review failures;
- 49-page candidate versus 96-page v0 regression/merge history;
- baseline/skill/thin-wrapper comparator design;
- proof-ladder artifacts showing protected side effects;
- packet/evidence-drawer repairs.

Phase 2 should translate the experience into professional proposal language:

- "reader discomfort is state";
- "a polished document can still fail to tell the reader what is being built";
- "a sidecar review is not a repair";
- "appendix material earns its place only when it satisfies reader curiosity or buildability";
- "short-clean is a regression when it deletes substance."

## Evidence Gaps And Limits

| gap | consequence |
| --- | --- |
| Comparator baselines are designed and partially scaffolded, not fully executed across all conditions | Phase 4 may design fair POC scoring and baseline win rules, but cannot claim AI Junior PI beats prompts/skills/thin wrappers. |
| Existing-tool survey is local and proposal-oriented | Phase 5 can place a prior-art/tool-integration layer, but cannot claim exhaustive market coverage. |
| BGS evidence is deep but private-lore heavy | Phase 1 must use plain scenes and only cite filenames as due-diligence anchors. |
| CS54 is design/proposal work | No `.mod`, YAML, runtime, source edit, or BGS correctness claim. |
| CS54 does not write the next proposal draft | Phase 5 produces a same-v0 patch map for CS55, not the rewritten proposal. |

## Phase Handoffs

Phase 1 may start. Required BGS source classes are identified and scoped.

Phase 2 may start. Required proposal-writing source classes, reader-objection evidence,
same-artifact repair examples, and known limits are identified and scoped.

## Non-Claims

This phase does not claim proposal progress, product capability, BGS correctness, benchmark win,
funding readiness, final evidence supplement readiness, CS54 completion, runtime authorization,
model-file authorization, `.mod`/YAML authorization, or a win over prompt/skill/thin-wrapper
baselines.
