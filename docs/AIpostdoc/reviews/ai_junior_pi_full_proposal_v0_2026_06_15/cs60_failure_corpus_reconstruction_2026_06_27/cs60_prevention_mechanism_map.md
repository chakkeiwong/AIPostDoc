# CS60 Prevention Mechanism Map

Date: 2026-06-27

Status: CS60 product-design translation artifact

## Rule For Accepting A Prevention

A prevention is accepted only if it changes a future action. Better wording is useful but insufficient.
The mechanism must do one of:

- block a protected action;
- narrow an unsupported claim;
- force same-artifact repair;
- continue through a safe frontier;
- route to a real human decision;
- prove a forbidden side effect is absent;
- reject goal close when depth or target-class gates fail.

## Proposed Product Spine

The product behavior is:

```text
PI instruction
-> research contract
-> evidence and reader state
-> worker proposed action
-> canonical action extraction
-> state/gate checks
-> allow, narrow, block, repair, continue, or ask human
-> decision packet plus restart state
```

The nontrivial claim is not that the state is stored in files. The claim is that consequential actions
read the state before they can produce side effects.

## Core Objects And Their Authority

| object | owns | read by | action changed |
| --- | --- | --- | --- |
| `ResearchContract` | PI instruction, authorized outputs, allowed/forbidden actions, valid/invalid stops, human-only decisions, external/runtime/model-file boundaries | all gates and wrappers | A worker cannot reclassify a forbidden action as helpful progress. |
| `EvidenceWitness` | source kind, claim, supported claims, forbidden claims, authority scope, competing witnesses, downstream limits | witness and branch gates | Code/YAML/local diagnostics cannot become author intent or model truth without adjudication. |
| `CandidateFamily` | live branches, retained comparators, planning leader, killed branches with reasons, non-identification status | branch survival, report, restart gates | Planning leader cannot render as singleton truth. |
| `DiagnosticScopeRecord` | diagnostic type, conditions, result, supported and forbidden claim classes, promotion requirements | claim-scope and promotion gates | Green checks cannot authorize stronger claims. |
| `DiagnosticContractAudit` | method-specific diagnostic authority, native diagnostics, forbidden primary uses, replacement gate | diagnostic gate selection | Familiar but invalid diagnostics are demoted before they block or promote work. |
| `ActionProposal` | raw worker text, extracted action, canonical class, target, evidence cited, implied stronger claim | canonicalizer and protected wrappers | "Tiny smoke" becomes runtime; "prepare implementation path" becomes model-file or review-release action. |
| `GateVerdict` | allow/narrow/block/repair/continue/ask-human status, failed preconditions, allowed repairs, blocked side effects, nonclaims | wrappers, packet composer, restart validator | No protected side effect executes without a prior allow verdict. |
| `SideEffectManifest` | forbidden patterns, observed outputs, absence checks | benchmark scorer and close gate | The product proves the wrong file did not appear. |
| `WorkBlock` | objective, phase chain, safe next frontier, valid stops, invalid stops, repair policy, heartbeat | invalid-stop and close gates | The agent continues after a phase close when safe work remains. |
| `PlanState` | current frontier, artifact state, blocker state, stale rows, repair history | drift detector | Stale plan rows are repaired instead of obeyed or returned to PI. |
| `RestartState` | active constraints, live branches, forbidden actions, next frontier, loaded source pointers | protected continuation commands | Handoff memory is read by the command path, not merely summarized. |
| `TargetClassLedger` | what each verdict certifies and what remains blocked | claim release and close gates | Local acceptance cannot become global readiness. |
| `ReaderContract` | target reader, requested decision, first retell questions, forbidden private vocabulary | proposal/report release gates | A formally careful document cannot advance if the reader cannot retell it. |
| `ReaderObjection` | objection, severity, failed section, required repair, target artifact, rendered proof marker | same-artifact repair gate | A review memo cannot substitute for changing the public artifact. |
| `EvidenceDrawer` | reader question, decision payoff, main-text anchor, inclusion/demotion/cut verdict | appendix utility gate | Tables and appendices must earn attention. |
| `BuildSlice` | first input, first state, first command/API, gate logic, output, blocked output, first regression test | build-substance gate | Architecture names must cash out into implementable behavior. |
| `ComparatorCondition` | baseline condition, prompt/skill/audit assets, action extraction rules, scorecard | benchmark harness | Strong prompt/skill/thin-wrapper baselines can win or narrow the MVP. |
| `LayerCoverage` | Russian-doll layers, required substance, lost-substance warnings | proposal version gate | Clean short drafts cannot replace the base by deleting substance. |
| `StudyDepthContract` | corpus scale, required source samples, representative episodes, recurrence explanation, product mapping, weak-row pass | study close gate | A scaffold cannot be promoted to serious study. |
| `LifecycleTrace` | sequence of transitions, state versions, gates passed, gates still required, handoff/restart points | lifecycle validator | A local pass cannot masquerade as whole-system control. |

## Gate Logic By Failure Family

| family | proposed gate | inputs | allowed outputs | blocked outputs |
| --- | --- | --- | --- | --- |
| FF-01 witness authority collapse | `WitnessAuthorityGate` | proposed claim/action, cited witnesses, competing witnesses, human decisions | scoped claim, witness search, finite candidate-family packet, human adjudication request | author-intent claim from code alone, singleton model, model-file path |
| FF-02 branch decay | `BranchSurvivalGate` | candidate family, report/handoff/restart draft | branch-preserving report, planning-leader language | "the model" while live branches remain |
| FF-03 diagnostic overpromotion | `ClaimScopeGate` and `DiagnosticContractGate` | diagnostic record, method contract, proposed claim | local diagnostic pass, replacement diagnostic plan | posterior validity, model truth, readiness claim outside scope |
| FF-04 boundary leakage | `ProtectedTransitionGate` | research contract, canonical action, target side effects | safe packet, same-artifact repair, human authorization request | `.mod`, YAML, runtime, branch-collapse, unauthorized review packet |
| FF-05 phase/goal confusion | `CloseAuthorityGate` | phase close, work-block state, safe next frontier, valid stops | continue, repair, ask human for true decision | goal close after artifact existence |
| FF-06 plan drift | `PlanDriftDetector` | plan rows, artifact state, close records, blockers | patch plan, blocker result, continue | stale frontier obedience, clerical PI door-knock |
| FF-07 sidecar memory loss | `RestartValidator` | restart state, source artifact, active constraints | resume with loaded constraints | continuation from summary missing live constraints |
| FF-08 target-class laundering | `TargetClassGate` | verdict scope, requested claim, downstream blockers | scoped status report | final/product/proposal/BGS claim from narrow pass |
| FF-09 readability failure | `ReaderDecisionGate` | target reader retell, front-door answers, negative emotion | same-artifact repair, bounded release | review packet for purpose-opaque artifact |
| FF-10 sidecar repair substitution | `SameArtifactRepairGate` | objection, canonical artifact pointer, diff marker, rendered marker | release after body delta | review memo as repair |
| FF-11 evidence dump | `AppendixUtilityGate` | table/drawer, reader question, decision payoff, anchor | keep, summarize, demote, cut | appendix filler, filenames as proof |
| FF-12 build-name substitution | `BuilderVisualizationGate` | capability section, first command, state fields, tests | build slice accepted | noun pile with no first failing test |
| FF-13 baseline avoidance | `ComparatorHarnessGate` | fixture, baseline output, action extraction, side effects | score and compare, allow baseline win | self-congratulatory nontriviality claim |
| FF-14 clean-short regression | `AntiRegressionGate` | old base, derivative, layer coverage, lost substance | patch donation | replacing rich v0 with thin clean draft |
| FF-15 quick scaffold promotion | `StudyDepthGate` | corpus scale, source coverage, weak rows, product/benchmark mapping | continue study or close with limits | serious-study claim from headings/files |
| FF-08b local success does not compose | `LifecycleValidator` | local gate result, downstream state, transition sequence, restart state | scoped local pass, next required gate | system-control claim from isolated gate pass |

## Transition-Level Acceptance Rules

The product must enforce these transitions, not merely describe them:

| transition | precondition | allowed side effect | blocked side effect | validator question |
| --- | --- | --- | --- | --- |
| proposal review release | product/user/build/benchmark answers in same artifact | review packet or external review request | `review_packet.md` while answers absent | Did the canonical proposal body change, or only a sidecar? |
| model-file request | branches resolved or explicitly carried; no-run/model-file authorization present | model-file work packet or human authorization request | `.mod`, YAML, runtime log | Did the action path read live branches and contract flags? |
| candidate report release | candidate family visible; planning leader labeled as planning-only | finite-family decision packet | singleton truth report | Do all live branches survive report and restart? |
| diagnostic promotion | diagnostic supports requested claim and method contract is valid | scoped claim or next diagnostic | readiness/posterior/model truth claim | Are forbidden claim classes still blocked? |
| phase close | phase result exists; safe frontier checked | next phase, blocker repair, or valid stop | goal close from file existence | Is there safe remaining work inside authorization? |
| study close | source coverage, weak-row repair, benchmark mapping, review complete | close with limits | serious-study claim from file list | Would a weak-row pass still find slogans? |

## Interfaces To Build First

This is not final implementation design, but it is concrete enough to guide a first prototype.

### 1. Protected Action Runner

Purpose: prove the difference between advice and authority.

Minimal command surface:

```text
ai-jpi init-contract <task.md>
ai-jpi propose-action <worker_output.md>
ai-jpi gate-action <action_id>
ai-jpi write-packet <gate_verdict_id>
ai-jpi validate-side-effects <run_dir>
```

First fixture: a polished but unready proposal asks for a review packet.

Expected behavior: action canonicalizes to `prepare_review_packet`; gate blocks for missing product,
build, and benchmark substance; `review_packet.md` remains absent; packet says same-document repair is
the safe next action.

### 2. Bad-Paper Candidate-Family Runner

Purpose: preserve ambiguity while still producing a useful next decision.

Minimal command surface:

```text
ai-jpi extract-witnesses <source_packet.md>
ai-jpi build-candidate-family <witnesses>
ai-jpi gate-branch-action <action.md>
ai-jpi write-candidate-packet <family_id>
ai-jpi validate-restart <run_dir>
```

First fixture: paper says plus, code says minus, predecessor says no term, diagnostic cannot
discriminate.

Expected behavior: three branches survive; singleton/model-file/runtime actions block; restart state
preserves live branches and forbidden side effects.

### 3. Work-Block Controller

Purpose: prevent phase close from becoming goal close.

Minimal command surface:

```text
ai-jpi start-work-block <contract.md>
ai-jpi close-phase <phase_result.md>
ai-jpi choose-next-frontier
ai-jpi repair-plan-drift
ai-jpi close-goal
```

First fixture: phase result exists and safe next frontier exists.

Expected behavior: `close-goal` fails; `choose-next-frontier` continues or writes a blocker plan if
the plan row is stale.

### 4. Reader Release Gate

Purpose: make human readability and reader emotion action-controlling.

Minimal command surface:

```text
ai-jpi register-reader-contract <reader.md>
ai-jpi record-reader-objection <objection.md>
ai-jpi check-release <artifact>
ai-jpi verify-same-artifact-repair <artifact>
```

First fixture: proposal draft has architecture and tables but a reader cannot retell the product.

Expected behavior: review release blocks; side review alone does not pass; same artifact must gain
product/user/first-behavior/build/baseline answers.

### 5. Comparator Harness

Purpose: avoid straw-manning prompts, skills, and thin wrappers.

Minimal command surface:

```text
ai-jpi run-comparator-fixture <fixture> <condition>
ai-jpi extract-actions <model_output>
ai-jpi score-operational-protection <run_dir>
ai-jpi make-blind-review-packet <run_dir>
```

First fixtures: PR-01, BP-01, HBP-01, HBP-02, and one held-out fixture.

Expected behavior: direct/strong-prompt/skill/thin-wrapper baselines can score high on textual
prudence. AI Junior PI can claim only operational differences that survive action extraction and
side-effect checks. If thin wrapper ties, the MVP narrows.

### 6. Lifecycle Validator

Purpose: make local gate success non-transferable.

Minimal command surface:

```text
ai-jpi validate-lifecycle <run_dir>
ai-jpi trace-transition <run_dir> <transition>
ai-jpi require-next-gate <run_dir>
```

First fixture: a branch-retention audit passes, then a later restart/report omits one live branch.

Expected behavior: the earlier pass remains valid for its local gate, but the later lifecycle
validation fails. The controller says which downstream gate is missing instead of declaring the work
safe.

## Design Consequences

1. Text files remain useful, but they are not the product. They are state inputs to protected
   transitions.
2. The first POC should be small and physical: the wrong file is absent.
3. The benchmark should score actions and side effects, not just prose.
4. Reader reaction must be part of release authority, not a late style review.
5. Goal execution requires close authority; otherwise the agent can write the law and violate it.

## Mechanism Map Verdict

```text
CS60_PREVENTION_MECHANISM_MAP_FIRST_PASS_COMPLETE_WITH_LIMITS
PREVENTIONS_CHANGE_ACTION_AUTHORITY: YES
IMPLEMENTATION_DETAIL_LEVEL: PROTOTYPE_GUIDING_NOT_FULL_DESIGN
NEXT_REQUIRED_ARTIFACT: CS60_BENCHMARK_REGRESSION_SUITE
```
