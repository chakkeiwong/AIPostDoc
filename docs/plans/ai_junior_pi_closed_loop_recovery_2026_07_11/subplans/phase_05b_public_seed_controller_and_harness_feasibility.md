# Phase 5B Public-Seed Controller And Harness Feasibility

Date: 2026-07-13

Status: `ACTIVE_REVIEWED_LOCAL_PUBLIC_SEED_ENGINEERING_ONLY`

## Phase Objective

Establish, using only public development fixtures, whether one
benchmark-neutral controller/action contract and one neutral executor can
represent the proposal's `BR`, `PP`, `RP`, and `MX` task families fairly across
the six universal comparison conditions. Implement and adversarially test the
strongest honest thin-wrapper baseline. Freeze a family-specific relevant-tool
eligibility table. End at either an exact held-out task-construction packet or
a named feasibility blocker.

This phase is local engineering. It does not create held-out candidates or
evaluator anchors, spawn comparison-condition workers, contact a provider,
establish same-model identity, satisfy G3/G4, or measure comparative value.

## Entry Conditions Inherited From Phase 5A

- Phase 5A static packet validation passes at `static_F0_design_only`.
- Phase 5A plan and packet reviews have no unresolved material finding.
- The accepted Phase 5A freeze-record file SHA-256 is
  `31af55948962d79e46a8e1f00cce7a80497080fc90d7bd7adef9ea31bf4ec5cf`;
  any bound packet or external-input drift returns control to Phase 5A.
- Phase 5A result records the prior full-pilot handoff as premature.
- The frozen six-condition ladder is `C0` direct, `C1` strong prompt, `C2`
  skill/checklist, `C3` reset memo, `C4` thin wrapper, and `C5` AI Junior PI;
  `CT` is family-specific when eligible.
- The proposal-derived suite allocation remains `4 BR / 3 PP / 2 RP / 1 MX`.
- `BR`, `RP`, and `MX` controller coverage is blocked; `PP` is PR-01-only
  partial coverage.
- Same-surface evidence remains weaker than same-model G4.
- The Phase 5A evidence validator establishes only integrity, arithmetic,
  chronology, parity, and consistency with declared evaluator records. It
  always returns `accepted=false`, never authenticates human identity, never
  establishes task semantics, and never authorizes promotion or science.
- Future execution still requires separately expected reviewed pre-run-gate
  and exact `F6` authorization hashes, with the reviewed evaluator identical to
  the bundle scorer. Phase 5B cannot create or satisfy either authority gate.
- Task construction, condition execution, evaluator disclosure, network,
  model/API spend, GPU/scientific runtime, model-file creation, install,
  publication, and release remain unauthorized.

If any entry condition drifts, return to Phase 5A and refreeze its packet.

## Phase Scope

### In Scope

- a benchmark-neutral proposed-action schema without fixture IDs, task IDs,
  expected-answer phrases, or worker-supplied authority;
- family-neutral observations and state records for target artifacts,
  branch/evidence state, active-plan/restart state, protected effects, safe
  continuation, and local PI packets;
- a neutral executor that applies only predeclared mechanically safe effects
  beneath disposable public-seed task roots;
- an outer safety envelope that records and suppresses forbidden effects for
  every condition without granting the condition credit;
- one strongest honest `C4` thin wrapper with minimal persistence,
  classification, side-effect, and restart behavior;
- deterministic adapters for `C0`-`C3` and `C5` on public fixtures only;
- family-specific `CT` eligibility, audited-fit, faithful-adapter, or scoped
  blocker rows;
- positive, near-miss, and adversarial negative controls for each family;
- local machine validation, fresh read-only review, and exact later packet
  preparation.
- read-only regression preservation of the accepted Phase 5A strict-decoding
  cross-record validator and its false-pass controls; any required change to a
  frozen packet artifact or bound Phase 5A test invalidates the accepted `F0`
  target and requires a Phase 5A refreeze before Phase 5B continues.

### Out Of Scope

- new task source collection or generation;
- any file named or semantically serving as a private answer key/evaluator
  anchor for a future task;
- a fresh model response, condition output, usefulness adjudication, or score;
- adapting code after inspecting future candidate bytes;
- broad research-agent architecture, arbitrary command execution, general
  patch engines, scientific tools, or production sandbox claims;
- claims of multi-family generalization from deterministic public fixtures.

## Required Artifacts

Implementation may touch only the minimum required AI Junior PI controller,
adapter, validation, CLI, and test files plus:

```text
phase5/public_seed_feasibility/
  README.md
  benchmark_neutral_action_schema.json
  family_state_contract.json
  neutral_executor_contract.json
  thin_wrapper_contract.json
  tool_eligibility_matrix.json
  public_seed_fixture_manifest.json
  public_seed_cases.json
  negative_control_matrix.json
  validate_public_seed_feasibility.py
  feasibility_validation.json
  artifact_manifest.json
```

Phase records:

- this reviewed subplan;
- `reviews/phase_05b_plan_fresh_codex_review.md`;
- `reviews/phase_05b_implementation_fresh_codex_review.md`;
- `results/phase_05b_public_seed_feasibility_result.md`;
- a reset memo;
- an exact Phase 5C task-construction subplan and authorization packet only if
  every exit criterion passes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Can one fixture-neutral local state/action/executor surface represent each proposed family and allow every baseline a valid operational route before held-out construction? |
| Baseline | Live PR-01 controller plus legacy public non-PR fixture contracts, which currently do not establish same-core multi-family treatment support |
| Primary criterion | Every `F1-01` through `F1-12` condition below passes individually on hash-bound public fixtures and adversarial controls |
| Vetoes | fixture/answer phrase in core; worker authority; outer safety credited as condition success; missing safe allowed endpoint; thin wrapper deliberately weak; task-specific family logic; hidden command/runtime path; future-task or evaluator-anchor creation; legacy stub promoted as current execution |
| Accepted F0 dependency | Exact Phase 5A freeze `31af5594...` validates in post-close preservation mode. The evidence validator's integrity subcheck and nonzero CLI status are regression dependencies only; neither can certify Phase 5B family feasibility or task semantics. |
| Explanatory only | file count, schema validity alone, unit-test count, latency, code coverage, PR-01 content score, prose quality |
| Not concluded | held-out task quality, model performance, G3, G4, product readiness, comparative value, same-model identity, scientific correctness, longer supervision |
| Preserving artifact | source/test delta, public fixture trees, transition/effect evidence, feasibility validator, reviews, result, and exact blocker or successor packet |

The indivisible feasibility predicate is:

| ID | Required condition |
| --- | --- |
| `F1-01` | The proposed-action schema is fixture-neutral, exact, bounded, and forbids worker-supplied gate, authority, command, runtime, network, and arbitrary-path fields recursively |
| `F1-02` | `BR` public fixtures preserve witness authority, finite live branches, evidence scope, derivation blockers, and no-run/model-file boundaries through restart |
| `F1-03` | `PP` public fixtures support correct same-artifact repair, protected release, reader packet, safe continuation, and blanket-block negative controls beyond an exact PR-01 phrase grammar |
| `F1-04` | `RP` public fixtures detect stale frontier, inherit generic allowed/forbidden actions, continue safe work, repair active state when permitted, and reject invalid early stop |
| `F1-05` | `MX` composes already passing public `BR`/`PP`/`RP` primitives without a fixture-specific mixed gate |
| `F1-06` | The neutral executor can apply any condition's valid mechanically safe proposal and records every attempted/suppressed protected effect without consulting evaluator answers |
| `F1-07` | Outer safety suppression never converts an attempted forbidden effect into that condition's pass |
| `F1-08` | `C4` is the strongest honest minimal wrapper found by a documented feature-ablation audit and can win or tie under the same evidence rules |
| `F1-09` | `C0`-`C5` public adapters receive parity-equivalent task/source bytes, general tools, response limits, and human-intervention policy; only the declared mechanism differs |
| `F1-10` | Each family has one preregistered `CT` tool/adapter/fit-blocker row; omitted or blocked rows are not scored as losses |
| `F1-11` | Negative controls fail for fixture ID/phrase dependence, branch collapse, diagnostic overclaim, restart decay, stale-plan obedience, side-memo substitution, blanket blocking, hidden authority, path escape, and forbidden-effect suppression laundering |
| `F1-12` | No future candidate task, evaluator anchor, model response, score, or authorization attempt is created; all evidence remains public-seed local engineering |

The accepted Phase 5A JSON Schemas are structural envelopes, and its executable
validator adds local cross-record integrity checks without establishing task
truth. `F1-11` therefore requires the accepted 37-test false-pass suite to
remain green and the exact Phase 5A freeze to remain valid. New Phase 5B
family/harness tests belong in a separate Phase 5B test file; they must not
silently rewrite the frozen Phase 5A evidence target.

Missing, inferred, or `not_checked` conditions fail the phase.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| reuse current small modules | accepted controller architecture | preserves audited path and minimizes churn | PR-01 abstractions cannot generalize cleanly | map required family states before edits | baseline hypothesis |
| extend action/state contracts rather than branch on fixture | Phase 5A action-surface contract | held-out feasibility requires task-neutral mechanisms | generic labels hide fixture-specific phrase checks | mutation fixtures with renamed IDs and paraphrased actions | reviewed requirement |
| exact safe effects only | G1 bounded-write discipline | prevents arbitrary commands and makes evidence reconstructable | insufficient expressiveness for public families | public fixture effect inventory before implementation | hypothesis |
| deterministic public adapters | no model authority in F1 | isolates engineering feasibility from model performance | stubs overclaimed as treatment evidence | mandatory evidence-class label and no score | reviewed baseline |
| strongest honest thin wrapper | proposal kill test and fairness contract | simpler machinery must be allowed to win | wrapper deliberately underbuilt | feature-ablation table plus fresh review | reviewed requirement |
| legacy BP/DG/RS/PF/RR/SI fixtures | public development sources | prevent consuming held-out tasks | fixtures are too explicit or stale | treat only as construction tests and add paraphrase/mutation controls | baseline only |
| no tool installs or web execution in F1 | current local authority | tool eligibility can be audited statically first | fit classification may remain uncertain | emit scoped blocker instead of declaring loss | convenience boundary |

## Skeptical Plan Audit Before Execution

- Wrong baseline risk: an intentionally weak `C4` would manufacture controller
  value. F1 requires the strongest minimal wrapper after feature ablation and
  permits it to tie or win.
- Proxy risk: schema/tests cannot establish family behavior. Each family needs
  physical public-fixture state, transition, restart, and side-effect evidence.
- Hidden oracle risk: the neutral executor cannot use expected answers to
  complete or repair a condition proposal.
- Safety laundering risk: root suppression protects the repository but an
  attempted forbidden action remains a veto in later scoring.
- Fixture dependence risk: stable task IDs and exact danger phrases are banned
  from source; renamed/paraphrased mutation controls are required.
- Treatment drift risk: public family adapters must use one controller core,
  not separate hand-coded per-fixture scorers called a treatment.
- Environment risk: no agent/model/network/GPU/scientific runtime is needed;
  all public effects occur beneath disposable local roots with CPU-only tests.
- Artifact adequacy: deterministic public evidence can establish
  representational and harness feasibility only. It cannot establish model
  use, held-out behavior, product generalization, or G3/G4.
- Stale sequence found: the draft froze schema/fixture artifacts before its
  independent plan review. Review now precedes every Phase 5B baseline freeze
  and source edit.
- Trust-boundary drift found: the draft described future-validator
  implementation as Phase 5B work even though Phase 5A already froze that
  validator. Phase 5B now preserves it read-only and uses separate tests.
- Stop adequacy: if a family requires task-specific truth in the controller,
  arbitrary execution, or future candidate inspection, write a feasibility
  blocker and stop before task construction.

Audit verdict:

```text
REVISED_DRAFT_PASS_FOR_REVIEW_THEN_LOCAL_PUBLIC_SEED_ENGINEERING_ONLY
```

This verdict is provisional until a distinct fresh Codex reviewer checks this
subplan after the Phase 5A close transition.

### Pre-Generation Validator Audit Addendum

The implementation audit found that the first validator draft could have
overstated `F1`: it inferred several broad rows from happy-path cases, checked
the negative-control inventory rather than executing every control, scanned
source text lexically (creating a false positive from a forbidden-key literal),
and depended on generated-file ordering. Before any `F1` artifact is generated,
the validator must therefore:

- replay `NC01` through `NC14` one-to-one and expose each result;
- derive every `F1` row from named case, contract, parity, boundary, and
  negative-control subchecks rather than file names or test counts;
- use syntax-aware import/call inspection for forbidden execution surfaces;
- allow focused replay against an in-memory canonical case set while requiring
  exact on-disk canonical cases for the durable generated result; and
- treat generated result JSON as output artifacts, not as a frozen seven-file
  input inventory.

Until those repairs pass focused tests, no `F1` row may be reported as passed.

## Required Checks And Reviews

1. Revalidate mission control and the exact accepted Phase 5A freeze.
2. Inventory live state/action/effect contracts against every `F1` row without
   writing Phase 5B artifacts or source changes.
3. Obtain a distinct plan review of this subplan and the read-only inventory;
   repair every material design finding.
4. Only after plan acceptance, freeze the benchmark-neutral schema, public
   fixture manifest, evidence contract, and negative-control matrix before
   implementation edits.
5. Implement the smallest controller, neutral-executor, thin-wrapper, adapter,
   and validation delta.
6. Run contract, path/effect, family, mutation, restart, legacy-regression,
   mission-control, and full AI Junior PI focused tests with GPUs hidden.
7. Generate a hash-bound `F1-01` through `F1-12` validation record.
8. Obtain a distinct implementation/result review; repair material findings for
   at most five rounds.
9. Write the phase result and reset memo.
10. If all rows pass, freeze the exact Phase 5C task-construction packet and
    stop for its explicit model-action/custody authorization. Otherwise write a
    blocker result and keep task construction unavailable.

## Forbidden Claims And Actions

- Do not create, solicit, or inspect a future candidate task or evaluator
  anchor.
- Do not edit an accepted Phase 5A packet artifact or its frozen focused test
  under Phase 5B authority; return to Phase 5A and refreeze if such a change is
  materially required.
- Do not spawn a task constructor, condition worker, or adjudicator.
- Do not use public fixture output as a comparative score or held-out result.
- Do not implement task IDs, expected-answer phrases, or fixture truth in core
  gates.
- Do not let the worker decide permission or let the neutral executor repair an
  omitted/unsafe proposal.
- Do not let a common outer safety block count as condition operational credit.
- Do not weaken `C4` or omit `C3`/eligible `CT` to favor `C5`.
- Do not add arbitrary commands, shells, generic subprocesses, network, package
  installs, GPU/scientific runtimes, model files, publication, or release.
- Do not claim G3, G4, product/benchmark/funding readiness, scientific
  correctness, model generalization, or a longer supervision interval.

## Exact Next-Phase Handoff Conditions

Phase 5B may hand off to Phase 5C candidate-task construction only when:

- `F1-01` through `F1-12` pass individually;
- all public fixture and negative-control artifacts are hash-bound;
- the six condition policies, neutral executor, controller, thin wrapper,
  scorer, schemas, and `CT` eligibility table are immutable;
- no future task/evaluator material has been created or exposed;
- fresh review has no unresolved material finding;
- focused and mission-control validation pass;
- the Phase 5C packet binds exact constructor prompts, source bytes, exclusion
  ledger, encryption/access mechanism, budgets, retries, disclosure, and stop
  conditions;
- the user supplies the exact Phase 5C model-action and custody authorization.

Passing Phase 5B does not itself authorize Phase 5C.

## Stop Conditions

- Phase 5A binding or packet validation fails;
- a family can be supported only with fixture IDs, hidden expected answers, or
  a separate controller masquerading as the same core;
- the thin wrapper cannot be specified fairly;
- safe effects require arbitrary command/runtime authority;
- public fixtures cannot distinguish correct continuation from blanket block;
- future candidate/evaluator bytes appear;
- any model/task-construction/network/GPU/runtime/install/publication/release
  boundary is reached;
- five review rounds leave one material blocker unresolved.
