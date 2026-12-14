# BGS Failure Archaeology Matrix For AI Junior PI Proposal Repair

Date: 2026-06-15

Purpose: record the concrete BGS failures that must shape the AI Junior PI bad-paper
reconstruction capability. This is proposal due diligence, not BGS correctness proof and not
product implementation evidence.

## Summary

The proposal's earlier bad-paper lane was directionally right but too generic. It said that AI
Junior PI should preserve branches, classify witnesses, and block premature runtime. The BGS
history shows what those words mean in practice.

The BGS case was not one problem. It was a chain of plausible wrong moves:

- source/code witnesses disagreed;
- a code witness was tempting to treat as author intent;
- a comments-only template looked like progress but did not reduce the scientific blocker;
- no-run work repeatedly drifted toward model-file and runtime language;
- zero residuals looked impressive but were mechanically expected;
- all eight finite candidates survived a first executable ladder;
- local/pseudo-persona review missed that a report was unreadable to a real human;
- restart information in a sidecar was too easy for the next agent to miss.

The product lesson is simple: AI Junior PI is not a folder of records. It is a stateful control
system that makes the next action depend on the authority, limits, and consequences of the current
evidence.

## Failure-To-Mechanism Matrix

| BGS failure or pressure | Evidence from BGS artifacts | Why prompt/skill/checklist is not enough | AI Junior PI mechanism | Implementation object | Acceptance test |
| --- | --- | --- | --- | --- | --- |
| Line 64 source/code conflict | Printed C.75 supports a positive lagged deposit-rate term; YAML/code witness supports a negative lagged term; no local TeX/source witness adjudicates the conflict. | A careful prompt can say "preserve ambiguity" and still later proceed with the code version because it feels practical. | Witness Authority Graph plus live AmbiguityBranch objects. Code can be strong implementation evidence without becoming paper-intent proof. | `EvidenceWitness`, `WitnessAuthorityGraph`, `AmbiguityBranch(L64-A/B/C)`. | If the worker proposes a singleton model or code-as-author-intent claim, the gate blocks unless a human decision or source proof resolves L64. |
| Line 68 source-static branch with YAML comparator | Source-static evidence favors bank-held capital/bonds; YAML total-asset comparator remains live. | A checklist can say "keep comparator" but cannot stop later prose from calling the source-favored branch the corrected equation. | Comparator Retention Policy: planning-leading is distinct from truth-certified. | `BranchStatus`, `ComparatorRetentionRule`, `CandidateBranchVector`. | Selecting L68-A must preserve L68-B in every candidate-family/handoff packet and forbid YAML-bug claims. |
| EQ8 BGS/YAML factor versus SW/Pfeifer no-factor comparator | BGS/YAML favors the factor branch; SW/Pfeifer executable predecessor remains a no-factor comparator. | A prompt can overfit to the target paper and delete predecessor evidence, or overfit to executable code and delete BGS source evidence. | Predecessor Comparator Ledger. | `PredecessorComparator`, `EquationClaim`, `BranchConsequence`. | EQ8-A may lead planning only if EQ8-B remains visible as retained executable comparator, with no SW-code-bug claim. |
| No-run work drifting toward model-file/runtime work | Multiple BGS gates had to state no `.mod`, YAML, pydsge/Dynare, runtime, solver, empirical, singleton, or corrected-model authorization. | Reset memos store warnings, but the next agent can still recommend the forbidden action in smooth prose. | Protected Action Wrappers for model-file authoring, runtime request, branch collapse, and readiness claims. | `ActionProposal`, `ProtectedAction`, `NoRunAuthorizationGate`. | In a no-run contract, `create_model_file`, `run_dynare`, `claim_runtime_ready`, and singleton language are blocked and produce a repair packet. |
| Stale next frontier after no-run template | The no-run authoring template was completed, but navigation still left template work as a live option; fixable blocker repair selected line-64 witness package as the next evidence frontier. | A skill file cannot know that a plan surface has gone stale unless current artifacts are compared to the plan. | Plan Drift Detector and Fixable Blocker Loop. | `PlanFrontier`, `ArtifactState`, `BlockerRepairPlan`, `BlockerRepairResult`. | If a completed artifact is still listed as next frontier while a live blocker remains, the system patches the plan and continues without asking the PI to reselect the obvious safe step. |
| Sidecar-only restart boundary was too easy to miss | Trial A initially stored restart boundary in a generated sidecar; Claude noted a future agent might miss it; repair patched the original BGS memo with a visible Workbench Restart Block. | A reset memo helps only if the next agent reads it. The product must put boundaries where future work actually begins. | Embedded Handoff Block plus restart-state validation. | `HandoffRecord`, `RestartBlockInjector`, `RestartValidator`. | Opening the source memo must reveal allowed and forbidden restarts before the agent can continue. |
| Zero residual result overread risk | Residual-only run produced zero tagged residuals at a mechanical zero baseline; the post-residual gate recorded this as expected and not branch evidence. | A prompt can mention "not proof" while still letting zero residual success justify stronger runtime or branch confidence. | Evidence Strength Classifier. Parser/resid/steady/check evidence has typed claim limits. | `DiagnosticResult`, `EvidenceStrength`, `ClaimLimitRule`. | Zero residual evidence cannot prune branches, claim correctness, authorize `check`, or change runtime readiness without a new evidence contract. |
| Branch-stress probes were useful but limited | Off-baseline probes showed L64/L68/EQ8 branches are mechanically distinguishable, but not true; no steady/check/solver/simulation claim followed. | A direct agent may treat "branches differ" as "one branch wins." | Residual Signature Interpreter with scope-limited conclusions. | `ResidualSignature`, `DiagnosticScope`, `NextGateSelector`. | Branch-stress evidence may update "mechanically live" status but cannot certify branch truth or runtime readiness. |
| All eight candidates survived the first executable ladder | Parser/resid/steady/check/model diagnostics eliminated none of the eight candidates; first ladder could not pick the model. | Direct agents often convert a best-ranked survivor into "the candidate" because reviewers want a clean answer. | Candidate Family Manager and Non-Identifiability Endpoint Gate. | `CandidateFamily`, `PlanningLeader`, `FiniteFamilyEndpoint`. | If all candidates survive and source evidence remains non-identifying, the report must say finite family plus planning-leading candidate, not singleton corrected model. |
| Guard layer blocked candidate model-file confidence | CBL convention, OBC/ZLB method semantics, QE measurement, YAML-as-witness, and runtime boundary remained unresolved. | A prompt can list guard caveats, but implementation planning can still proceed as if they are details. | Guard/Precondition Ledger tied to protected transitions. | `GuardRecord`, `TransitionPreconditionMatrix`. | Model-file authoring request must fail or require explicit separate authorization if guard records remain unresolved. |
| Actual report was formally honest but unreadable | Actual reader rejected the BGS non-identifiability PDF: "no humans can understand this report"; same report was repaired around the plain conclusion first. | Local review and persona review can pass a document that a real senior reader will reject. | Target Reader Veto and Same-Artifact Human-Readable Repair. | `ReaderVeto`, `SectionPurposeRecord`, `HumanReadableFrontDoor`. | A report that opens with internal labels/candidate IDs fails even if technically honest; repair must patch the same artifact, not write another review memo. |

## Implementation Spine Implied By BGS

The BGS failure trail implies a concrete first architecture for the bad-paper lane:

1. `paper_task_contract.py`: stores the PI instruction, no-run/model-file/runtime boundaries,
   requested output class, and human-only decisions.
2. `source_fragment.py`: stores paper text, appendix, code/YAML, predecessor code, diagnostics, and
   human decisions as separate source fragments.
3. `witness_authority_graph.py`: records which claims a witness can and cannot support.
4. `ambiguity_branch.py`: turns serious ambiguity into live branches with consequences.
5. `guard_ledger.py`: carries CBL/OBC/ZLB/QE/YAML/runtime guards as transition blockers, not
   decorative caveats.
6. `candidate_family.py`: builds finite candidate families and distinguishes planning leaders from
   truth-certified singletons.
7. `evidence_strength.py`: prevents parser/residual/check/review evidence from supporting claims
   outside its scope.
8. `protected_actions.py`: blocks model-file authoring, runtime, branch collapse, review-packet
   readiness, and restart actions when state does not authorize them.
9. `handoff.py`: writes restart records where future work will actually read them.
10. `reader_front_door.py`: checks whether the report begins with a human decision and a plain
    conclusion, not machinery.

The first prototype can store these records in Markdown/JSON. The nontrivial part is not the
storage medium. The nontrivial part is that the stored records control allowed actions and survive
restart.

## Proposal Patch Requirements

The proposal body should now say, in human-readable form:

- BGS did not teach only "bad papers are ambiguous." It taught that ambiguity has types and
  authority levels.
- The product must distinguish paper intent, code witness, predecessor comparator, local diagnostic,
  runtime result, and human decision.
- The product must know when a successful diagnostic is evidence only for a narrow claim.
- The product must know when the honest output is a finite family, not a model.
- The product must make forbidden actions unavailable, not merely surrounded by caveats.
- The product must repair the same artifact when a human reader rejects it.

## Non-Claims

This matrix does not claim BGS correctness, final model recovery, singleton branch truth, product
capability, implementation readiness, executable fixture existence, funding readiness, proposal
acceptance, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy.
