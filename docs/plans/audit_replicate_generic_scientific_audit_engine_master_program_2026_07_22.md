# Audit-Replicate Generic Scientific Audit Engine Master Program

Date: 2026-07-22  
Lane: `audit_replicate_controller` only  
Milestone: `arc_milestone_20_generic_scientific_audit_engine`  
Status: `reviewed_execution_active`  
Result ledger: `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22_result.md`

## Mission Delta

The lane mission remains:

```text
paper plus public or package-local evidence
-> exact replication where evidence permits
-> otherwise strongest defensible reconstruction and true-blocker certificate
```

The missing capability is not another artifact validator. The controller can
already preserve provenance, execute a reviewed typed recipe, validate a run,
and render a report. It cannot yet derive a sufficiently rich scientific audit
from a raw paper/code corpus. In particular, it does not construct a
paper-specific claim/experiment graph, relate that graph to code/data/artifact
structure, derive evidence obligations and discrepancy hypotheses, or turn an
adjudicated finding ledger into a reviewed recipe without a human first writing
the recipe.

This program builds that missing scientific middle:

```text
raw paper/code corpus
-> normalized corpus
-> paper claim and experiment graph
-> code, data, and artifact graph
-> source-derived evidence obligations
-> discrepancy hypotheses
-> orthogonal specialist reviews
-> smallest discriminating diagnostics
-> adjudicated findings
-> reviewed recipe
-> existing runtime, reconstruction, and report workflow
```

Corenflos is a development regression because its historical answer key is now
known. It may expose generic defect classes and test scoring, but no Corenflos
identifier, path, expected answer, or source-specific detector may enter
production logic. A separate validation paper and a later held-out paper are
required before any broader capability statement.

## Research Intent Ledger

| Field | Predeclared contract |
| --- | --- |
| Main question | Can paper-neutral source structure generate scientific evidence obligations and findings that materially improve defect recall over the current fixed-checklist blind review? |
| Mechanism under test | Typed paper/code graphs, mismatch-derived obligations, orthogonal specialist roles, bounded worker-envelope repair, and an adjudication-to-recipe bridge. |
| Exact baseline | The frozen Corenflos v2 blind result: 11 retained findings, valid scientific recall `not_established`, 12 fixed families, 39 fixed mechanisms, and no author-code runtime. |
| Primary engineering criterion | Every new artifact has deterministic validation, provenance binding, negative tests, and no paper-specific production rule. |
| Development criterion | A frozen structured Corenflos reference scorer maps actual candidate findings to explicit reference families and reports precision/recall as development evidence only. |
| Validation criterion | A predeclared separate paper is scored against a frozen reference not available to discovery workers; results are reported with mapping evidence and uncertainty/limits. |
| Held-out criterion | A fresh paper not used for prompt, ontology, schema, fixture, or repair development completes the same pipeline under a frozen version. |
| Promotion veto | Candidate-reference mapping is non-reproducible; answer-key leakage occurs; a paper-specific rule enters production; source-only evidence is described as runtime proof; or a synthetic fixture is used as scientific recall evidence. |
| Continuation veto | Corrupt/mutable corpus; invalid baseline/reference; graph or scorer cannot be validated deterministically; a required external/private/runtime action lacks authority; or a repair would change the scientific question. |
| Repair trigger | Schema mismatch, missed source relation, worker envelope defect, false-positive obligation, bridge incompleteness, or failed focused test whose fix stays paper-neutral. |
| Explanatory diagnostics | Artifact counts, graph node/edge counts, checklist completion, inspected-file counts, prompt size, per-family counts, and source-search coverage. |
| Forbidden conclusion | Universal audit, arbitrary-paper replication, autonomous scientific truth, runtime correctness from source review, product readiness, provider independence, or superiority from one paper. |

## Default And Assumption Audit

| Choice | Provenance | Status | Failure mode | Earliest diagnostic |
| --- | --- | --- | --- | --- |
| Corenflos as development paper | Existing repeated audit and BayesFilter reference | development baseline | memorization or paper-specific overfit | reject production strings/paths and require separate validation/held-out papers |
| Existing 12-family/39-mechanism ontology | Current `blind_review.py` | baseline, not promotion criterion | correlated blind spots and checklist substitution | compare graph-derived obligations with checklist-only findings |
| Deterministic static extraction first | Current L2 producer and source diagnostics | convenience baseline | shallow text heuristics omit scientific relations | retain unresolved nodes and require specialist review rather than asserting completeness |
| Source-only initial diagnostics | Corenflos v2 authority boundary | reviewed default for development | code consequences remain unmeasured | evidence classes forbid runtime verdicts without execution receipts |
| Exact normalized matching plus explicit aliases in scorer | Need for reproducibility | hypothesis | semantic paraphrases score as misses or broad aliases inflate recall | store every candidate-reference mapping and adjudication reason |
| One discovery and one red-team worker | Current blind workflow | rejected as sufficient | shared ontology creates correlated omissions | introduce orthogonal role packets with disjoint primary questions |
| Envelope-only repair | Corenflos v2 worker defects | reviewed default | repair silently changes scientific content | whitelist structural operations and hash pre/post semantic payload |
| Existing recipe executor and report path | Milestones 17-19 | accepted engineering substrate | new parallel workflow forks authority | bridge into existing `audit_scientific_review.v1` and recipe v2 validators |

No inherited prompt, threshold, alias, or paper selection becomes a default
merely because it worked once. Validation thresholds will be frozen before the
validation answer key is inspected. Held-out thresholds will inherit the
validation contract unchanged.

## Evidence Ledgers

The result record keeps three non-transferable ledgers:

1. Engineering correctness: schema validation, deterministic output, negative
   tests, provenance, restart, and integration.
2. Scientific audit validity: source support, mathematical target/computed
   distinctions, diagnostic roles, false positives, omissions, and reference
   mappings.
3. Capability interpretation: development, validation, held-out, provider, and
   runtime boundaries.

A pass in one ledger cannot close another.

## Execution Runbook And Repair Loop

### Shared-worktree provenance guard

This Audit-Replicate lane has one owner. Root-agent work, recovery work, and
packet-review subagents are one execution lane even when their writes are not
present in the current turn's in-memory journal. Therefore an unjournaled
same-lane change is owned recovery state by default, not evidence of another
writer.

At session start, capture dirty paths and hashes to detect stale inputs and
content drift. Hashes, dirty status, modification times, and `git diff` must
never be used to infer actor identity. A turn-local edit journal is useful for
restart bookkeeping only; absence from that journal has no provenance value.

On an unexpected same-lane change:

```text
adopt_as_lane_owned_recovery_state
-> reread_changed_content_and_dependencies
-> validate_against_current_plan_and_tests
-> reconcile_or_repair
-> continue
```

Stop for concurrent interference only with positive evidence of an independent
writer, such as an explicitly declared second owner of the same lane, a live
separate process known to write the same files, or a file changing inside an
immediate pre-write/post-write critical section while no authorized lane action
or subagent can explain it. `not_in_current_journal` is explicitly forbidden as
positive evidence.

Declared other-lane paths remain out of scope. For this execution, the BGS
readability/reconstruction tree under `docs/AIpostdoc/finalBGS/` and its BGS
plan artifacts must be preserved and ignored unless the user changes scope.

For each phase:

```text
verify entry evidence
-> record phase evidence contract in the result ledger
-> implement the smallest complete vertical slice
-> run focused positive and negative checks
-> classify failure
   -> engineering defect: patch same phase and rerun focused checks
   -> candidate scientific miss: preserve result and continue to planned repair
   -> invalid baseline/corpus/target: continuation veto and stop
   -> permission boundary: preserve ready artifact and request authority
-> append decision, manifest fields, nonclaims, and handoff
-> verify next-phase entry conditions
-> continue
```

Repair is limited to the phase contract. A repair may improve generic schema,
extraction, role separation, validation, or evidence binding. It may not add a
paper-specific detector, expose a reference answer to a blind worker, weaken a
veto, relabel explanatory evidence as promotion evidence, mutate retrieved
originals, or retry a scientific run after unblinding under the same
evaluation label.

Short local CPU checks, source-only fixture generation, and test execution may
run under the academic profile. Network, paid provider/model use, GPU, author
code/model execution, private/paywalled evidence, publication, commit/push,
destructive action, and claim/default/product promotion remain outside this
program's implicit authority.

## Phase 0: Reopen Control And Freeze Baseline

Objective: replace the stale Milestone 19 terminal frontier with a truthful
Milestone 20 execution frontier and freeze the existing development evidence.

Entry conditions:

- lane mission validator accepts Milestone 19 state;
- Corenflos v2 result records recall as `not_established`;
- unrelated worktree changes are identified and preserved.

Required artifacts:

- this master program and consolidated result ledger;
- Milestone 20 rows in lane mission control, state, and milestones;
- baseline registry containing source artifact paths, hashes when durable, and
  explicit scientific limits.

Checks:

- lane mission validator;
- JSON parse and path checks;
- `git diff --check` on touched files.

Evidence contract: this phase establishes truthful scope and restart state
only. It is not scientific progress or recall evidence.

Repair trigger: validator inconsistency or stale claim. Continuation veto:
baseline cannot be identified without modifying historical evidence.

Forbidden claims/actions: do not edit broader AI Postdoc mission control; do
not rewrite historical Corenflos results; do not claim the old 6/17 score for
v2.

Handoff: Milestone 20 is active at Phase 1 and the baseline registry validates.

## Phase 1: Structured Reference And Deterministic Scorer

Objective: make scientific recall/precision measurable without copying an old
status partition.

Entry conditions: Phase 0 passes; reference material is isolated from blind
worker packets.

Required artifacts:

- `audit_scientific_reference.v1` schema and validator;
- `audit_scientific_candidate.v1` projection from blind findings;
- deterministic scorer with explicit candidate-to-reference mapping rows,
  duplicate controls, partial-match status, false-positive rows, and unmatched
  reference rows;
- CLI surface for validation/scoring;
- generic fixtures plus a frozen Corenflos development reference outside
  production source.

Checks:

- exact, alias, partial, duplicate, false-positive, malformed-reference, and
  leakage-boundary tests;
- repeated scoring is byte-stable;
- no candidate can satisfy two references unless the reference explicitly
  permits it;
- reported totals recompute from mapping rows.

Evidence contract: scorer correctness is engineering evidence. A Corenflos
score is development evidence; it is not validation or held-out evidence.

Repair trigger: ambiguous mapping, unstable totals, or overbroad aliases.
Continuation veto: no defensible reference-family definition or reference was
authored after exposure without recording that limitation.

Forbidden claims/actions: no semantic model may silently decide matches; no
post-score edits to reference aliases under the same evaluation version; no
threshold promotion.

Handoff: actual v2 finding rows can be scored against explicit references and
every score is auditable from mapping rows.

## Phase 2: Corpus Normalization And Source Graph Substrate

Objective: produce a deterministic, language-neutral corpus substrate rather
than asking workers to reason directly over an unstructured file list.

Entry conditions: Phase 1 scorer is valid.

Required artifacts:

- normalized document/source units with paths, hashes, language/kind,
  line/page spans, headings/symbols, entrypoint/import/include/call/read/write
  relations where statically observable, and unresolved-relation rows;
- graph schema/validator and CLI producer;
- Python, Matlab/Octave, R, Julia, shell, TeX/Markdown, config, tabular-data,
  and unknown-language fixtures.

Checks:

- deterministic IDs and byte-stable serialization;
- paths cannot escape the corpus;
- unsupported languages remain explicit rather than disappearing;
- malformed and dangling edges fail validation;
- original corpus bytes remain unchanged.

Evidence contract: graph presence is engineering substrate, not evidence that
the paper or code has been understood.

Repair trigger: missed generic relation or incorrect language classification.
Continuation veto: normalized output cannot be bound to immutable source
hashes.

Forbidden claims/actions: no execution; no correctness inference from syntax;
no paper-specific filenames or regexes.

Handoff: downstream graph builders consume one validated normalized corpus.

## Phase 3: Paper Claim And Experiment Graph

Objective: represent the paper's asserted targets, mathematical objects,
assumptions, algorithms, experiments, figures/tables, comparisons, and
uncertainty claims with source anchors and explicit unresolved fields.

Entry conditions: normalized paper units exist and validate.

Required artifacts:

- typed claim, equation/objective, assumption, algorithm-step, experiment,
  result, and claim-to-evidence nodes;
- relations for depends-on, computed-by, evaluated-by, reported-in,
  compared-with, conditioned-on, and scoped-by;
- deterministic candidate extraction plus specialist-fillable unresolved rows.

Checks:

- every asserted node has a source anchor;
- target and computed objects are separate node types;
- empirical comparisons bind baselines, budgets, and uncertainty when stated;
- unresolved extraction is not emitted as a fact;
- paper-neutral fixtures cover index/timing, derivative, normalization,
  baseline, and output-assembly ambiguities.

Evidence contract: deterministic candidates nominate review obligations; they
do not establish mathematical correctness.

Repair trigger: node conflation, missing source anchor, or unsupported factual
promotion. Continuation veto: paper text is unavailable or structurally
unreadable and no stable access/blocker record exists.

Forbidden claims/actions: do not infer theorem scope or equation equivalence
from keyword proximity alone.

Handoff: the paper graph exposes explicit target, experiment, and evidence
surfaces for alignment.

## Phase 4: Code, Data, And Artifact Graph

Objective: represent what the supplied package actually computes, reads,
writes, configures, tests, and exposes across supported languages.

Entry conditions: normalized code/data units exist and validate.

Required artifacts:

- symbol/function/script/config/data/artifact/test/dependency nodes;
- imports/includes/calls, parameter/default, state-flow, read/write,
  generated-by, test-covers, and entrypoint relations;
- static uncertainty and dynamic-diagnostic-needed annotations.

Checks:

- multi-language fixtures and cross-file edges;
- first-observation/index, state transport, parameter/default,
  output-directory, experiment binding, and result-assembly examples;
- static analysis never emits runtime success/failure;
- unresolved dynamic dispatch is retained explicitly.

Evidence contract: static code facts may support source-proven findings;
runtime consequences remain `runtime_required` unless separately executed.

Repair trigger: generic relation omitted or false source fact emitted.
Continuation veto: code bytes are missing for an asserted package route and
the absence is not represented as a source gap.

Forbidden claims/actions: no author-code execution, dependency installation,
or inferred numerical consequence.

Handoff: paper and package graphs are independently valid and source-bound.

## Phase 5: Evidence Obligations And Discrepancy Hypotheses

Objective: derive paper-specific questions from graph alignment rather than
from checklist completion.

Entry conditions: Phases 3 and 4 validate.

Required artifacts:

- alignment candidates and typed mismatches;
- obligations for missing implementation, changed objective/derivative,
  normalization, timing/indexing, state transport, defaults/protocol,
  data/artifact provenance, output assembly, baseline fairness, uncertainty,
  tests/failure paths, and documentation/entrypoint closure;
- diagnostic role for every proposed check: promotion criterion, promotion
  veto, continuation veto, repair trigger, or explanatory only;
- ranked discrepancy hypotheses with source support, falsifier, cheapest
  discriminating diagnostic, and nonclaim boundary.

Checks:

- obligations cite graph node/edge IDs and source anchors;
- no obligation is generated solely because a fixed checklist row exists;
- contradiction and missing-edge fixtures generate expected generic
  obligations;
- absent evidence yields a question, not a defect verdict.

Evidence contract: an obligation is a question requiring adjudication. It is
not a finding until source or runtime evidence closes its stated test.

Repair trigger: false-positive obligation or missing mismatch family.
Continuation veto: graph ambiguity prevents a bounded discriminating question.

Forbidden claims/actions: no gap becomes a paper error without target-versus-
computed evidence; no runtime diagnostic is silently upgraded to proof.

Handoff: specialist work is driven by source-derived obligations plus a small
stable safety checklist.

## Phase 6: Orthogonal Specialist Review Packets

Objective: reduce correlated blind spots by assigning genuinely different
primary questions and required evidence, not the same ontology under different
role names.

Entry conditions: obligation ledger validates.

Required artifacts:

- paper/mathematics specialist packet;
- code/state/control-flow specialist packet;
- experiment/data/statistics specialist packet;
- reproducibility/package specialist packet;
- adversarial adjudicator packet that receives candidate findings only after
  discovery packets close;
- packet budget, source boundary, receipts, and contamination checks.

Checks:

- role instructions and required outputs differ structurally;
- all obligations have at least one owner and material cross-boundary
  obligations have two owners;
- no packet exposes development references or prior answer keys;
- source anchors and evidence classes remain mandatory.

Evidence contract: packet coverage is explanatory. Only validated worker
evidence and adjudication can create findings.

Repair trigger: uncovered obligation or substantively duplicated roles.
Continuation veto: source disclosure or provider boundary is not authorized.

Forbidden claims/actions: worker output is not truth or human approval; no
fresh external worker launch under local-only authority.

Handoff: packets can be exported for fresh workers and their expected output
schemas are frozen.

## Phase 7: Typed Worker Adapter And Bounded Envelope Repair

Objective: ingest imperfect worker envelopes without silently repairing their
science.

Entry conditions: specialist request/response schemas are frozen.

Required artifacts:

- provider-neutral typed adapter;
- repair whitelist limited to missing reproducible hashes, canonical ID
  qualification, list/object envelope normalization where lossless, and other
  predeclared structural operations;
- pre/post hashes, repair operations, rejection reason, and semantic-change
  veto;
- restart-safe ingestion.

Checks:

- valid response round trip;
- each allowed structural repair;
- unknown fields, missing scientific content, changed verdict/evidence,
  invented anchors, and ambiguous conversion reject;
- repair is idempotent and deterministic.

Evidence contract: accepted repair proves envelope compatibility only, not
scientific validity.

Repair trigger: a generic lossless envelope variant. Continuation veto:
scientific content would have to be invented or reinterpreted.

Forbidden claims/actions: no prompt redesign after seeing held-out answers; no
repair of mathematical conclusions, severity, findings, or source support.

Handoff: specialist results validate or fail with an auditable repair receipt.

## Phase 8: Adjudication And Reviewed-Recipe Bridge

Objective: connect the currently disconnected blind/scientific-review and
recipe workflows.

Entry conditions: validated specialist results and source graphs exist.

Required artifacts:

- deterministic merged finding ledger with support/reject/narrow/duplicate
  dispositions;
- diagnostic-plan and true-blocker candidate rows;
- bridge to `audit_scientific_review.v1` and existing recipe v2 compilation;
- explicit human/reviewer authority fields for scientific decisions that
  deterministic evidence cannot close;
- resume and parent-provenance paths.

Checks:

- every reviewed-recipe item traces to graph, obligation, finding, and
  adjudication IDs;
- unsupported or source-gap findings cannot become runtime steps without a
  diagnostic contract;
- rejected findings disappear from claims but remain in history;
- existing reviewed-recipe validation and run paths remain unchanged.

Evidence contract: the bridge removes manual transcription. It does not give
unreviewed generated content scientific authority.

Repair trigger: missing trace or incompatible but generically representable
recipe field. Continuation veto: a recipe requires scientific facts not in the
adjudicated ledger.

Forbidden claims/actions: no second executor; no bypass of recipe validation,
runtime opt-in, exact-object authority, or true-blocker review.

Handoff: one validated command path can prepare, ingest, adjudicate, compile,
and hand off to the existing workflow.

## Phase 9: Integrated CLI, Restart, And Report

Objective: expose the scientific middle as a coherent resumable controller
surface.

Entry conditions: Phases 1-8 pass focused tests.

Required artifacts:

- prepare/status/validate/score/compile commands under `audit-replicate`;
- stable run manifest and stage state;
- human-readable audit report separating findings, hypotheses, runtime-needed
  checks, source gaps, and nonclaims;
- compatibility path for existing blind-review artifacts.

Checks:

- fresh prepare, interrupted resume, invalid-stage rejection, tamper detection,
  and deterministic rebuild;
- full affected Audit-Replicate test surface;
- clean source compile and `git diff --check`.

Evidence contract: an integrated local run proves engineering flow, not
scientific recall or arbitrary-paper replication.

Repair trigger: state, CLI, or report integration failure. Continuation veto:
integration would fork the existing workflow or weaken evidence authority.

Forbidden claims/actions: “one command” may describe orchestration only after
the command exists; external worker or runtime stages must remain explicit.

Handoff: frozen engine version is ready for development regression.

## Phase 10: Corenflos Development Regression

Objective: measure whether the generic engine improves the known development
case without introducing source-specific logic.

Entry conditions: engine version, prompts, scorer, and Corenflos reference are
frozen; production source passes paper-specific-string checks.

Required artifacts:

- fresh absent run directory;
- blind specialist receipts;
- scored mapping ledger, false-positive analysis, missed-reference analysis,
  and comparison with v2 baseline;
- post-run red-team note.

Checks:

- no answer-key contamination;
- every mapped family cites candidate and reference evidence;
- high/critical false positives are separately adjudicated;
- descriptive differences are not called statistically superior.

Evidence contract: this is development-regression evidence only. Improved
recall nominates the design for validation; it does not establish genericity.

Repair trigger: generic defect class exposed by a miss, followed by a new
engine version and a clearly labeled development iteration. Continuation veto:
answer-key exposure to workers or corpus invalidity.

Forbidden claims/actions: no held-out language; no paper-specific repair; no
author-code runtime without separate authority.

Handoff: validation protocol and thresholds are frozen before opening the
validation reference.

## Phase 10c: MathDevMCP Sidecar Development Probe

Objective: test whether a version-pinned MathDevMCP sidecar exposes
source-anchored mathematical, semantic, and code-operation relations that the
v3 generic engine missed, before adding any cross-repository adapter.

Entry conditions: the v3 Corenflos development score and 17-family reference
remain unchanged; validation and held-out references remain unopened; the
MathDevMCP checkout is clean and its exact commit is recorded.

Research question: can MathDevMCP's deterministic document semantics and
Python AST operation graphs supply paper-neutral candidate substrate for the
missed covariance, batched termination, output assembly, first-observation
indexing, state transport, finite-epsilon claim-status, and theorem-variant
scope families?

Exact comparator: the accepted v3 development result at `0/17` exact, `1/17`
partial, `16/17` missed, with one of eight projected candidates mapped. The
historical reviewed-v2 score at `10/17` exact is context, not the comparator
for sidecar promotion.

Defaults and assumptions:

| Choice | Provenance/status | Failure mode | Early diagnostic |
| --- | --- | --- | --- |
| MathDevMCP commit `655a9efeb338d56c11f287dbd8eb2a4bfe19c470` | clean local sidecar candidate | a moving neighboring checkout makes results irreproducible | bind every artifact to commit and input hashes |
| all retained author-package Python files | paper-neutral corpus policy | selecting only known defect files leaks the development answer | enumerate every `.py` file deterministically |
| two retained paper/supplement text extracts | existing frozen corpus evidence | parser text can distort equations | retain parser-candidate status and page/line anchors |
| `specialist_policy=none` and no author-code execution | smallest static diagnostic | static structure cannot establish runtime behavior | preserve static-only nonclaims and runtime-needed obligations |
| no Lean, Sage, or symbolic proof route in the first probe | convenience baseline | mathematical equality remains unresolved | use only after a localized closed obligation exists |

Required artifacts:

- immutable MathDevMCP applied-math audit artifact over both retained text
  extracts and all retained author-package Python files;
- one AST-operation graph per Python file, with source hashes and sidecar
  commit binding;
- a probe manifest recording command, environment, CPU/GPU status, input
  inventory, tool commit, wall time, output paths, and nonclaims;
- a candidate-yield table for each missed family stating whether the sidecar
  exposes the required source objects and relations without using a
  paper-specific production rule;
- a decision to reject the sidecar, repair the probe, or implement a narrow
  DynareMCP-owned JSON adapter.

Primary pass criterion: at least one previously missed critical family must
have a reconstructable source-anchored candidate relation that v3 did not
represent, and no candidate may be promoted from diagnostic output to a
finding. This is a feasibility gate, not the development promotion threshold.

Adapter implementation criterion: implement an adapter only if the probe
shows useful substrate in at least three distinct generic relation classes
among numeric/default identity, control-flow termination, temporal/state
ordering, aggregation/output assembly, claim qualification, and theorem
scope. After implementation, the unchanged 17-family scorer remains the only
development promotion screen: at least 15 exact and every critical family
exact, as already frozen for Phase 10.

Vetoes:

- MathDevMCP output lacks source/hash reconstruction;
- a paper-specific identifier, reference alias, or known answer enters
  production extraction or adapter logic;
- sidecar `confirmed_defect` or semantic tension is treated as an adjudicated
  Audit-Replicate finding;
- a neighboring checkout becomes a mandatory import for clean-checkout use;
- static code evidence is described as runtime proof;
- validation or held-out material is opened before a new development version
  passes the unchanged threshold.

Explanatory diagnostics only: tool availability, equation/profile/AST node
counts, keyword hits, file counts, parsing success, and raw candidate counts.

What will not be concluded even if the probe passes: generic scientific
recall, mathematical correctness, code equivalence, runtime correctness,
validation or held-out generalization, provider independence, product
readiness, or universal paper replication.

Repair trigger: missing but generically representable source coordinates,
operation kinds, function/control-flow ownership, or semantic relation fields.
Continuation veto: source corruption, answer-key leakage into extraction, or
an adapter that cannot be made optional and clean-checkout reproducible.

Handoff: either reject MathDevMCP for this frontier with measured reasons, or
freeze a sidecar artifact schema and implement the smallest DynareMCP-owned
adapter before a fresh versioned development run.

Execution status: `complete_with_limits`. The DynareMCP-owned sidecar passed
its engineering feasibility gate after precision and dependency-identity
repairs. Its 24 final questions expose useful generic termination,
state-source, and returned-gradient relations, while 64 unauthenticated
equation/code pair diagnostics are retained but withheld from candidate
projection. The explanatory frozen-reference mapping (`2/17` exact, `2/17`
partial) is not adjudicated recall and does not clear the development gate.
The governing result is
`docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24_result.md`.

Next handoff: group repeated questions, adapt the useful sidecar rows into the
existing obligation and specialist route, and create a fresh versioned
development run under the unchanged reference, scorer, and promotion
threshold. Validation and held-out work remain blocked.

## Phase 10e: Generic Consequence Relations And Absence Questions

Status: `complete_with_limits_terminal_development_rejection`. The terminal
v8e measurement scored `1 exact / 1 partial / 15 missed`, with eight critical
families not exact. It did not improve grouped v6 (`1 / 2 / 14`). Validation
and held-out work remain blocked, and no automatic Corenflos repair successor
is authorized. Any future attempt requires explicit scope for a different
architecture and should use a bounded end-to-end scientific audit rather than
another packet-completion loop.

Research intent ledger:

| Field | Phase 10e contract |
| --- | --- |
| Main question | Can paper-neutral, source-anchored static relations and explicit missing-operation/artifact questions expose reviewable target/computed/consequence chains that the v6 node-only representation missed? |
| Candidate mechanism | Typed Python relations connect definitions, calls, returns, assignments, control predicates, and writes; paper-declared targets with no compatible code surface create explicit absence questions rather than silent empty candidate lists. |
| Expected failure mode | Generic extraction may create high-volume syntactic noise, infer consequences that require runtime evidence, or optimize wording to the exposed Corenflos reference instead of improving scientific review substrate. |
| Promotion criterion | The unchanged frozen scorer reports at least 15/17 exact families and every critical family exact after fresh source-bound specialist adjudication. |
| Promotion veto | Any critical family is not exact, any candidate lacks source support, or scorer mapping is ambiguous. |
| Continuation veto | Reference leakage, Corenflos-specific production logic, reference/scorer/alias/threshold mutation, invalid physical source span, invalid packet/result, semantic adapter mutation, nondeterministic scientific artifacts, or authority overclaim. |
| Repair trigger | Generic fixtures or development misses show an unrepresented source relation or absence class that can be added without paper-specific identifiers or answer wording. |
| Explanatory diagnostics | Relation counts, relation-type counts, absence-question counts, selected/deferred counts, supported candidates, and mapped candidates. |
| Must not be concluded | Runtime correctness, complete recall, validation or held-out generalization, arbitrary-paper capability, default readiness, or product readiness. |

Skeptical plan audit: `PASS_WITH_EARLY_STOP_AND_UNCHANGED_GATE`. The v6
result is the exact development baseline. The `15/17` threshold is deliberately
stringent and is not evidence that 15 exposed families should be encoded in
production logic; it remains only a nomination screen for opening a separately
frozen validation case. Corenflos has been used repeatedly, so another repair is
allowed only for the generic defect already exposed by v6: isolated nodes and
empty candidate lists do not represent consequence-bearing relations or the
searched absence of a required operation/artifact. Scorer aliases remain a
mapping diagnostic and cannot turn an unsupported row into a finding.

Default and assumption audit:

| Choice | Provenance/status | Failure mode | Earliest diagnostic |
| --- | --- | --- | --- |
| Python AST as the first relation source | Existing paper-neutral source graph; reviewed default for static Python structure only | Dynamic dispatch and runtime values are not captured | Generic fixture with definition, call, assignment, return, predicate, and write relations plus explicit static-only labels |
| Existing lexical paper/code alignment | V6 baseline; convenience nomination mechanism | Nearby vocabulary can create false equivalence | Negative fixture with unrelated same-token code and specialist-question authority preserved |
| Absence means absent from the bound graph inventory only | Repository evidence-authority rule; reviewed default | Public/private/historical artifacts could be overclaimed absent | Validator and packet language require searched-surface provenance and supplied-corpus nonclaim |
| Existing queue limit of 12 per kind | Inherited reviewed default | New absence categories could crowd out ordinary or sidecar obligations | Coverage-category test requires each new absence class to be represented before priority fill |
| Frozen reference, aliases, scorer, and promotion threshold | Phase 10 development contract | Changing them after v6 would make improvement uninterpretable | Pre/post hashes and byte-identical repeated scoring |

Evidence contract and execution order:

1. Implement only typed, source-anchored static relations and relation context;
   no source text may be converted directly into a verdict or consequence.
2. Generate explicit absence obligations only when a paper candidate type has
   no compatible code node in the complete bound code graph. Record searched
   candidate types, graph binding, and supplied-corpus nonclaim.
3. Add generic positive, negative, tamper, determinism, and source-bound tests.
   Early stop: if these fixtures do not prove auditable relation/absence
   substrate without authority promotion, do not launch another development
   rerun.
4. Run the focused Audit-Replicate suite, both mission validators, compilation,
   leakage scan, and diff hygiene check before any fresh corpus preparation.
5. Prepare two new absent versioned run directories and require byte identity
   for source graph, paper graph, code graph, optional sidecar, obligations, and
   packets. Mechanically validate every physical source span before review.
6. Launch four fresh packet-only specialists. Validate every result and grouped
   member disposition; adapt envelopes losslessly only; adjudicate without vote.
7. Freeze adjudication and candidate bytes before opening the unchanged
   development reference, score twice, and require byte identity.
8. Keep validation and held-out work blocked unless the unchanged promotion
   gate passes. A failed candidate triggers either another clearly generic
   repair or a stop/reassessment of the exposed development loop; it does not
   reject the overall research direction.

Pre-mortem: the run could appear to pass because reviewers repeat obligation
language that happens to overlap frozen aliases; source support and adjudicated
target/computed/consequence equality therefore remain primary. It could fail
because static AST relations cannot establish dynamic dispatch or numerical
effect, not because the scientific idea is false; those rows must remain
`runtime_required` or `source_gap`. The cheapest distinguishing diagnostic is
the generic fixture and source-bound packet audit before the Corenflos rerun.

Planned result artifact:
`docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22_result.md`.

## Phase 11: Validation And Held-Out Evaluation

Objective: test generalization outside the development paper.

Entry conditions: validation and held-out selections, source boundaries,
reference-authoring separation, thresholds, budgets, and stop rules are frozen.

Required artifacts:

- one separate validation result;
- one later held-out result under an unchanged engine/prompt/scorer version;
- mapping tables, false-positive analysis, uncertainty/limitations, and
  engineering/scientific/capability decision tables.

Checks:

- no validation/held-out answer key reaches discovery workers;
- no post-unblinding repair is counted under the original version;
- runtime and source-only findings remain distinct;
- a weak validation result rejects promotion but triggers generic diagnosis;
  it does not by itself invalidate the research direction.

Evidence contract: two papers cannot prove universal capability. They can
support a bounded claim for the tested domains and evidence classes.

Repair trigger: after the frozen evaluation closes, generic failure analysis
may start a new version. Continuation veto: leakage, invalid reference, missing
required diagnostics, or unauthorized provider/runtime action.

Forbidden claims/actions: no universal, product-ready, or statistically
superior language; no evaluation retry under the same label.

Handoff: proceed to closure if evidence supports a bounded capability, or
record precise gaps and the next smallest discriminating repair.

## Phase 12: Ownership Refactor And Mission Re-Audit

Objective: stabilize ownership boundaries after the scientific interfaces are
proven and audit the repository against the lane mission again.

Entry conditions: interface ownership from Phases 1-9 is stable; development
and evaluation limits are recorded.

Required artifacts:

- focused modules for references/scoring, corpus/graphs, obligations,
  specialist packets/adapters, adjudication/bridge, and orchestration;
- compatibility exports from existing modules where needed;
- final consolidated result and remaining-gap ledger;
- lane mission-control terminal or next-frontier state.

Checks:

- no large mechanical rewrite before behavior is covered;
- full Audit-Replicate tests and validators;
- mission audit verifies the advertised command against actual behavior;
- clean-checkout reproducibility remains unclaimed until commit authority and
  a clean-checkout test exist.

Evidence contract: maintainability and tests support engineering confidence;
they do not substitute for validation/held-out scientific evidence.

Repair trigger: ownership cycle, compatibility regression, or stale mission
claim. Continuation veto: refactor would overwrite unrelated worktree changes.

Forbidden claims/actions: no commit/push, publication, product promotion, or
historical-artifact rewrite without separate authority.

Handoff: close as one of `bounded_scientific_audit_engine_validated`,
`engineering_complete_scientific_validation_pending`, or
`blocked_with_named_evidence_requirement`.

## Skeptical Pre-Execution Audit

Verdict: `PASS_AFTER_REVISION`.

Material defects found and repaired before execution:

1. Wrong initial order: building more prompts before a reference/scorer would
   repeat the Corenflos v2 bookkeeping failure. Reference/scorer is now first.
2. Proxy promotion risk: checklist completion, graph counts, inspected-file
   counts, and synthetic fixtures are explicitly explanatory/engineering only.
3. Baseline ambiguity: the prior `6/17` partition is not accepted as a v2
   score. The baseline is 11 retained findings with recall `not_established`.
4. Correlated reviewers: discovery/red-team sharing one ontology is no longer
   the target architecture; orthogonal primary questions are required.
5. Leakage risk: Corenflos is development only, references are isolated, and
   validation/held-out versions freeze before unblinding.
6. Runtime overclaim: source facts, runtime-required hypotheses, and executed
   diagnostics are separate evidence classes.
7. Workflow fork risk: the new bridge must compile into the existing reviewed
   recipe and executor, not create another authority path.
8. Premature refactor: large-module decomposition is last, after interface
   ownership stabilizes and tests cover behavior.
9. Missing stop conditions: continuation vetoes now distinguish invalid
   evidence/harness from repairable candidate misses.
10. Environment and authority mismatch: local short CPU work proceeds, while
    external workers, author runtime, GPU, network, publication, commit/push,
    and promotion remain explicit boundaries.

Why execution may begin: the plan now has a valid baseline, dependency-ordered
interfaces, source-to-claim evidence flow, explicit evidence classes, repair
triggers, true continuation vetoes, authority boundaries, and non-transferable
development/validation/held-out criteria. The artifacts generated by each
phase answer that phase's question and cannot by themselves promote the next
scientific claim.

## Program Completion Contract

The program is fully complete only when Phases 0-12 close or a true blocker is
recorded. Local implementation completion without fresh validation/held-out
evidence must close as:

```text
engineering_complete_scientific_validation_pending
```

The final result must include:

- command and test manifest, git commit, environment, CPU/GPU status, seeds,
  wall time where measured, artifact paths, plan path, and result path;
- decision table separating primary criterion, vetoes, uncertainty, next
  action, and nonclaims;
- inference-status table separating hard vetoes, supported ranking,
  descriptive differences, default readiness, and next evidence;
- strongest alternative explanation, overturning evidence, and weakest part
  of the evidence;
- exact open gaps after a fresh mission-level code audit.
