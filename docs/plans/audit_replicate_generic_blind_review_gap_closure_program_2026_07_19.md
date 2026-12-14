# Generic Blind Audit Review Gap-Closure Program

Date: 2026-07-19  
Lane: `audit_replicate_controller` only  
Status: `reviewed_accepted_execution_in_progress`

## Objective

Close reusable scientific-review failure classes observed during development
without encoding any paper, repository, algorithm, parameter, finding ID, or
expected answer into production code or synthetic tests. General lessons such
as checking timing, launch protocols, output assembly, and failure paths are
explicitly in scope; target-specific detection rules are not.

The delivered surface must take a raw paper/code corpus through two fresh,
manifest-scoped scientific-review passes and produce one validated, reader-facing
audit ledger:

```text
raw source corpus
-> contamination, manifest, and provenance preflight
-> fresh discovery review
-> fresh adversarial omission/overclaim review
-> deterministic merge and coverage gate
-> static source diagnostics
-> reader report and machine-readable result
```

The development regression may be rerun only after this generic surface and
its synthetic tests are frozen. Regression agreement is evaluation evidence,
not an implementation input.

## Research Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Can a supported Audit-Replicate request-and-ingest command produce a materially complete, source-anchored paper/code finding ledger from fresh scientific workers without answer-key leakage or manual finding assembly? |
| Mechanism under test | Frozen raw-corpus manifest and source receipts, mandatory generic coverage families, independent discovery and red-team passes, deterministic finding merge, and report delivery. |
| Expected failure mode | A fluent review misses cross-file contradictions, overstates a mathematical concern, subdivides one defect to inflate recall, or produces valid JSON without covering launchers, timing, dependencies, statistics, tests, and artifacts. |
| Engineering promotion criterion | Generic synthetic tests pass; the discovery worker covers every required family or declares a bounded `not_applicable`/`blocked` reason; the red-team result reviews every discovery finding and records an omission-search status for every required family; every discovery finding has exactly one red-team disposition; all final findings have source anchors and direct verdict fields; rejected or narrowed findings are visible; the final report preserves the merged ledger. |
| Scientific regression criterion | Applied only after implementation freeze against the pre-existing 17-family development reference: at least 15 exact-or-substantively-equivalent, no missed critical family, no unsupported high/critical final finding, and every new high/critical candidate independently source-validated or downgraded. A single-paper result is descriptive and has no generalization confidence interval. |
| Promotion veto | Any production/test branch contains development-paper identifiers, filenames, algorithms, parameters, known findings, or expected answers; contamination is silently accepted; one worker is reused for both passes; schema success is called scientific success; unresolved red-team objections are dropped; session freshness or filesystem isolation is claimed without evidence. |
| Continuation veto | The raw corpus cannot be reduced to a declared source manifest, the configured worker cannot run in a fresh session scoped by instruction to that manifest, worker output cannot be validated without manual scientific rewriting, or completion requires install/GPU/broad runtime/private data/publication. |
| Repair trigger | A focused schema, manifest-boundary, merge, coverage, subprocess, or report test fails while the scientific contract is unchanged. |
| Explanatory diagnostics | Worker usage and exit receipts, inventory hashes, coverage-family status, finding counts, red-team disposition counts, static import/writer diagnostics, and regression confusion matrix. |
| Must not be concluded | Universal arbitrary-paper capability, complete defect discovery, mathematical correctness from reviewer agreement, runtime correctness, exact replication, empirical ranking, or product readiness. |

## Evidence Contract

| Item | Required evidence |
| --- | --- |
| Scientific question | What source-observable mathematical, implementation, experiment, dependency, artifact, and claim-scope problems exist in the supplied paper/code corpus? |
| Comparator | The paper and supplement's stated objects, assumptions, algorithms, experiment definitions, and claims compared with supplied code, launchers, dependencies, tests, data routes, and output assembly. |
| Engineering primary criterion | A final source-anchored finding ledger plus complete generic coverage ledger after a separate omission/overclaim pass. This establishes delivery and review discipline, not scientific completeness. |
| Scientific evaluation criterion | Frozen family-level recall and overclaim thresholds applied outside production code after the result is immutable. |
| Veto diagnostics | Contamination hit in the declared corpus, undeclared source path in a worker receipt or anchor, missing source anchor, evidence-class/verdict mismatch, unreviewed coverage family, malformed worker output, unresolved red-team rejection, output tamper, or worker session reuse. |
| Explanatory only | Finding count, token count, file count, command completion, static keyword or AST observations, and agreement between workers. |
| Nonclaims | No runtime or numerical conclusion unless a separately authorized diagnostic is executed; no absent-private-artifact claim; no paper error claim from code-version mismatch alone. |
| Durable artifact | One audit program directory containing inventory, worker requests and receipts, discovery output, red-team output, merged result, static diagnostics, and reader report. |

## Generic Coverage Contract

The discovery pass must address all of these paper-agnostic families. The
red-team pass must record an omission-search status for each family and may add
new findings; it must also disposition every discovery finding exactly once.

1. `claims_and_target_objects`
2. `equations_objectives_and_derivatives`
3. `assumptions_and_theorem_scope`
4. `algorithm_control_flow_and_convergence`
5. `state_timing_and_initialization`
6. `parameters_defaults_and_experiment_protocol`
7. `dependencies_and_environment`
8. `data_artifacts_and_provenance`
9. `statistics_and_output_assembly`
10. `tests_exceptions_and_failure_paths`
11. `documentation_and_entrypoints`
12. `empirical_claims_and_uncertainty`

A family may be `checked`, `not_applicable`, or `blocked`. `not_applicable`
and `blocked` require a source-grounded reason. Coverage rows do not certify
that no defect was missed.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Two fresh worker sessions | Prior single-pass omissions | Separates discovery from skeptical omission/overclaim review | Same session or hidden transcript transfers anchoring | Distinct process/session receipts and prompts | reviewed default |
| Fresh manifest-scoped worker | Trusted academic profile plus blind-evaluation need | Separates the scientific review from the answer key while remaining compatible with API-backed workers | Worker reads repository plans or prior findings outside the declared corpus | Fresh context, corpus-only instruction, declared-source receipts, output-anchor validation, and a contamination scan; record OS isolation separately when available and never claim it otherwise | reviewed academic-workspace default |
| Structured finding schema | Existing first-class findings work | Enables deterministic validation and report delivery | Schema encourages shallow checklist answers | Require claimed target, computed quantity, consequence, falsifier, and anchors | reviewed default |
| Fixed generic coverage families | Lessons across paper/code audits | Forces cross-file surfaces that free-form reviews skip | Checklist becomes a proxy for completeness | Explicit nonclaim and red-team omission search | hypothesis promoted to reviewed development default |
| Deterministic merge | Controller ownership boundary | Prevents manual post-hoc finding insertion | Semantically duplicate findings inflate totals | Preserve provenance and family IDs; report duplicates as unresolved candidates | reviewed default |
| Static source diagnostics | Existing generic adapter | Catches imports and writer routes cheaply | Static observations treated as runtime failures | Diagnostic-only evidence labels | reviewed default |
| No automatic author-code execution | Audit-first task and environment uncertainty | Source review does not require runtime | Important numerical defects remain unmeasured | Emit next discriminating checks and runtime nonclaim | phase boundary |

## Pre-Mortem

The engineering program could pass while misleading us if both workers follow the same
prompt bias, coverage rows are filled mechanically, findings are split into
many variants, or source-version differences are mislabeled as paper errors.
The earliest defenses are distinct fresh sessions, a red-team role with
explicit reject/narrow authority, exhaustive one-to-one dispositions,
family-level rather than finding-count evaluation, exact source anchors, and
version/private-artifact nonclaims. Scientific regression acceptance is a
separate frozen-reference decision; structural completion cannot satisfy it.

The program could fail for engineering rather than scientific reasons if the
Codex CLI version changes, output-schema support differs, the output exceeds a
bound, or an otherwise valid review uses an unexpected JSON shape. These
trigger focused adapter repair, not rejection of the scientific approach.

## Dependency Order

```text
P0 current-surface and dirty-worktree audit
-> P1 contracts and manifest-boundary validator
-> P2 discovery request and discovery-bound red-team adapters
-> P3 deterministic merge, coverage, diagnostics, and report
-> P4 supported CLI orchestration
-> P5 synthetic tests and anti-overfitting audit
-> P6 fresh development-regression run
-> P7 result and residual-gap audit
```

P1 precedes worker execution so malformed or contaminated inputs fail before
model use. P2 precedes merge so output contracts are stable. P3 precedes CLI
orchestration so the command is a thin owner of tested components. P5 freezes
generic behavior before the development reference is opened for scoring. The
reference may inform the research question and generic failure classes, as the
user requested, but may not appear in production/test behavior or worker
prompts.

## Phase Contracts

### P0: Current Surface And Baseline

Objective: identify existing generic components and preserve unrelated dirty
work. Entry: mission-control validators pass. Required artifacts: this plan,
changed-file inventory, existing findings/reporting baseline, and comparison
against the current supplied-review path and prior manually orchestrated fresh
review pilots. Checks: focused reviewed-recipe and manifest tests. Evidence:
baseline behavior only. Incremental target: controller-owned fresh two-pass
request, validation, and deterministic merge, not another supplied-review
replay and not a false claim that the CLI owns the conversation platform's
internal worker launch.
Forbidden: reverting existing work or treating prior regression results as
implementation requirements. Handoff: owned modules and overlap risks named.
Stop: overlapping external changes make safe edits impossible.

### P1: Review And Manifest-Boundary Contracts

Objective: define paper-agnostic schemas for inventory, coverage, findings,
red-team dispositions, worker source receipts, and merged output. Entry: P0 complete. Required
artifacts: contract module and validators. Checks: malformed IDs, paths outside
root, missing families, source filenames or paths signaling prior review,
answer keys, expected findings, result ledgers, or evaluation material,
symlinks, duplicate
findings, missing anchors, and evidence-class/verdict mismatch. Each finding
must declare one of `source_proven`, `source_gap`, `runtime_required`, or
`mathematical_review_required`. The exhaustive verdict matrix is:

| Evidence class | Allowed direct verdicts | Boundary |
| --- | --- | --- |
| `source_proven` | `correct`, `wrong_relative_to_stated_target`, `unsupported`, `heuristic_only` | Requires anchors that directly establish both claimed and computed/stated objects. |
| `source_gap` | `unsupported`, `not_checked` | Means only that the declared supplied corpus lacks the required artifact, provenance, derivation, or protocol; it cannot assert that no private or external artifact exists. |
| `runtime_required` | `not_checked` | Static evidence may nominate an executable check but cannot claim crash, numerical magnitude, runtime success, convergence, or reproduction. |
| `mathematical_review_required` | `not_checked` | The finding must state the exact derivation question and cannot call a theorem/proof correct or wrong until that derivation is supplied and checked. |

Any other evidence-class/verdict pair is invalid at every severity.
Every worker output must enumerate every source path it opened; all enumerated
paths and all finding anchors must resolve within the frozen corpus manifest.
Evidence: deterministic validation only.
Forbidden: target-paper deny strings or expected values. Handoff: synthetic
valid/invalid fixtures pass. Stop: the source boundary cannot be validated
without inspecting paths outside the declared corpus.

### P2: Fresh Worker Adapters

Objective: prepare and ingest discovery and red-team results from separate
fresh worker sessions. Entry: P1 accepted. Required artifacts: bounded request
packets, JSON schemas, prompt hashes, worker identity/session receipts,
declared-source receipts, output-size limits,
and an isolation-capability record. The supported controller surface must not
pretend it can launch the conversation platform's internal fresh agents.
Instead it owns request generation, validates two independently produced worker
results. After discovery validates, the controller must bind the exact canonical
discovery object and hash into a new self-contained red-team request; the
red-team template alone is not executable review input. A future optional subprocess adapter may execute a caller-configured
worker when separately implemented, tested, and permitted; it is not required
for this program. Every route uses a fresh context,
instructs the worker to inspect only the frozen corpus manifest, rejects anchors
or declared reads outside that manifest, and records whether OS filesystem
isolation was actually enforced. API-backed workers may retain the network and
authentication access needed to operate; network isolation is therefore not a
blindness claim. Checks: distinct frozen session receipts, no inherited
transcript identifier, request and discovery hashes, manifest-only source receipts, malformed JSON, and
output-size limits. A pre-launch corpus contamination failure must record
`controller_worker_launch_count=0`; an undeclared-path receipt after
launch invalidates the result. Evidence: worker output is scientific-review
evidence, not authority. Forbidden: shared session, answer-key prompt, writable
corpus mutation, broad repository disclosure in the request, or claiming hard
isolation without a passing OS-level canary. Handoff: fake-worker ingestion
tests pass. Stop: no fresh configured worker route
is available or the result cannot meet the manifest-scoped evidence contract.

### P3: Merge, Diagnostics, And Report

Objective: deterministically apply supported/narrowed/rejected dispositions,
append red-team discoveries, preserve provenance, and render coverage and
unresolved limits. Entry: P2 outputs validate. Required artifacts: merged
ledger, source diagnostics, audit result JSON, reader Markdown, integrity
manifest. Checks: rejected findings absent from final claims but visible in
review history; every discovery ID receives exactly one disposition; no extra
or duplicate disposition ID is accepted; narrowed findings replace originals;
additions retain red-team provenance; coverage remains complete; hashes
validate. Forbidden: semantic
deduplication by string similarity or silent objection removal. Handoff:
synthetic two-pass merge passes. Stop: a red-team objection lacks a valid
replacement or any discovery finding lacks exactly one disposition.

### P4: Supported Command

Objective: expose one `audit-replicate` command owning P1-P3 request generation,
result ingestion, and reporting. Entry: component
tests pass. Required artifacts: CLI parser, discovery request mode,
discovery-bound red-team request mode, result-ingestion mode, validation mode, run manifest,
restart-safe absent-output contract, and JSON result. Checks: happy path,
contamination failure, discovery failure, red-team failure, and report tamper.
Forbidden: presenting a supplied completed review as fresh discovery. Handoff:
one synthetic command produces the complete program directory. Stop: worker
invocation would cross an unapproved provider/credential boundary.

### P5: Generic Freeze And Anti-Overfitting Review

Objective: prove implementation and tests are generic before opening the
frozen development reference for scoring. Entry: P4 focused tests pass.
Required artifacts: independent plan/code review, anti-specific token scan,
two unrelated invented synthetic fixtures for every generic coverage or merge
behavior, a frozen worker-contract record, and a frozen regression-scoring
contract. The worker record fixes the execution route, worker/model identity,
fresh-context rule, request and prompt templates with hashes, corpus-manifest
hash, source-receipt rule, actual OS-isolation capability, network/MCP policy,
output bounds, and top-level supervisor/controller commands. For an internal
agent route, executable SHA-256 and argv are recorded as unavailable rather
than invented. The scoring record fixes the reference file SHA-256,
17 family IDs, critical-family flags, exact-or-substantively-equivalent/partial/missed
rules, new-candidate validation rules, scorer identity, and zero-discretion tie
procedure. Checks:
no development-paper names, repository names,
algorithms, filenames, known finding IDs, parameter values, or answer-key
expectations in new production/test files; reviewers inspect semantics, not
only tokens. Generic lessons learned during development are allowed only when
the same contract is justified and tested on invented unrelated examples.
Forbidden: waivers for convenience. Handoff: independent reviewer returns
`AGREE` or all target-specific behavior is removed. Stop: passing the
regression requires a target-specific branch.

### P6: Fresh Development Regression

Objective: evaluate generic behavior on a newly frozen raw corpus using two
fresh Codex sessions under the exact frozen P5 worker contract. Entry: P5
frozen. Required artifacts: new absent run
directory, inventory, discovery/red-team receipts, final report, and family-
level comparison performed only after final output freezes. Checks: no prior
review or answer-key paths in corpus; no author-code execution; final source
preservation; exact/partial/missed/new-candidate/rejected accounting performed
by the frozen scorer against the frozen reference hash. The
predeclared scientific pass requires at least 15/17 exact-or-substantively-equivalent,
zero missed critical families, zero unsupported high/critical final claims, and independent source
validation or downgrade for new high/critical candidates. Evidence:
development regression only and no universal capability claim. Forbidden:
editing implementation after seeing the result within the same evaluation
attempt. Handoff: result is scored and remaining generic failures recorded.
The supervisor may launch internal fresh agents and then pass their immutable
JSON outputs to the controller; the run record must distinguish this from CLI
subprocess execution. Stop: contamination, undeclared source access, session
reuse, or failure of a scientific threshold.

### P7: Consolidated Result

Objective: record engineering correctness, scientific recall, overclaim rate,
and remaining evidence gaps separately. Entry: P6 frozen. Required artifacts:
result note, decision table, inference-status table, run manifest, and post-run
red-team. Checks: mission validators, focused tests, affected Audit-Replicate
suite, and `git diff --check`. Forbidden: universal capability or product
readiness claim. Handoff: honest completion status and next action. Stop: none
beyond unresolved test or evidence vetoes.

## Skeptical Review Record

Round 1 rejected the draft because structural checks could be mistaken for
scientific success, the baseline was stale, red-team dispositions were not
exhaustive, and the worker contract was incomplete. The plan now separates
engineering and scientific criteria, requires one-to-one dispositions, and
freezes worker and scorer contracts before regression.

Round 2 rejected the draft because blindness, evidence classes, and regression
adjudication remained underspecified. The plan now requires manifest-scoped
source receipts, forces runtime-required findings to `not_checked`, and freezes
the 17-family scoring procedure before the regression result exists.

The initial round-3 draft required network-disconnected `bwrap` execution. A
skeptical feasibility audit rejected that design before execution: an API-backed
Codex worker needs network/authentication, and the repository cannot invoke the
conversation platform's internal-agent API. The Audit-Replicate academic threat
model also says hostile-worker isolation machinery must not block ordinary
scientific work. This revision therefore uses the minimum sufficient academic
boundary: frozen corpus manifest, fresh context, corpus-only request, complete
source receipts, deterministic anchor validation, contamination veto, and
truthful reporting of whether OS isolation existed. This does not prove a
hostile worker could not inspect other files and makes no such claim.

Round 3 rejected residual contradictory OS-isolation language and an incomplete
evidence-class/verdict mapping. The plan now consistently describes
manifest-scoped blindness and provides an exhaustive matrix that constrains
source gaps and forces runtime or unresolved mathematical questions to
`not_checked`.

## Repair Loop

```text
classify failure by contract owner
-> run the smallest synthetic or adapter diagnostic
-> patch only the generic owner
-> rerun focused tests
-> rerun anti-overfitting token scan
-> continue unless source-boundary, authority, or scientific-validity veto fires
```

Regression misses may update the residual-gap record but cannot authorize a
paper-specific patch during P6.

## Skeptical Plan Audit

Revised verdict after independent review rounds 1 through 3 rejected earlier
versions and the round-4 contradiction/matrix repair: `PASS`.

The plan uses the correct incremental baseline: the current product preserves
and reports a supplied review, while prior fresh reviews were manually
orchestrated outside the supported command. It does not yet own a fresh
two-pass scientific review or exhaustive disposition merge. Finding count,
coverage rows, JSON validity, worker agreement, and command completion are
engineering diagnostics only. Scientific regression has separate frozen
family-level recall and overclaim thresholds plus a frozen scorer/reference.
Manifest-scoped source receipts and contamination checks are mandatory. OS
filesystem isolation is recorded as a capability and may be absent for an
API-backed internal worker; the result must not claim hostile-worker isolation
in that case. Runtime and unresolved mathematical verdicts are schema-enforced
as `not_checked`. Stop conditions separate worker/adapter invalidity from
candidate scientific failure.

The independent review must reject this plan if any phase requires a
development-paper-specific modification, fixture, token, expected value, or
answer-key-derived prompt. It must not reject paper-agnostic failure classes
merely because they were learned during development; the user's explicit goal
is to generalize those lessons.

Round-4 acceptance basis: the plan is target-neutral, the worker route is
feasible without making an OS-isolation claim, the evidence-class matrix is
exhaustive, red-team dispositions are one-to-one, scientific scoring is frozen
before evaluation, and the dependency order prevents regression answers from
entering implementation or synthetic tests.

The first post-implementation independent code review rejected the proposed
v10 freeze before any evaluation worker launch. It reproduced an exact-bound-
discovery substitution defect and also found generic weaknesses in two-sided
source evidence, run-contract integrity, contamination classification, crash
recovery, empty-ledger handling, and reader-report preservation. The v10
evaluation was cancelled with worker launch count zero. The same generic
implementation was visibly repaired, the synthetic suite was expanded with
those negative controls, and the focused surface passed 63 tests before a new
independent review. No development-paper identifier or expected finding was
introduced by the repair.

The second post-implementation review rejected the next freeze before worker
launch because contamination classification still treated ordinary
`benchmark/results` or `reference/results` paths as evaluation material,
finding objects could carry undeclared claim fields outside the evidence-class
matrix, and rebinding after completed ingest regressed the run lifecycle. The
generic owners were repaired by narrowing contextual contamination terms,
closing the finding schema to declared fields, and preserving completed state
during idempotent rebind. These are engineering-validity repairs; no
development-paper identifier, finding, or expected value entered production or
synthetic tests.

The third post-implementation review rejected another prelaunch freeze because
worker receipts could carry undeclared capability claims into the reader
report, while rejected finding records lost material evidence fields in that
report. The generic repair closes worker receipts to the declared schema and
uses one full scientific-record renderer for final, narrowed, and rejected
findings. Focused negative tests cover injected isolation/execution/
independence claims and field-complete rendering of a rejected mathematical
finding. No evaluation worker was launched before this repair.

The fourth post-implementation review found a remaining contamination-boundary
bypass for path-level `prior_review`, `answer_key`, review-ledger, and
evaluation files, plus a corpus-root symlink check that resolved the link
before rejecting it. The repair checks normalized path components and explicit
ledger patterns while retaining ordinary benchmark/reference result files,
and rejects symlink roots before resolution. No worker was launched before
these boundary repairs.

The local run-contract digest is an integrity check within the trusted run
directory, not an external hostile-tamper root: a trusted operator who rewrites
both manifests can redefine mutable metadata. The workflow therefore does not
use that digest to claim immutable custody or hostile-worker security; source
blindness, author-code nonexecution, and scientific validity remain governed by
the manifest, worker receipts, and explicit nonclaims.

The fifth review also identified open coverage-row fields that could carry
worker-authored completeness claims into the merged ledger. Coverage rows now
accept only `family`, `status`, and `reason`, with a focused negative test.
