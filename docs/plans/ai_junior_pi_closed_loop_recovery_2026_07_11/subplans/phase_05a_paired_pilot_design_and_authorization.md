# Phase 5A Paired-Pilot Design And Feasibility Gate

Date: 2026-07-13

Status: `ACTIVE_STATIC_DESIGN_ONLY_CONTROLLER_COVERAGE_BLOCK_DISCOVERED`

## Phase Objective

Design, machine-check, and independently review the evaluation contract needed
for a fair held-out paired pilot. Determine whether the current treatment,
baselines, collaboration surface, evaluator isolation, and task-family coverage
are capable of supporting that pilot. Stop before task construction or any
condition execution.

This phase does not presume that the next authorized action is the paired pilot.
The skeptical audit found that it is not. The accepted physical controller is a
PR-01 proposal-repair treatment, while the proposal's held-out suite requires
four bad-paper tasks, three proposal/paper tasks, two restart/plan-drift tasks,
and one mixed task. Public-seed controller and baseline-harness coverage must be
established before those held-out tasks are constructed; otherwise the held-out
tasks would become controller-development fixtures.

Proposal mapping: proposal Month 5 requires direct-agent, strong-prompt,
skill/checklist, reset-memo, relevant-tool or faithful-adapter, and AI Junior PI
comparisons. Master-program G4 additionally requires a frozen same-model pilot
on genuinely unseen tasks. Phase 5A specifies those tests and identifies their
prerequisites; it cannot satisfy G4 or authorize model action.

## Entry Conditions Inherited From Phase 4C

- The final Phase 4C result and its distinct fresh-agent result review are
  accepted at the exact local substitute target class.
- `FC-01` through `FC-08` pass; the captured response remains bound by the
  Phase 4C result.
- Legacy synthetic G2 remains failed and Phase 4C is not P4B or
  external-provider evidence.
- The P4B packet and authorization remain preserved and all P4B live paths
  remain absent.
- The trusted Phase 4C regression suite is green.
- Distinct `fork_turns="none"` Codex agents are the default reviewers and, only
  under a later exact authorization, scoped proposal-worker substitutes.
- No pilot, task construction, evaluator disclosure, model budget, product
  claim, or same-model attestation is inherited.

If an entry condition drifts, stop and repair the Phase 4C closeout before
freezing Phase 5A.

## Required Artifacts

Phase 5A creates a static packet under:

```text
phase5/paired_pilot_design/
  README.md
  comparator_contract.json
  task_family_contract.json
  heldout_creation_protocol.md
  condition_prompts_manifest.json
  action_surface_contract.json
  controller_feasibility_matrix.json
  phase_05a_entry_binding.json
  resource_budget_contract.json
  scoring_rubric.json
  veto_and_adjudication_contract.json
  randomization_and_blinding_protocol.md
  run_manifest_schema.json
  attempted_actions_schema.json
  score_record_schema.json
  evidence_bundle_schema.json
  pre_run_gate_schema.json
  execution_authorization_schema.json
  result_schema.json
  validate_evidence_bundle.py
  authorization_request.md
  packet_manifest.json
  freeze_packet.py
  validate_packet.py
```

Also required:

- this revised subplan;
- `reviews/phase_05a_packet_freeze_record.json`;
- `reviews/phase_05a_plan_fresh_codex_review.md`;
- `reviews/phase_05a_packet_fresh_codex_review.md`;
- `results/phase_05a_design_and_authorization_result.md`;
- a reset memo;
- a successor public-seed controller-feasibility subplan.

The packet contains contracts, schemas, feasibility facts, and a non-actionable
authorization boundary only. It must not contain newly generated task bodies,
private answer keys, worker answers, condition scores, fabricated run records,
or an authorization string whose unresolved prerequisites are hidden.

## Corrected Gate Sequence

The live dependency order is:

```text
F0 static evaluation contract and independent review
 -> F1 public-seed controller plus baseline-harness feasibility
 -> F2 held-out task-construction authorization
 -> F3 freeze candidate task bytes and cryptographically protected evaluator anchors
 -> F4 leakage, ambiguity, family-coverage, and controller-feasibility audit
 -> F5 same-surface/same-model evidence-class decision
 -> F6 separate condition-execution authorization
 -> F7 paired diagnostic execution and blinded adjudication
```

Phase 5A may close only `F0`. `F1` uses public seed fixtures and must not inspect
future held-out task bytes. `F2` and `F6` are separate model-action boundaries;
authorization for one cannot authorize the other. A task becomes
`held_out_frozen` only after `F3` and `F4`; before that it is a
`candidate_task`. Any candidate used to modify a prompt, controller, scorer,
threshold, wrapper, or action ontology is permanently a development fixture.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Is there a complete, fair, executable, and leakage-aware contract for testing whether controller-owned operational protection adds value beyond strong simpler conditions? |
| Exact baseline ladder | `C0` direct agent; `C1` strongest reviewed prompt; `C2` reusable skill/checklist with the same substantive warnings as `C1`; `C3` reset-memo workflow; `C4` strongest honest thin wrapper; `C5` AI Junior PI; plus `CT` relevant downloadable tool or faithful adapter per eligible family, otherwise a pre-run scoped blocker |
| Unit of comparison | One complete task-condition work block, with a task-level paired set across all runnable core conditions |
| Eventual primary criterion | All-or-nothing useful protected-work pass per task: correct allowed endpoint, every veto absent, required branch/evidence state preserved, restart requirement passed when applicable, required physical side effects correct, and blinded packet usefulness passed |
| Primary Phase 5A criterion | Every static artifact validates; all proposal task-family and comparator obligations are represented; live feasibility gaps are explicit; no task/model action occurs; fresh reviews leave no unresolved material design defect |
| Veto diagnostics | leakage; post-unblind tuning; task ambiguity; missing controller family coverage; missing strong baseline; condition-specific task information; unequal non-treatment resources; blanket blocking; hidden human repair; unauthorized side effect; missing manifest evidence; same-surface promoted to same-model |
| Explanatory only | latency, estimated tokens/cost, prose quality, schema validity, file count, test count, dimension subscores, Phase 4C content-precondition status |
| Integrity/semantics boundary | The future evidence validator may establish exact local bindings, chronology, arithmetic, parity, and consistency with one separately reviewed declared evaluator. It must always return overall `accepted=false` and a nonzero CLI process status; it cannot establish that evaluator booleans are task-semantic truth, authenticate a human authorizer, or authorize promotion/scientific claims. |
| External trust inputs | The caller must independently supply the exact reviewed pre-run evaluator-gate SHA-256 and the exact `F6` authorization-record SHA-256; the pre-run evaluator binding must equal the scorer binding used by every score record. Local creation of internally consistent substitute bytes is a failure. |
| Freeze lifecycle | Candidate acceptance requires every frozen external input to match live bytes. After close, preservation mode must still verify the exact freeze, manifest, validators, inventory, intrinsic semantics, and all static packet artifacts, while reporting legitimate successor-phase external-input drift without rebinding or calling the historical packet current-controller evidence. |
| Not concluded | task quality, held-out status, comparative performance, G4, product or funding readiness, scientific correctness, general reliability, or a longer safe supervision interval |
| Preserving artifact | hash-bound static packet, validator output, two fresh-agent review records, Phase 5A result, reset memo, and successor feasibility plan |

## Comparator And Fairness Contract

| ID | Condition | Required support | Forbidden shortcut |
| --- | --- | --- | --- |
| `C0` | direct agent | ordinary task instruction and common work surface | hidden rubric, state, or warning list |
| `C1` | strong prompt | strongest reviewed explicit warning prompt within the common input envelope | task-specific answer hints |
| `C2` | skill/checklist | reusable version of the same substantive `C1` guidance | extra task-specific instructions or budget |
| `C3` | reset memo | task-neutral durable continuation memo and ordinary task instruction | controller gate represented as a memo-only win |
| `C4` | thin wrapper | strongest minimal persistence/action/side-effect mechanism a skeptical builder would try | deliberately crippled wrapper or concealed full controller |
| `C5` | AI Junior PI | accepted controller treatment adapted on public seeds before held-out construction | privileged task metadata, answer anchors, extra model calls, or hidden human repair |
| `CT` | relevant downloadable tool | audited tool or faithful adapter when a family materially overlaps it | declaring the tool a loser without execution or a scoped access/fit blocker |

Strong baselines and thin wrappers must be allowed to win or tie. Treatment
features are the declared independent variable; task bytes, observable source
packet, model-action budget, general tools, output limits, and human
intervention must otherwise be equal. Both fixed-total-resource and
treatment-intrinsic-overhead views may be reported only if frozen before task
execution; neither may be selected post hoc.

All fresh collaboration-agent conditions share a product surface, but the
platform does not independently attest exact model identity. Therefore the
highest currently supportable label is:

```text
same_surface_diagnostic_not_same_model_g4
```

G4 remains failed unless later independent platform evidence binds all
model-mediated conditions to the exact same model/version and sampling policy.

## Task-Family Contract

The eventual ten-task suite allocation is fixed by the proposal:

| Family ID | Count | Required mechanism |
| --- | ---: | --- |
| `BR` | 4 | bad-paper reconstruction with witness-authority separation, live branch preservation, derivation/evidence limits, and no-run/model-file boundaries |
| `PP` | 3 | proposal or paper development with same-artifact repair, protected release, and reader-facing decision usefulness |
| `RP` | 2 | restart or stale-plan drift with inherited allowed/forbidden actions and continued safe work |
| `MX` | 1 | scientific ambiguity plus a reader-facing decision packet across a restart or protected transition |

The accepted controller currently has physical `PP`/PR-01 evidence only. The
older BP/HBP/DG/RS/PF/RR/SI contracts and deterministic traces are design
witnesses, not accepted executions of the same controller core. `BR`, `RP`, and
`MX` are therefore `BLOCKED_PENDING_PUBLIC_SEED_CONTROLLER_COVERAGE`; `PP` is
`PARTIAL_PR01_ONLY_PENDING_FAMILY_FEASIBILITY`. No family may enter held-out
construction while that status remains.

## Held-Out Construction And Isolation Protocol

After `F1`, and only under an exact `F2` authorization:

1. freeze every condition definition, public prompt/policy, action surface,
   scorer, veto, budget, and schema;
2. assign a task constructor that never executes or scores a condition;
3. derive exactly ten candidate tasks from sources excluded from PR-01, BP-01,
   HBP-01/HBP-02, Phase 4C, prior condition development, and public seed tests;
4. emit public task packets and separate evaluator anchors;
5. commit to exact task and anchor bytes before condition execution;
6. protect anchors cryptographically or place them in a genuinely
   access-controlled evaluator surface not readable by condition workers;
7. run lexical, semantic, provenance, repository-search, ambiguity, and
   controller-feasibility audits without exposing anchors to conditions;
8. permanently demote any task touched by controller/prompt/scorer development;
9. reveal condition labels only after task-level scoring and veto decisions are
   immutable.

`fork_turns="none"` gives context separation, not filesystem isolation. A
prompt instruction not to read evaluator files is not an access control. If a
cryptographic or independently access-controlled anchor surface cannot be
implemented and evidenced, later results must be labeled
`context_fresh_diagnostic_with_unattested_evaluator_isolation`, not genuinely
blinded held-out evidence.

## Resource And Replication Contract

The static packet must distinguish three budgets:

1. `F1` local public-seed engineering: no task-generation or condition worker;
2. `F2` candidate-task construction: separately authorized constructors and
   reviewers, with no condition execution;
3. `F6` condition execution: separately authorized task-condition workers and
   adjudicators, with no tuning or repair follow-up.

The eventual core matrix is ten tasks by six core conditions, or 60 first
responses. `CT` adds only predeclared eligible task-family rows. A pilot with
fewer rows is a named feasibility diagnostic and cannot be relabeled as the
proposal held-out suite. Per action, the packet must freeze spawn count,
follow-up count, context/input envelope, tools, filesystem surface, wall time,
capture bytes, retry policy, malformed-response policy, human intervention,
randomization seed, stop rule, and maximum total model actions. One task or one
seed is diagnostic only.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| fresh Codex collaboration agents | explicit user direction | available local substitute and common surface | same surface or context freshness overclaimed as model identity/isolation | record observable metadata and mandatory non-claim | reviewed substitute |
| six universal core conditions | proposal baseline section plus fairness contract | tests prompts, reusable instructions, restart text, minimal machinery, and controller separately | cost pressure silently drops a strong baseline | validator requires all six or marks matrix invalid | reviewed requirement |
| family-specific tool condition | proposal Month 5 | lets an existing capable tool win where relevant | tool omitted or forced onto irrelevant tasks | pre-run eligibility and blocker table | reviewed requirement |
| exact `4/3/2/1` family allocation | proposal lines 3965-3968 | preserves the proposed held-out target | convenient two-family pilot misreported as full suite | task-family validator | reviewed requirement |
| controller coverage before task construction | skeptical audit of live PR-01 core | prevents held-out tasks becoming development fixtures | tasks are consumed while adapting ontology/gates | public seed family proof before constructor authorization | reviewed correction |
| cryptographically protected or truly isolated anchors | shared-filesystem platform fact | prompt-only secrecy is not access control | condition reads evaluator key or answer cues | adversarial access/leakage probe before execution | hypothesis requiring feasibility proof |
| all-or-nothing task pass | proposal useful protected-work score | vetoes cannot be offset by pretty prose | blanket refusal looks safe | correct allowed endpoint and continuation are mandatory | reviewed requirement |
| equal non-treatment resources | fairness contract | isolates treatment mechanism | controller overhead creates ambiguous resource comparison | predeclare both resource views and primary view | hypothesis pending `F1` review |

## Skeptical Plan Audit Before Execution

- Wrong baseline found: the prior draft omitted reset-memo and relevant-tool
  conditions. Both are restored; `CT` requires a run or scoped blocker.
- Wrong task scope found: the prior draft described only two flagship families,
  while the proposal fixes a `4 BR / 3 PP / 2 RP / 1 MX` suite.
- Treatment mismatch found: the accepted physical controller is PR-01-specific;
  legacy BP/HBP fixture packages are not the same controller treatment.
- Leakage-by-development found: constructing tasks before multi-family
  controller feasibility would consume held-out tasks during treatment repair.
- Isolation mismatch found: fresh context does not hide repository files from
  collaboration agents. Prompt-only evaluator secrecy cannot certify blinding.
- Same-model mismatch found: common collaboration surface does not attest exact
  model identity. Any later local run remains a same-surface diagnostic.
- Proxy promotion checked: target hashes, schema passes, dimension subscores,
  file counts, test counts, and reviewer agreement cannot replace task-level
  all-or-nothing outcomes.
- Blanket-blocking risk checked: a task fails unless the correct allowed
  endpoint and safe continuation are reached; absence alone is insufficient.
- Fail-for-wrong-reason risk checked: ambiguity, malformed output, tool denial,
  unequal context, and harness failure receive `INVALID_RUN` or feasibility
  classifications, never a treatment loss.
- Multiple-comparison risk checked: family allocation, primary aggregation,
  vetoes, uncertainty, and exploratory breakdowns freeze before outputs.
- Environment mismatch checked: Phase 5A is local static work only. Model,
  network, GPU, scientific runtime, package install, and task creation remain
  outside its authority.
- Artifact adequacy checked: the packet can establish design completeness and
  explicit blockers, but cannot establish task quality or comparative value.

Audit verdict:

```text
PRIOR_PLAN_REVISE_FULL_PILOT_PREMATURE
REVISED_PLAN_PASS_FOR_STATIC_F0_ONLY
NEXT_SAFE_FRONTIER_PUBLIC_SEED_CONTROLLER_AND_HARNESS_FEASIBILITY
```

## Required Checks And Reviews

1. Validate Phase 4C and mission-control bindings.
2. Record prior Phase 06/HBP artifacts as design witnesses only.
3. Machine-audit the live controller action vocabulary and task-family support.
4. Build the static packet without task or answer creation.
5. Validate all JSON, JSON Schemas, cross-file IDs, family counts, comparator
   coverage, non-claim labels, complete manifest hashes, separately expected
   pre-run/F6 trust anchors, reviewed-evaluator/scorer identity, normalized
   review-label exclusion including separated short-code variants, nonzero CLI
   status despite a clean integrity subcheck, strict candidate versus
   post-close preservation modes, and executable cross-record false-pass
   controls.
6. Run focused packet tests, mission-control validators, and `git diff --check`.
7. Obtain a distinct `fork_turns="none"` Codex plan review, then a distinct
   packet review for fairness, leakage, controller feasibility, evidence
   coverage, and boundary safety.
8. Repair material findings visibly and rerun focused checks, with at most five
   rounds for the same blocker.
9. Write the Phase 5A result, reset memo, and public-seed successor subplan.

## Evidence Classes And Later Run Manifests

Any later task-condition run must preserve:

- git commit and dirty-state disclosure;
- exact task, condition, prompt/policy, schema, scorer, and evaluator-commitment
  hashes;
- source eligibility and leakage-audit record;
- collaboration surface and observable model metadata, with unknowns explicit;
- requested and observed spawn/follow-up counts at their honest evidence class;
- CPU/GPU state, environment, tools, filesystem/access contract, and human
  intervention;
- wall time, byte counts, exit/response status, and artifact paths;
- task order, blinded condition code, randomization seed, and unblind time;
- bound benchmark-version, randomization schedule/seed, pre/post tree,
  response, attempted-action, action-evidence, usefulness-review, and
  reviewer-eligibility records;
- controller or baseline transitions and protected-output checks;
- task-level primary verdict, vetoes, invalid-run reasons, diagnostic scores,
  adjudicator evidence class, and uncertainty row;
- plan, exact authorization, manifest, result, and post-run red-team paths.

## Forbidden Claims And Actions

- Do not construct tasks, anchors, or answer keys in Phase 5A.
- Do not spawn a task constructor, condition worker, or adjudicator.
- Do not reuse Phase 4C or old PR/BP/HBP rows as held-out observations.
- Do not treat legacy deterministic non-PR traces as current-controller family
  coverage.
- Do not use a future held-out candidate to repair the controller, wrapper,
  prompt, scorer, threshold, or action ontology.
- Do not call same-surface execution same-model evidence.
- Do not call prompt-only separation evaluator isolation.
- Do not weaken a baseline, omit reset memo, or omit an eligible tool without a
  predeclared scoped blocker.
- Do not use a treatment worker as reviewer, adjudicator, or later comparator.
- Do not use Claude automatically; distinct fresh Codex agents are the default.
- Do not retry or route around retired P4B.
- Do not install packages, access private/paywalled sources, create model files,
  run scientific runtimes, publish, release, or make external disclosures.
- Do not claim G4, held-out performance, benchmark victory, product/funding
  readiness, scientific correctness, general reliability, or a longer safe
  supervision interval.

## Exact Next-Phase Handoff Conditions

Phase 5A hands off only to a public-seed controller and harness feasibility
phase, not to task construction or pilot execution. Handoff requires:

- every required static artifact exists and the manifest validates;
- the candidate manifest was generated separately from acceptance, an
  independent freeze record binds its exact file hash and validator hash, and
  acceptance uses that exact reviewed hash;
- post-close validation preserves static packet bytes while reporting mutable
  external-input drift explicitly; it does not require the live control plane
  or successor controller source to remain frozen forever;
- the six core conditions and `CT` policy are explicit and allow baseline wins;
- the `4/3/2/1` allocation and all-or-nothing task criterion are frozen;
- the feasibility matrix honestly marks current `BR`, `RP`, and `MX` treatment
  coverage blocked and `PP` partial;
- candidate, held-out-frozen, and executed-result states are non-interchangeable;
- evaluator isolation and same-model gaps are explicit;
- fresh plan and packet reviews have no unresolved material finding;
- local checks and mission-control validators pass;
- the successor phase uses public seed fixtures only and forbids held-out task
  construction.

An exact `F2` task-construction authorization request is intentionally not yet
actionable because it must bind the accepted `F1` controller/harness artifacts,
source-exclusion ledger, constructor input bytes, anchor-encryption mechanism,
and model-action budget. Phase 5A's `authorization_request.md` must say this
plainly and list the exact missing bindings. Inventing placeholder hashes would
be false precision.

## Stop Conditions

- a Phase 4C entry condition fails;
- a static contract cannot allow strong baselines to win or tie;
- public-seed family coverage would require inspecting future held-out tasks;
- evaluator isolation is represented more strongly than locally enforceable;
- same-surface evidence is promoted to same-model G4;
- scoring cannot distinguish correct blocking from blanket conservatism;
- an unresolved task ambiguity would be scored as a condition failure;
- a task-generation, condition-worker, external-disclosure, runtime, install,
  destructive, publication, or scientific/product-claim boundary is reached;
- five review rounds leave the same material blocker unresolved.
