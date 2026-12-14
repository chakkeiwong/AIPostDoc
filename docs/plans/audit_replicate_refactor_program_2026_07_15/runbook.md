# Audit-Replicate Refactor Program Execution Runbook

Original execution date: 2026-07-15  
Runbook expanded: 2026-07-16  
Lane: `audit_replicate_controller` only  
Program status: `COMPLETE_WITH_LIMITS`  
Terminal verdict: `PROGRAM_COMPLETE_WITH_LIMITS`  
Execution mode: visible and recoverable in the current conversation  
Supervisor and executor: Codex in the Audit-Replicate lane  
Reviewer: read-only reviewer only for a material mathematical or scientific decision

## 1. Purpose And Terminal-State Guard

This is the controlling execution plan for the complete nine-task program in
`../audit_replicate_refactor_program_2026_07_15.md`. It specifies how to start,
advance, repair, verify, stop, resume, and close T1 through T9. The dedicated
subplans narrow each phase but do not replace this whole-program control flow.

The program has already executed. Its accepted results are `results/T1_result.md`
through `results/T9_result.md`, and its terminal record is
`results/program_close.md`. Therefore:

- use this runbook to reproduce or audit how the whole program is governed;
- do not rerun a completed phase merely because this runbook was expanded;
- do not restart consumed scientific runs or create a successor milestone;
- require a new human scope before fresh science, model execution, claim
  promotion, publication, commit/push, or work beyond T1-T9.

This expansion corrects the original runbook's lack of a whole-program phase
map. It does not relabel the completed work, alter its evidence contract, or
create retroactive evidence.

Codex is the supervisor and executor. A reviewer remains read-only and cannot
edit files, launch commands, run experiments, or change state. Execute visibly
in the active conversation. Do not launch `codex exec`, a nested agent,
`overnight_gated_launch.sh`, a detached `tmux`/`nohup`/`setsid` supervisor, a
background phase runner, or a copied-workspace executor. Detached execution
requires a separate human-approved plan; it is not implied by this runbook.

## 2. Mission, Baseline, And Program Evidence Contract

The program builds a reusable scholarly replication controller that accepts a
paper and available corpus evidence and produces:

```text
exact replication where evidence permits;
otherwise the strongest defensible reconstruction;
plus a true-blocker certificate for unresolved targets.
```

The engineering baseline is the historical Audit-Replicate CLI plus the
reviewed BGS, Hansen, Born-Pfeifer, and Aguiar-Gopinath evidence packages. The
primary program criterion is:

```text
a fresh generic run reaches a state-derived limited close through target-neutral
core interfaces, without a paper-specific branch in the generic core
```

The following are program vetoes:

- a generic core module imports or branches on a case implementation;
- a run stops at empty intake while claiming completion;
- materialized state and the event ledger disagree;
- restart creates a duplicate invocation, transition, or artifact;
- scientific evidence silently depends on an ignored or undocumented workspace;
- an adapter supplies claim authority or a promotion decision;
- a proxy, replay, compact witness, or reviewed package is described as fresh
  scientific execution;
- a historical result is promoted beyond its accepted evidence class.

Test counts, runtime, file counts, review agreement, and artifact counts are
explanatory only. Success does not establish universal replication, exact
historical author-runtime identity, paper correctness, product readiness,
publication acceptance, or scientific truth.

## 3. Control Order And Scope Boundary

Apply governing material in this order:

1. repository `AGENTS.md` and project-local scientific policy;
2. Audit-Replicate mission control, state, and academic research profile;
3. the master program;
4. this whole-program runbook;
5. the current phase subplan;
6. the accepted result of the immediately preceding phase;
7. the current phase result, once written.

A subplan may narrow the work but may not weaken the program evidence contract,
scope, scientific vetoes, or authority boundaries. A result records what
happened; it does not authorize a successor whose entry conditions are absent.

Writable program scope is limited to:

- `src/dynaremcp/audit/`;
- the compatibility integration needed in `src/dynaremcp/cli.py` and package
  metadata;
- Audit-Replicate-focused tests;
- this master program directory and master-plan file.

`src/dynaremcp/audit_replicate.py` is historical compatibility infrastructure;
preserve it unless a phase has independent replacement evidence for the
specific behavior being changed. Treat `docs/AIpostdoc/` as read-only source
evidence for this program. In particular, do not edit AI Junior PI mission
state, its active corpus, `.gitignore`, protected historical scientific
artifacts, or unrelated dirty-worktree files.

## 4. Authority Matrix

| Action | Program treatment |
| --- | --- |
| Read local code, plans, tests, and evidence | allowed |
| Edit the bounded Audit-Replicate implementation and tests | allowed within the current phase |
| Run focused local Python tests and deterministic CPU-only replay | allowed |
| Build a local wheel without install, isolation, or network | allowed in T9 |
| Use a read-only reviewer for a material mathematical/scientific issue | allowed when disclosure and tool policy permit |
| Run Dynare, Octave, MATLAB, a model, simulation, or new scientific branch | not authorized by this program |
| Use GPU, network, installs, private/paywalled data, or paid credentials | not authorized by this program |
| Edit retrieved originals or another lane | forbidden |
| Publish, promote a claim/default/product, commit, or push | requires separate explicit human authority |
| Destructive action | requires separate explicit human authority |

A reviewer is an evidence witness, not an execution or authorization authority.
Administrative review disagreement is not a stop condition. Repair concrete
correctness defects locally; request human direction only at a real boundary in
the table above.

## 5. Dependency Graph And Phase Order

Execute phases in this order:

```text
T1 structural refactor
  -> T2 truthful green baseline
    -> T3 durable Aguiar witness
      -> T4 target-neutral adapter contracts
        -> T5 restart-safe event store
          -> T6 generic workflow and state-derived close
            -> T7 BGS legacy isolation
              -> T8 Born-Pfeifer and Aguiar-Gopinath migrations
                -> T9 CLI and release verification
                  -> program close
```

T3 also supplies a direct durability prerequisite to T8. T4 relies on T1-T2
and the witness policy recorded by T3. T8 cannot begin without T3, T6, and T7.
No phase may be skipped because a later integration test happens to pass.

### Phase Index

| Phase | Name | Subplan | Required result |
| --- | --- | --- | --- |
| T1 | structural refactor | `subplans/T1_structural_refactor.md` | `results/T1_result.md` |
| T2 | truthful green baseline | `subplans/T2_green_baseline.md` | `results/T2_result.md` |
| T3 | durable Aguiar witness | `subplans/T3_aguiar_witnesses.md` | `results/T3_result.md` |
| T4 | adapter contracts | `subplans/T4_adapter_contracts.md` | `results/T4_result.md` |
| T5 | restart-safe store | `subplans/T5_restart_store.md` | `results/T5_result.md` |
| T6 | generic workflow | `subplans/T6_generic_workflow.md` | `results/T6_result.md` |
| T7 | BGS legacy isolation | `subplans/T7_legacy_isolation.md` | `results/T7_result.md` |
| T8 | case migrations | `subplans/T8_case_migrations.md` | `results/T8_result.md` |
| T9 | CLI and release | `subplans/T9_cli_release.md` | `results/T9_result.md` |
| Close | terminal program decision | this runbook | `results/program_close.md` |

### Program Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| New package beside legacy facade | master program and compatibility baseline | preserves validated behavior during migration | duplicate implementations silently drift | legacy parity plus reverse-import scan | implementation strategy |
| Reviewed-package first vertical slice | smallest existing end-to-end evidence | tests generic ownership without new science | replay is mislabeled as fresh replication | evidence-class and nonclaim assertions | engineering baseline |
| Append-only events plus materialized state | restart requirements in T5 | supports audit and recovery | ledgers diverge or replay duplicates work | crash injection and replay/state comparison | reviewed architecture |
| Case plugins own mathematics | target-neutral core contract | prevents paper branches in orchestration | plugin interface cannot express real diagnostics | two scientifically distinct plugin closes | validated design hypothesis |
| Compact promoted witnesses | T2 clean-checkout gap | keeps accepted computations replayable without ignored raw outputs | compact replay is mistaken for raw-runtime revalidation | clean-candidate replay plus explicit raw limits | conditional evidence policy |
| CPU-only deterministic verification | program authority and no fresh runtime scope | sufficient for unit, replay, and release gates | environment-specific scientific behavior is overlooked | intentional GPU hiding and environment manifest | convenience choice, not scientific promotion |
| Historical Milestone 14 remains closed | lane mission-control frontier | avoids unauthorized scientific restart | engineering refactor is treated as new science | terminal-state and evidence-class checks | governing boundary |

## 6. Program Startup And Skeptical Preflight

Before T1 or any resumed phase:

1. Read the mission-control files, master program, this runbook, the current
   subplan, and the preceding result.
2. Run the mission-control validator.
3. Record `git rev-parse HEAD` and `git status --short` without cleaning or
   modifying the worktree.
4. Identify other-lane changes and protected artifacts. Record them as
   preservation boundaries.
5. Check the current phase against the master dependency graph.
6. Audit the plan skeptically for a wrong baseline, proxy promotion, unfair
   comparison, missing stop condition, stale context, environment mismatch,
   hidden ignored inputs, and commands whose outputs cannot answer the phase
   question.
7. Audit every material default for provenance, justification, failure mode,
   earliest diagnostic, and status as a baseline, hypothesis, convenience
   choice, or reviewed default.
8. Restate the phase evidence contract and the primary criterion before making
   changes or running a consequential diagnostic.

Canonical startup commands:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
git rev-parse HEAD
git status --short
git diff --check
```

If this audit finds a material flaw, patch the live plan before execution. Do
not run a plan whose output would be scientifically or operationally
meaningless even if the command succeeds.

## 7. Standard Phase Execution Loop

For each T1-T9 phase:

1. Verify every entry condition against durable evidence, not recollection.
2. Mark the phase `in_progress` only after the skeptical preflight passes.
3. Make the smallest implementation change that can satisfy the phase
   discriminator.
4. Run the smallest focused check first in a CPU-only process where scientific
   Python may be imported.
5. Evaluate veto diagnostics before explanatory metrics or test counts.
6. Classify a failure using Section 8; patch only a repairable defect that
   leaves the evidence contract unchanged.
7. Rerun the failed focused check, then the phase's complete check set.
8. Re-run mission validation and `git diff --check`.
9. Write `results/TN_result.md` using Section 10.
10. Compare the result with the exact exit gate in Section 9.
11. Begin the next phase only if every dependency and handoff condition passes.

Set `CUDA_VISIBLE_DEVICES=-1` before importing TensorFlow, JAX, PyTorch, or any
scientific runtime in a deliberate CPU-only check. Ordinary pure-Python unit
tests may use the same setting for a consistent release environment.

### Visible Phase State Machine

Every active phase moves visibly through these states:

```text
PRECHECK
-> EXECUTE_MINIMAL
-> ASSESS_GATE
-> REPAIR_LOOP, when a repairable defect exists
-> MATERIAL_REVIEW, only when the decision is materially mathematical/scientific
-> ADVANCE_OR_STOP
```

`PRECHECK` verifies dependencies, restates the evidence contract, records the
baseline and authority, and predeclares commands and artifacts.
`EXECUTE_MINIMAL` performs only the smallest visible edit or command that can
answer the phase question. `ASSESS_GATE` evaluates primary and veto criteria
before explanatory diagnostics. `REPAIR_LOOP` follows Section 8 without
changing the contract. `MATERIAL_REVIEW` is conditional, not a universal
administrative gate. `ADVANCE_OR_STOP` writes the result and either satisfies
the next handoff or records the exact blocker.

The current phase result file is the durable execution ledger. Append or amend
it visibly during execution; do not create a second ledger that merely repeats
the same facts. Each phase-state entry must contain:

```markdown
### <timestamp> - T<N> - <STATE>

- Evidence question and baseline:
- Primary criterion and vetoes:
- Actions and exact commands:
- Artifacts and log paths:
- Gate status: <IN_PROGRESS/PASSED/BLOCKED/FAILED>
- Next visible action:
```

Because the accepted execution predates this expanded format, its existing
T1-T9 result records are the authoritative historical ledger. Do not fabricate
timestamps, logs, or state entries retroactively.

### Quiet Visible Command Contract

For a command expected to produce large output:

1. predeclare its command, timeout, full log path, and structured result path in
   the current phase ledger;
2. write full stdout/stderr to that log rather than streaming or using `tee`;
3. keep the process in the foreground and visible to the current supervisor;
4. monitor with bounded status checks rather than an unbounded stream;
5. report only exit status, wall time, artifact paths, pass/fail fields, and at
   most the final 40 log lines on failure;
6. preserve or hash any log that is material to the phase conclusion and cite
   it from the result record.

Use a declared fresh path, normally under
`/tmp/audit_replicate_refactor_program_2026_07_15/TN/`, for non-durable test
logs and generated run candidates. Scientific or release evidence that must
survive restart belongs in a declared durable artifact, not only in `/tmp`.
Excessive output is an execution-flow defect; stop, record a handoff, and
resume with bounded logging if it destabilizes the session.

### Plain-Language Result Gate

Before accepting a result, state the claimed target separately from the
quantity actually computed or behavior actually tested. Classify each material
item directly as `passed`, `failed`, `unsupported`, `not_checked`,
`explanatory_only`, or `wrong_relative_to_stated_target`. Terms such as
`proxy`, `surrogate`, `stabilized`, `reasonable`, `practical`, or
`approximately_correct` may explain a result but cannot substitute for a gate
verdict. Every result must name what remains unproved or unevaluated.

### Conditional Read-Only Review Gate

Use an independent reviewer only for a material mathematical derivation,
scientific interpretation, changed comparator, numerical repair, or final
claim boundary. Give the reviewer bounded artifacts and require findings first
plus `VERDICT: AGREE` or `VERDICT: REVISE`. The prompt must prohibit edits,
experiments, agents, and state changes, and must ask about wrong baselines,
proxy promotion, hidden assumptions, stale context, environment mismatch,
unsupported claims, and target/computation mismatch.

If the review finds a concrete repairable defect, patch it visibly and rerun
focused checks. If it exposes a human decision boundary, stop. Do not require
Claude review for ordinary implementation, tests, or administrative wording,
and do not stop solely because repeated reviews disagree administratively. This
implements the active Audit-Replicate academic profile rather than the
template's generic fixed-round review ceremony.

## 8. Repair, Stop, And Resume Protocol

Classify every failure before acting:

| Class | Required response |
| --- | --- |
| Implementation defect | Patch the smallest in-scope surface, add or focus a regression test, and rerun. |
| Test/baseline defect | Correct the comparator or test contract visibly; never change scientific output merely to obtain green status. |
| Environment or sandbox defect | Reproduce with the equivalent trusted/declared environment if authorized; otherwise record a blocker. |
| Missing durable input | Promote a compact provenance-bound witness or write a precise retrieval/blocker contract; do not invent the input. |
| Numerical veto | Stop interpretation, inspect implementation and assumptions, and continue only with a source-grounded repair under the same contract. |
| Scientific ambiguity | Preserve competing branches and nonclaims; request review if the choice is material. A changed target/comparator requires human scope. |
| Cross-lane overlap | Stop before writing, preserve the unexpected change, and obtain direction if it cannot be avoided. |
| Authority boundary | Record the exact needed action and ask the human; do not route around it. |

The repair loop is:

```text
failure observed
-> preserve the failing artifact or message
-> inspect local evidence
-> classify the failure
-> identify the smallest discriminating repair
-> confirm the evidence contract is unchanged
-> patch only the in-scope defect
-> rerun the focused check
-> rerun the phase gate
-> record the repair and result
-> continue or stop at a true blocker
```

Do not automatically replay an invocation whose result is unknown. Resume it
only if the adapter declares deterministic idempotency and the stored request
identity is unchanged. Otherwise mark the invocation `indeterminate` and stop
automatic execution. Never restart a consumed scientific run in place.

On restart after an interruption, read the event ledger and result files,
validate the materialized state against replay, and resume from the first phase
without an accepted result whose exit gate passes. Never rerun all earlier
phases by default.

If execution must stop before a phase result is complete, append a stop handoff
to that phase's result file with:

```markdown
## Visible Stop Handoff

- Final phase and state:
- Stop classification and exact evidence:
- Commands completed and exit statuses:
- Files changed:
- Durable artifacts and full log paths:
- Checks still required:
- Unresolved blocker or authority needed:
- Scientific quantities not evaluated:
- Safe resume point and first next command:
- Protected other-lane paths rechecked:
```

This handoff is required before yielding on a recoverable interruption. A true
human-required boundary must say exactly which authority or project-direction
choice is missing; a generic statement that execution is blocked is
insufficient.

## 9. Phase Execution Matrix

### T1: Eight-Part Structural Refactor

Objective: create the target-neutral `dynaremcp.audit` package beside the
legacy implementation, covering domain, contracts, store, workflow, adapters,
case registry, compatibility, and architecture enforcement.

Entry gate: startup validation passes; dirty other-lane paths are inventoried;
legacy CLI/quarantine tests define the compatibility surface.

Required output:

- generic package modules for all eight parts;
- compatibility inventory and import coverage;
- architecture scanner rejecting paper names, reverse imports, and direct
  legacy-core coupling;
- `results/T1_result.md`.

Focused gate:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  tests/test_audit_core_architecture.py \
  tests/test_audit_replicate_cli.py \
  tests/test_audit_replicate_quarantine.py
```

Exit gate: the package imports without the legacy module, the legacy focused
surface remains green, no case names occur in the generic core, and no import
cycle exists. Do not delete or mechanically relocate the legacy monolith.

### T2: Truthful Green Baseline

Objective: separate lane correctness, clean-checkout durability, numerical
checks, sandbox effects, and unrelated repository failures.

Entry gate: T1 exit gate and result pass.

Required output:

- explicit Audit-Replicate lane test contract;
- classification ledger for every repository-wide failure;
- clean-archive generic-core probe;
- precise inventory of missing ignored scientific inputs;
- `results/T2_result.md`.

Focused gate: run the complete Audit-Replicate test selection in Section 11,
the Aguiar tests with `CUDA_VISIBLE_DEVICES=-1`, and a clean candidate archive
probe. A tar archive is not a valid substitute for tests that deliberately read
historical Git objects; use a clean Git checkout for those tests.

Exit gate: the Audit-Replicate lane is green, the clean generic package is
green, all unrelated failures are classified without cross-lane edits, and the
Aguiar raw-witness availability is known. A globally green repository is not
required when remaining failures are demonstrably outside this lane.

### T3: Durable Aguiar-Gopinath Witness

Objective: make the accepted point-moment calculation replayable from a clean
candidate archive using a compact case-local witness, or document a durable
raw-input retrieval contract.

Entry gate: T2 records source hashes and the clean-checkout input gap.

Required output:

- witness bundle and manifest under `src/dynaremcp/audit/cases/data/`, or a
  precise durable retrieval certificate;
- replay implementation with fixed ordering and tolerances;
- clean-archive replay test;
- `results/T3_result.md`.

Focused gate:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q \
  tests/test_audit_aguiar_gopinath_witness.py \
  tests/test_audit_core_architecture.py
```

Run the same selection in the clean candidate archive. Verify source hashes,
matrix/parameter ordering, stability, recurrence/covariance equations, grid
convergence, and the stored ten moments. Do not execute a model.

Exit gate: clean replay is deterministic and explicitly distinguishes compact
matrix/moment replay from unavailable raw-MAT extraction, recurrence replay,
cross-seed identity, or fresh model execution.

### T4: Target-Neutral Adapter Contracts

Objective: define strict corpus, reviewed-package, runtime, scientific-stage,
and artifact-validation protocols whose results carry evidence but never claim
authority.

Entry gate: T1-T2 pass and T3 records the durable witness policy.

Required output:

- typed request/result and adapter protocols;
- deterministic reviewed-evidence adapter;
- artifact provenance and serialization rules;
- fake-adapter contract tests;
- `results/T4_result.md`.

Focused gate:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  tests/test_audit_adapters_and_restart.py \
  tests/test_audit_core_architecture.py
```

Exit gate: two deterministic fake adapters traverse the same interface;
deserialization rejects outcome, claim-authority, and promotion-decision fields;
every artifact binds its inputs and producer; the core contains no case
equations, paper paths, or paper names.

### T5: Restart-Safe Store

Objective: implement append-only hash-chained events, materialized state,
artifact indexing, locking, revision checks, deterministic request identity,
and explicit recovery classification.

Entry gate: T4 adapter contracts and deterministic fake-adapter tests pass.

Required output:

- event/state/artifact store and atomic recovery path;
- interruption, stale-revision, and concurrent-resume tests;
- explicit replay-safe versus indeterminate behavior;
- `results/T5_result.md`.

Focused gate:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  tests/test_audit_adapters_and_restart.py \
  tests/test_audit_core_architecture.py
```

Inject failures before invocation, after invocation starts, after result
receipt, after artifact promotion, during materialized-state write, and during
concurrent resume.

Exit gate: event replay is deterministic; state lag is repairable from the
ledger; locks and revisions prevent duplicate transitions; replay-safe work is
idempotent; non-idempotent uncertain work becomes `indeterminate` rather than
being invoked again automatically.

### T6: Generic Workflow And State-Derived Close

Objective: run the target-neutral stage registry from intake through a limited
close, with reports derived from validated run state and ledgers.

Entry gate: T4 and T5 exit gates pass.

Required output:

- generic gate engine and stage registry;
- one reviewed-existing-evidence end-to-end vertical slice;
- state-derived report and close record with producer provenance;
- interruption coverage at every transition;
- `results/T6_result.md`.

Focused gate:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  tests/test_audit_generic_workflow.py \
  tests/test_audit_adapters_and_restart.py \
  tests/test_audit_core_architecture.py
```

Exit gate: a fresh generic run completes every registered stage without manual
JSON mutation; close artifacts preserve evidence class, producer, outcome,
vetoes, and nonclaims; case modules are not imported by the generic core. This
is a reviewed-existing-evidence close, not fresh replication.

### T7: BGS Legacy Isolation

Objective: place BGS access behind a case plugin and explicit compatibility
facade while retaining the validated historical implementation.

Entry gate: T6 owns a complete target-neutral limited close.

Required output:

- BGS legacy plugin and lazy compatibility facade;
- public compatibility inventory and parity tests;
- architecture scan;
- `results/T7_result.md`.

Focused gate:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  tests/test_audit_case_plugins.py \
  tests/test_audit_generic_workflow.py \
  tests/test_audit_core_architecture.py \
  tests/test_audit_replicate_cli.py \
  tests/test_audit_replicate_quarantine.py
```

Exit gate: generic orchestration reaches BGS only through the plugin protocol;
the core has no BGS identifiers or reverse imports; the legacy public surface
remains callable; historical fixtures remain unchanged. Isolation, not deletion
of the legacy monolith, satisfies this phase.

### T8: Born-Pfeifer And Aguiar-Gopinath Migrations

Objective: execute both reviewed cases through the same generic interfaces
while preserving their distinct mathematics, evidence classes, numerical
vetoes, and nonclaims.

Entry gate: T3, T6, and T7 exit gates pass.

Required output:

- independent Born-Pfeifer and Aguiar-Gopinath plugins;
- compact provenance-bound review witnesses where raw ignored output is absent;
- two-plugin integration and numerical-veto tests;
- `results/T8_result.md`.

Focused gate:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q \
  tests/test_audit_case_plugins.py \
  tests/test_audit_aguiar_gopinath_witness.py \
  tests/test_audit_generic_workflow.py \
  tests/test_audit_core_architecture.py \
  tests/test_audit_replicate_born_pfeifer_control.py
```

Exit gate: both cases close through the same core without manual state/ledger
mutation or paper-name conditionals. Numerical vetoes precede interpretation.
Administrative manifest drift may be explanatory only when explicitly
allowlisted and disclosed; any scientific, numerical, runtime, or reader
artifact mismatch is a hard veto. A material new interpretation receives one
bounded read-only review.

### T9: CLI And Release Verification

Objective: expose compact-core `run`, `status`, `resume`, `validate`, and
`report` operations while preserving legacy run-directory handling, then verify
the complete lane from a clean candidate archive and wheel.

Entry gate: T8 supplies accepted BGS, Born-Pfeifer, and Aguiar-Gopinath plugin
closes.

Required output:

- CLI dispatch and backward-compatible legacy routing;
- complete lane, clean-archive, and package-data evidence;
- `results/T9_result.md` and `results/program_close.md`;
- reset memo only if lane mission state changes.

Focused gate:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q \
  tests/test_audit_core_cli.py \
  tests/test_audit_case_plugins.py \
  tests/test_audit_generic_workflow.py \
  tests/test_audit_adapters_and_restart.py \
  tests/test_audit_aguiar_gopinath_witness.py \
  tests/test_audit_core_architecture.py
```

Then run the full lane suite in Section 11, the clean-candidate suite, one BGS
compact `run`/`validate`/`report` sequence, and a local wheel build:

```bash
python3 -m pip wheel --no-deps --no-build-isolation --wheel-dir /tmp/dynaremcp-wheel .
```

Inspect the wheel rather than installing it, and verify that all compact case
JSON witnesses are package data.

Exit gate: the CLI reports truthful next actions; restart and tamper checks
pass; clean candidate behavior has no ignored-input dependency; package data is
complete; mission validation and `git diff --check` pass; the final result
separates engineering, numerical, and scientific ledgers.

## 10. Required Result Record

Every `results/TN_result.md` must record:

- date, phase status, and Git baseline;
- objective and entry-condition evidence;
- skeptical preflight and default/assumption audit outcome;
- files or behavior changed;
- exact commands and environment actually used;
- primary criterion and every veto status;
- repair attempts and whether the evidence contract changed;
- artifact paths and hashes when they carry scientific or release evidence;
- engineering, numerical, and scientific interpretations kept separate;
- strongest alternative explanation and weakest evidence;
- permanent nonclaims;
- exact next-phase handoff or blocker.

If a repair cannot preserve the evidence contract, write a blocker result and
stop. Do not manufacture a passing close by weakening a criterion after seeing
the output.

## 11. Whole-Lane And Clean-Candidate Verification

The canonical whole-lane selection is:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q \
  tests/test_audit_core_architecture.py \
  tests/test_audit_adapters_and_restart.py \
  tests/test_audit_generic_workflow.py \
  tests/test_audit_case_plugins.py \
  tests/test_audit_core_cli.py \
  tests/test_audit_aguiar_gopinath_witness.py \
  tests/test_audit_replicate_cli.py \
  tests/test_audit_replicate_quarantine.py \
  tests/test_audit_replicate_mission_control.py \
  tests/test_audit_replicate_scientific_frontier.py \
  tests/test_audit_replicate_born_pfeifer_control.py \
  tests/test_paper_code_audit.py
```

Create a clean candidate in a fresh `/tmp` directory from the Git baseline plus
only the bounded candidate paths in Section 3. Do not copy ignored runtime
outputs, caches, the `.git` directory, or other-lane untracked files. Run at
least these tests there:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q \
  tests/test_audit_core_architecture.py \
  tests/test_audit_adapters_and_restart.py \
  tests/test_audit_generic_workflow.py \
  tests/test_audit_case_plugins.py \
  tests/test_audit_core_cli.py \
  tests/test_audit_aguiar_gopinath_witness.py
```

The clean-candidate manifest must list the baseline revision, overlaid candidate
paths, environment, CPU/GPU status, commands, wall time, and generated `/tmp`
outputs. If a test requires historical Git objects, run it in a clean Git
checkout instead and say why; never silently substitute a tar archive.

## 12. Program Closure

Close the program only after T1-T9 exit gates pass. The program close must:

1. list each task, status, and durable result;
2. record whole-lane, clean-candidate, wheel, mission-control, and diff checks;
3. separate engineering correctness, numerical validity, and scientific
   interpretation;
4. state remaining limitations and the strongest alternative explanation;
5. preserve all case-level evidence classes and nonclaims;
6. identify the final phase, final status, and every result artifact;
7. list reviews actually performed and tests/benchmarks actually run;
8. state unresolved blockers, what was not concluded, and whether a successor
   or further human decision is authorized.

The accepted execution closed as follows:

| Phase | Accepted status | Durable result |
| --- | --- | --- |
| T1 | `PASS` | generic package beside legacy facade |
| T2 | `PASS_WITH_RECORDED_T3_INPUT_GAP` | truthful green lane and raw-input classification |
| T3 | `PASS_REPLAY_REPRODUCIBLE_RAW_EXTRACTION_LIMIT_RETAINED` | compact deterministic Aguiar replay witness |
| T4 | `PASS` | evidence-only typed adapter contracts |
| T5 | `PASS` | restart-safe event/state/artifact store |
| T6 | `PASS` | target-neutral state-derived limited close |
| T7 | `PASS_WITH_LEGACY_MONOLITH_RETAINED` | BGS plugin boundary and compatibility facade |
| T8 | `PASS_WITH_BORN_ADMINISTRATIVE_DRIFT_DISCLOSED` | Born and Aguiar reviewed-evidence plugins |
| T9 | `PASS_COMPLETE_WITH_LIMITS` | one-command CLI, clean candidate, and package data |

Accepted final evidence was 658 whole-lane tests, 25 clean-candidate tests, a
wheel containing all compact witnesses, accepted mission-control validation,
and a clean `git diff --check`. No model, network, GPU, install, publication,
commit, push, or claim/default/product promotion occurred.

The terminal outcome remains `PROGRAM_COMPLETE_WITH_LIMITS`. There is no
automatic T10 or Audit-Replicate Milestone 15. A new scope is required for a
fresh unseen-paper reconstruction, empirical/GMM work, historical author
runtime recovery, alternative scientific branches, product hardening,
publication, or promotion.

## 13. Runbook Consistency Audit

This expanded runbook was checked against the master program, all nine
subplans, all nine result records, and the program close. The audit resolves
the prior gaps as follows:

- all nine tasks now have explicit dependencies, entry gates, artifacts,
  focused checks, exit gates, and nonclaim boundaries;
- T3's durability dependency on T8 and T4's witness-policy prerequisite are
  explicit;
- clean archives and clean Git checkouts are not treated as interchangeable;
- reviewed evidence and compact witnesses cannot be promoted to fresh science;
- repair and restart rules preserve request identity and consumed-run safety;
- visible state, quiet logging, bounded monitoring, and final-handoff contracts
  are explicit;
- phase result files provide one durable ledger without retroactive duplication;
- material review remains read-only and scientifically targeted rather than an
  administrative gate on every phase;
- another lane remains outside the write scope;
- the completed status prevents accidental re-execution or an implied
  successor.

No logical dependency conflict or missing authorized phase remains. The
runbook is executable as a whole-program specification, while its terminal
guard accurately preserves the already completed program.
