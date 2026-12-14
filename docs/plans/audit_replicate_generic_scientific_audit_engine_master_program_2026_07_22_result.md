# Generic Scientific Audit Engine Execution Result

Date: 2026-07-22  
Plan: `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md`  
Milestone: `arc_milestone_20_generic_scientific_audit_engine`  
Current phase: `phase_10b_generic_discovery_repair_after_development_failure`  
Status: `execution_in_progress`

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit at launch | `8976ed05` |
| Worktree | dirty; unrelated changes preserved |
| Environment | Python 3.11.15; Linux 6.6.87.2 WSL2 x86_64 |
| CPU/GPU | CPU-only local engineering checks; GPU intentionally not used |
| Random seeds | N/A for deterministic Phase 0 and Phase 1 work |
| Plan | `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md` |
| Result | this file |
| External worker launches | 0 |
| Author-code processes | 0 |
| Network/install | none |

## Skeptical Preflight

Verdict: `PASS_AFTER_REVISION`.

The original sequence would have built more review machinery before a valid
measurement contract. It was revised so the structured reference and
deterministic scorer precede graph extraction, obligation generation, worker
changes, and Corenflos reruns. Checklist completion, graph counts, synthetic
fixtures, and inspected-file counts are explanatory or engineering evidence
only. Corenflos is development evidence only. Validation and held-out evidence
must use frozen versions and isolated references.

## Phase Ledger

| Phase | Status | Primary evidence | Decision |
| --- | --- | --- | --- |
| P0 control and baseline | passed | lane validator; frozen baseline registry | Milestone 20 may execute |
| P1 reference and scorer | passed | 10 focused tests; canonical Corenflos v2 score v3 | development score valid; promotion threshold failed |
| P2 corpus normalization | passed | 6 focused tests; real 149-file graph validated | source graph only |
| P3 paper graph | passed | 4 combined semantic-graph tests; real graph validates | candidate extraction only |
| P4 code/data/artifact graph | passed | 4 combined semantic-graph tests; real graph validates | static source only |
| P5 evidence obligations | passed | 4 focused tests; full and bounded real ledgers validate | questions only |
| P6 orthogonal specialists | passed | 5 focused specialist tests; four real packets validate | internal workers only |
| P7 typed worker adapter | passed | semantic pre/post hash identity and rejection tests | envelope only |
| P8 reviewed-recipe bridge | passed | 5 adjudication/bridge tests; existing validator unchanged | review still required |
| P9 integrated CLI/restart/report | passed | 4 engine tests; fresh real run validates | awaiting specialists |
| P10 Corenflos development regression | failed development threshold; complete | four accepted receipts; conflict-preserving adjudication; frozen score | generic repair required before validation |
| P10b generic discovery repair | in progress | code-only risks, queue selection, and evaluation mapping under diagnosis | validation remains blocked |
| P11 validation and held-out | pending | pending | not started |
| P12 ownership refactor/re-audit | pending | pending | not started |

## Phase 0 Result

The previous lane state validated with zero errors at launch. The new master
program passed a ten-point skeptical audit and freezes the Corenflos v2 result
as 11 retained source-only findings with scientific recall
`not_established`. The copied historical `6/17` partition is explicitly not a
v2 score. No historical artifact was rewritten.

Phase 0 artifacts:

- `docs/AIpostdoc/audit_replicate_controller/generic_scientific_audit_engine_baseline_2026_07_22.json`
- `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md`
- this consolidated result ledger
- Milestone 20 lane-control entries

Phase 0 establishes scope and restart state only. It is not scientific recall
evidence.

## Phase 1 Result

Phase 1 implemented a paper-neutral `audit_scientific_reference.v1`, a stable
candidate projection, explicit concept mapping, conservative ambiguity rules,
byte-stable scoring, and the CLI operations `scientific-reference-validate`
and `scientific-score`. Focused tests pass `10/10`.

The actual immutable Corenflos v2 ledger was scored against the pre-existing
17-family development registry. The canonical v3 result is:

```text
exact_or_substantively_equivalent: 10 / 17
partial:                            1 / 17
missed:                             6 / 17
critical_not_exact:                5
mapped_candidates:                 7 / 11
unmatched_candidates:              4 / 11
```

The six missed families are `R01` covariance identity, `R06` batched Sinkhorn
termination, `R08` Table 1 assembly, `R09` first-observation indexing, `R12`
output-directory creation, and `R16` finite-epsilon ELBO status. `R15`
Section 5.1 protocol is partial. The frozen development threshold fails because
it required at least 15 exact families and every critical family exact.

Repair history is visible. Score v1 was rejected because one-concept alias
hits caused ambiguous cross-family stitching. The scorer was repaired with a
generic minimum-candidate-concept rule and explicit overlap sets. Score v2
passed engineering checks. A final red-team review then corrected
`false_positive_candidate` to `unmatched_candidate`, because absence from a
finite reference does not establish a false positive. Score v3 is canonical.

| Artifact | SHA-256 | Status |
| --- | --- | --- |
| scorer | `cb639adb0a1e2b83551de1f6bef0770ea5fbabd4512b2f97d93a0f23812fc565` | accepted |
| focused tests | `1db1f7b0cbf1852327649c7646fb6ff2528be19fbfaa28f14923bedf343619dd` | 10 passed |
| development reference | `1f93eac3e37a45c1e4b408a1eda3bb3a42b051f591b75ab1c74b6d8ee2e593c9` | accepted; exposed development only |
| rejected score v1 | `1b8dac5f7043e742e98df69563cfb470cc2d5ca84ea62931d0943459591edd99` | rejected ambiguity evidence |
| intermediate score v2 | `c32670cc1c9e61ece5c67e189d13ad727306bc8f216b79f9838cecdc860e844f` | accepted before terminology repair |
| canonical score v3 | `00d84a84ee46ec6fcc09acc6cf3bd76ed44c80085db05a710f168ea9c6a2f954` | accepted development evidence |

Phase 1 closes the measurement gap. It does not establish source support for
unmatched candidates, runtime behavior, validation, held-out generalization,
or generic capability.

## Phase 2 Result

Phase 2 added a deterministic mixed-corpus graph with hash-bound file rows,
language/content classification, line-anchored nodes, import/include/call/read/
write/link relations, and explicit unresolved rows for binary, undecodable,
unsupported, or syntactically invalid content. It supports Python,
Matlab/Octave, R, Julia, shell, LaTeX/Markdown, Dynare, configuration, tabular,
and unknown inputs without executing author code.

Focused tests pass `6/6`. A first real-corpus build exposed duplicate edge IDs
when the same call occurred more than once on one Python line. The repair added
AST column offsets to occurrence identity; no evidence was deduplicated or
discarded. The repaired Corenflos source graph validates against all current
corpus hashes:

| Field | Result |
| --- | --- |
| Files | 149 |
| Nodes | 643 |
| Static relations | 3,496 |
| Explicit unresolved rows | 47 |
| Python files | 90 |
| Shell files | 10 |
| Binary/unknown files | 42 |
| Graph SHA-256 | `81ad61264bd6b99e0b25ad272d5cd62d818eb4c4061068dc91c479044cabd997` |
| Author-code processes | 0 |

Graph counts are engineering diagnostics only. They do not establish that any
paper claim was understood or that any source relation is correct at runtime.

## Phases 3 And 4 Result

The paired semantic graph layer separates paper assertions from package
implementation candidates. Paper nodes may carry multiple candidate types but
are always `candidate_unreviewed` with `asserted_as_fact=false`. Code nodes
capture symbols, literal defaults, control flow, calls, data reads, artifact
writes, tests, and entrypoint candidates with `runtime_status=not_executed`.
Validators fail if either boundary is promoted.

The first focused run exposed a generic singular/plural extraction miss for
`particle` versus `particles`; that lexical repair passed. The real code graph
then exposed repeated same-line call-node ID collisions; AST column offsets
were added to preserve distinct occurrences. No candidate semantics were
changed to fit Corenflos.

| Graph | Nodes | Relations | Unresolved | SHA-256 |
| --- | ---: | ---: | ---: | --- |
| Corenflos paper candidates | 145 | 70 | 2 | `09d8a920e85329de70e8d62611be70f74dd8636ec6c3ce0911a3e28060c71785` |
| Corenflos code/data/artifact candidates | 3,338 | 3,000 | 47 | `4bb878409c0dedaea47ad9cb9f4dc989378d1246299d3ec987e8082e49009269` |

Focused Phase 1-4 tests pass `20/20`. These counts are engineering diagnostics,
not evidence of scientific understanding, defect recall, or runtime behavior.

## Phase 5 Result

Phase 5 added eight generic obligation families covering parameter/default
alignment, timing/index/state, objective/derivative, output assembly,
experiment protocol/provenance, theorem/variant scope, baseline/budget/
uncertainty, and tests/failure paths. Every row is an
`unadjudicated_question`; the validator rejects severity, verdict, or finding
authority. Each row includes source IDs, a falsifier, smallest discriminating
check, diagnostic role, repair trigger, and nonclaim boundary.

The first real ledger validated but contained 287 questions. That volume would
make checklist completion the de facto objective, so it was treated as a
repair trigger. The full ledger remains intact. A deterministic priority queue
now selects at most 12 rows per family using only evidence state, diagnostic
role, family, and lexical-overlap strength. Deferred rows are explicitly
`unreviewed_not_cleared`.

| Artifact | Obligations | Selected | Deferred | SHA-256 |
| --- | ---: | ---: | ---: | --- |
| initial full ledger v1 | 287 | N/A | N/A | `9b5ca3471d3c0bbf20274a82294e0893abc35b73b364e2f022abf634f14d2208` |
| bounded-queue ledger v2 | 287 | 91 | 196 | `e64ac01869b1f0cf0033146e4145dde2d6895e6bca535f041a7def4e9bd5b1f9` |

Focused Phase 5 tests pass `4/4`; combined Phase 1-5 tests pass `24/24` before
the queue repair and the repaired Phase 5 suite remains green. Obligation and
queue counts are not recall evidence, and deferred questions are not cleared.

## Phases 6-9 Result

Four role-specific packet contracts now separate mathematics/claims,
state/control flow, experiments/statistics, and reproducibility/package work.
Their primary questions and evidence requirements are structurally distinct.
Every selected obligation has an owner, and every promotion-veto obligation
has two owners. The real packet set assigns 48, 36, 55, and 43 rows
respectively; overlap is intentional cross-review, not duplicate role design.
All 196 deferred obligations remain unreviewed and uncleared.

The typed adapter repairs only a missing bound packet hash or a lossless
single-object-to-list envelope. It records pre/post scientific payload hashes
and rejects missing content, invalid statuses, role/hash mismatch, or semantic
change. Deterministic adjudication retains incomplete evidence and specialist
conflict as unresolved; majority vote is forbidden. A bridge candidate is
`review_required` and cannot compile or execute. Finalization requires a
distinct reviewer, complete dispositions, a full recipe, and acceptance by the
unchanged existing `validate_scientific_review` path.

`scientific-engine-prepare` now owns and resumes the five local preparation
stages. A fresh Corenflos run at
`/tmp/corenflos21_generic_scientific_engine_v1` validates with all five stages
complete and stops at `awaiting_specialist_results`. It launched zero workers
and zero author-code processes.

The complete new-engine test surface passes `38/38`; the broader affected
Audit-Replicate surface passes `123/123`. All new modules compile and lane
mission validation remains accepted.

External ephemeral Codex specialist launches were attempted only after packet
freeze. The first command form failed before session creation because of CLI
option placement. The corrected sandboxed form failed before session creation
because the outer sandbox made the Codex state database read-only. The required
trusted retry was then denied by tenant policy because packet contents would
leave the local execution boundary. No external session or result was created,
and no workaround was attempted. Fresh internal Codex subagents are the active
safe fallback; their results remain subject to the same adapter and
adjudication gates.

## Phase 10 Result And Repair Trigger

Four fresh internal specialists completed the frozen mathematics/claims,
state/control-flow, experiments/statistics, and reproducibility/package
packets. The adapter accepted all four without scientific-content changes.
The reproducibility result initially supplied an invalid worker-receipt shape;
the originating specialist corrected only its own session metadata. Its 43
scientific reviews, summary, and nonclaims remained unchanged. A warning that
the packet's declared content hash differed from the whole-file hash was
rejected as a misunderstanding: the declared hash correctly recomputes over
the packet excluding its self-hash field.

Complete adjudication covered all 91 selected obligations:

```text
candidate_finding_supported:       11
unresolved_evidence_required:      44
unresolved_mixed_evidence:         34
unresolved_specialist_conflict:     2
deferred_unreviewed_not_cleared:  196
```

No conflict was resolved by vote. Projection into the scorer retained only the
11 source-supported rows and visibly excluded 80 unresolved or conflicted
rows. Every projected row remained `review_required`, with severity
`not_adjudicated`; projection did not authorize a scientific finding.

The frozen development scorer then produced:

```text
exact_or_substantively_equivalent:  0 / 17
partial:                             1 / 17
missed:                             16 / 17
critical_not_exact:                  9
mapped_candidates:                   1 / 11
unmatched_candidates:               10 / 11
```

The development promotion veto fired. This does not invalidate the corpus,
harness, source review, or research direction. It rejects the current engine
candidate and triggers the planned paper-neutral repair loop. Inspection found
three generic causes: paper-to-code nomination is dominated by shallow lexical
overlap; code-only scientific risks have no first-class obligation route; and
the bounded queue can defer material mismatch classes. The exact-alias scorer
also understates fresh paraphrases and needs a separate auditable evaluation-
mapping surface rather than hidden semantic matching.

| Artifact | SHA-256 | Status |
| --- | --- | --- |
| adjudication | `ecb652bf582fc0cbc661dc7575d51d89ba76f54a2daf19958598efebaa0352c1` | accepted; review authority unchanged |
| scorer candidate | `bfbd2bf5c403d822f3a0eb4159ec000d6d03681eb03034756fe5f88a9dfa90d5` | accepted projection; 80 rows excluded |
| frozen development score | `ba64e86605dc8788943cae9a21733d0b87dd6e51f156975dd9dd773f4b06e161` | accepted measurement; threshold failed |

The bridge was repaired during Phase 10 to carry bound obligation metadata,
reject adapter-receipt payload mutation, and deterministically project
supported adjudication rows into the existing scorer schema without authority
promotion. The focused new-engine suite passes `41/41` after this repair.

Phase 11 remains blocked. Ramey is a candidate validation corpus but its prior
checklist-based run has no frozen independent reference and cannot be relabeled
as validation evidence for this engine.

## Current Decision

| Decision field | Status |
| --- | --- |
| Primary criterion | Phase 1 mapping criterion passed; frozen Corenflos development promotion threshold failed |
| Engineering vetoes | repaired ambiguity and terminology defects; current focused suite green |
| Scientific vetoes | five critical development families remain not exact |
| Main uncertainty | whether graph-derived obligations improve recall outside the exposed development paper |
| Next justified action | build normalized source graphs that can expose the six missed mechanism classes generically |
| Not concluded | generic recall, runtime correctness, validation, held-out generalization, product readiness |

## Inference Status

| Class | Status |
| --- | --- |
| Hard veto screen | engineering score artifact valid; Corenflos development promotion veto fired |
| Statistically supported ranking | none |
| Descriptive-only differences | 10 exact, 1 partial, 6 missed on the exposed development reference |
| Default readiness | no new scientific default |
| Next evidence needed | auditable candidate-to-reference mapping followed by separate validation and held-out runs |

## Phase 10b Repair Checkpoint (2026-07-23)

The paper-neutral repair was implemented and passed skeptical preflight. The
repair is intentionally additive and does not alter the frozen Corenflos
reference, prior scores, runtime policy, or scientific authority boundary.

### Repaired surfaces

- `normalize_scientific_text` now applies conservative token morphology for
  inflectional variants while preserving distinct terms and avoiding semantic
  synonym expansion.
- paper-to-code nomination uses the same normalized token contract as the
  scorer; nomination and evaluation no longer use different normalization
  rules.
- `code_only_artifact_protocol_package_risk` creates explicit
  `unadjudicated_question` rows for artifact, protocol, package, and failure
  surfaces that were not nominated by paper lexical alignment.
- bounded queues select one best row per auditable coverage category before
  priority ranking. The real `v3` queue preserves missing-code, literal-
  mismatch, paper-code, continuation-veto, and six code-risk categories.
- adjudication projection carries `alignment_context`, `concept_ids`, and a
  hash-bound `alignment_fingerprint`; validators reject context drift before
  scoring.

### Engineering evidence

| Check | Result |
| --- | --- |
| focused repaired suite | `46 passed` before full-suite run |
| full Audit-Replicate suite | `679 passed` in `102.40s` |
| mission-control validator | accepted, zero errors |
| `git diff --check` | passed |
| source-specific production scan | no Corenflos/FilterFlow/Table-4 identifiers in repaired production modules |

### Fresh development preparation

The prior `v1` preparation and `v2` preflight remain immutable. A fresh
`v3` directory was built from the unchanged frozen corpus:

```text
run: /tmp/corenflos21_generic_scientific_engine_v3
corpus: /tmp/corenflos21_fresh_blind_raw_corpus_v3
obligation ledger sha256: 5b63f5adad118f3d354fa7d7f6cb3d329ce6ea4d7e966192db5bb0ac0910a6bc
specialist packet set sha256: 9d93a4ad20efbd4770dd71294419ac14dd495659f449e75421ced0c7fd726f67
obligations: 438
selected queue rows: 103
deferred rows: 335 (unreviewed, not cleared)
code-only risk rows: 151
```

All four fresh packet-bound internal reviews are accepted:

| Role | Reviews | SHA-256 | Status |
| --- | ---: | --- | --- |
| mathematics and claims | 48 | `5b84ce5cbebfb536d5f6d3de3374646f4504be1dfb31b0efd9f667c3865be850` | accepted |
| state and control flow | 36 | `dc106abbac379e00b3d331956fa3bc2d9ee596e52d0956602d3561045724e7e8` | accepted |
| experiments and statistics | 67 | `328b129f57d1b0cc09e78c72b40ff92bcd4c8cec1842c03e809dd6debda19b66` | accepted |
| reproducibility and package | 55 | `633f9233beeee6f2d94aa06c6344374fe9fe07c1c309c341e91e80557b6be4fc` | accepted after isolated packet-only review and lossless metadata repair |

The complete `v3` adjudication covered all 103 selected obligations:

```text
candidate_finding_supported:       8
unresolved_evidence_required:     74
unresolved_mixed_evidence:        20
unresolved_specialist_conflict:    1
deferred_unreviewed_not_cleared: 335
```

Projection retained only 8 rows and excluded 95 unresolved or conflicted
rows. Every retained row remained `review_required` with severity
`not_adjudicated`. No majority vote was used.

The repaired `v3` development score is:

```text
exact_or_substantively_equivalent: 0 / 17
partial:                            1 / 17
missed:                            16 / 17
critical_not_exact:                 9
mapped_candidates:                  1 / 8
unmatched_candidates:               7 / 8
```

The unchanged development promotion threshold failed again. This is a generic
candidate-design failure, not a harness-invalidity result. The remaining
misses show that better queue coverage and morphological matching did not yet
create auditable candidate families for covariance identity, batched
termination, output assembly, first-observation indexing, state transport,
scope, uncertainty, finite-epsilon objective status, and variant coverage.

### Restart contract

The next action is generic diagnosis of candidate discovery and evaluation
mapping coverage, followed by a new paper-neutral engine version. Validation
and held-out phases remain blocked until a new frozen version passes the
unchanged development threshold.

### v3 artifacts

| Artifact | SHA-256 |
| --- | --- |
| adjudication | `cec2b104dbb851e769da8dac87889ce55cb906491a38777e670a51106c27fa1e` |
| projected candidate | `5203eba5aa972e49310f08189dfaa96982b1dcef7ddf87ce6f91c098819f952e` |
| development score | `caae9839797d74f98286862cd4c8a0afaa682b51b15935352b73b68f0979f6cf` |

## Phase 10c MathDevMCP Sidecar Preflight (2026-07-24)

The Phase 10c plan was added after inspecting MathDevMCP commit
`655a9efeb338d56c11f287dbd8eb2a4bfe19c470`. The checkout is clean and its
local doctor reports the core deterministic routes available: MathDevMCP,
MCP, and SymPy versions match their supported versions; LaTeXML, Pandoc, Lean,
Sage, and jixia are available; optional LeanDojo, LeanExplore, Pantograph, and
LeanSearch-v2 integrations are absent. Those availability facts are
explanatory only.

Skeptical preflight rejected using `audit-applied-math-document` alone. That
workflow binds document semantics and records Python code files, but it does
not export Python AST operation graphs through the CLI. The probe therefore
uses two separately validated deterministic surfaces: the applied-math audit
for document claim/equation relations and `build_ast_operation_graph_for_file`
for every retained Python file. No author code, model, GPU, network, symbolic
proof, external worker, or specialist backend is executed.

The preflight passes because the comparator is the unchanged v3 development
score, tool and source identity are hash-bound, candidate counts cannot pass
the gate, answer-key material remains evaluation-only, and adapter work is
forbidden until the raw sidecar proves useful substrate in at least three
generic relation classes. The first action is the static probe, not production
integration or validation.

### Static probe result

The CPU-only static probe completed in `0.283245` seconds with
`CUDA_VISIBLE_DEVICES=-1`. It inspected both retained paper/supplement text
extracts and all 83 Python files in the retained author-package tree. It did
not import or execute author code, launch a worker or specialist backend, use
the network, or invoke a symbolic/proof route.

| Artifact | SHA-256 |
| --- | --- |
| probe manifest | `62af02349822062c1fbc263b3e9da6fba59537e51e5622a9a803d766c2d39a8e` |
| applied-math audit | `412145ba705fa9f62f64d4435aea979dbee2a8a4127ef0dbad7aa76f0ae103c7` |
| AST-operation bundle | `9583abf11080667826b5da7816283f9a71617067f3bbf6be59007096dea27646` |
| candidate-yield evaluation | `5d1ce1ea8e539e5ec70f8dbde4f0abc1ab3496358f11113b22cbb4275e746fb1` |

The AST bundle contains 83 graphs: 54 with extracted operations and 29
inconclusive empty/minimal modules. It exposes source-anchored substrate in
five generic relation classes:

| Relation class | Development-family evidence | Status |
| --- | --- | --- |
| numeric/default identity | paper/code transition-covariance assignments | useful AST substrate; document relation still needed |
| control-flow termination | `reduce_all(continue_)` and enclosing `tf.while_loop` | useful AST substrate; condition-to-loop ownership needed |
| aggregation/output assembly | likelihood components, mean/std aggregation, and TeX writes | partial substrate; absent-operation/dataflow reasoning needed |
| temporal/state ordering | observation retrieval and update expressions | useful substrate; function and statement-order edges needed |
| state-transport source identity | additional-state target paired with `state.particles` source | useful substrate; loop ownership and identity comparison needed |

This clears the predeclared three-class adapter-feasibility floor. It does not
clear the development promotion screen and was not projected into the scorer.

The document-semantic branch is invalid for this real corpus. It extracted 13
equation blocks but returned `equation_blocks contain duplicate labels within
a source packet`; consequently it emitted zero relation hypotheses, semantic
checks, or findings. MathDevMCP's focused surfaces remain internally green
(`6/6` AST tests and `84/84` applied-math audit/semantics tests), so the real
corpus exposes a missing fixture/handling case rather than a generally broken
tool.

### Decision

Decision: `focused_mathdevmcp_repair_then_adapter_probe`.

Do not import the neighboring MathDevMCP checkout into DynareMCP production
and do not treat its dispositions as findings. First repair or upstream the
generic duplicate-label handling and add function ownership, `if`/`while`
condition, statement-order, and bounded dataflow fields to the versioned AST
artifact. Then freeze a new sidecar artifact and implement a narrow
DynareMCP-owned JSON adapter only if those fields validate on generic fixtures
and this same frozen development corpus. The unchanged 17-family scorer still
governs any new development version; validation and held-out work remain
blocked.

## Phase 10c MathDevMCP Sidecar Feasibility Close (2026-07-24)

The focused adapter probe completed after repairing the generic precision and
identity problems exposed by the first real-corpus run. The final adapter is
DynareMCP-owned, subprocess-isolated, and bound to MathDevMCP commit
`655a9efeb338d56c11f287dbd8eb2a4bfe19c470` plus exact imported-module paths
and hashes. It neither imports nor executes author code.

Two final CPU-only builds were byte-identical. The source-bound artifact has
24 unadjudicated questions: three batch-termination, four returned-gradient
clipping, one loop-state-source, thirteen path-write precondition, and three
shape-policy questions. Sixty-four bounded equation/code diagnostics are
preserved as `raw_diagnostic_unreviewed_no_authenticated_binding` and withheld
from the scorer projection because broad lexical pairing produced no useful
mapped question.

The frozen-reference mapping ceiling was:

```text
exact_or_substantively_equivalent: 2 / 17
partial:                           2 / 17
missed:                           13 / 17
critical_not_exact:                8
mapped_questions:                 21 / 24
unmatched_questions:               3 / 24
```

This is not scientific recall. The rows are unadjudicated and repeated rows
can jointly satisfy reference aliases. Manual review nevertheless found three
material paper-neutral nomination surfaces absent from the v3 result:
batched continuation semantics, loop-selected state versus shared-tensor
source identity, and clipping in returned gradient callbacks.

Decision: `sidecar_feasible_for_optional_candidate_generation`. The sidecar
may next feed grouped obligations into the existing specialist/adjudication
route. It is not an authority, default, development-threshold pass, validation
result, or product capability claim.

| Artifact | SHA-256 |
| --- | --- |
| feasibility plan | `f99dd568e0daa2f21c404c58c6471a779d403d10ec8dfd8c3883ea063a44500c` |
| consolidated result | `a38537a8efa9ff213b2c0056528bc1a84bfa22a6cd4083add79e297bc1af38a6` |
| final sidecar (both builds) | `225c5136f0fa4639ce9f6fbedd7f7544b0e409501a5a041fece66553dd19d80c` |
| scorer projection | `ed863fecc39a783cdc9b1f6cbe3ddf1e25647f9cccc5ba68cc535f02d85521b8` |
| explanatory score | `17b77ea176b1c8b619f075cc5f833621f3c8b411001798ff2fe5c2d24c1ef9fd` |

Focused sidecar tests pass `7/7`. Validation and held-out phases remain
blocked. The next repair phase must group repeated questions, preserve static
diagnostic authority, route through existing specialist review, and create a
new versioned development run under the unchanged threshold.

## Phase 10d Grouped Sidecar Integration And Blind V5 Result (2026-07-25)

**Superseded scientific interpretation:** a later restart audit found an
out-of-bounds supplement anchor caused by form-feed-sensitive `splitlines()`
coordinates. The v5 score below is historical diagnostic evidence only and
does not establish improvement or unlock Phase 10e. The repaired implementation
passes 69 focused tests; the active phase is a fresh grouped-v6 Phase 10d rerun
under LF-delimited physical source coordinates. See
`docs/plans/audit_replicate_mathdev_grouped_anchor_restart_audit_2026_07_25_result.md`.

The optional sidecar is now integrated through the existing obligation,
packet, specialist, and no-vote adjudication path. The repaired production
surface groups 24 raw nominations into 13 source-local obligations, conserves
every member, requires every owning role to disposition every member, and
projects only members commonly supported across those roles. Focused tests
pass `56/56`; compilation, mission validation, diff checks, no-sidecar
compatibility, and the paper-specific production leakage scan pass.

The fresh clean v5 run prepared 410 obligations, selected 103, and left 307
explicitly deferred. Four fresh packet-only role results were accepted. The
original reproducibility reviewer lost its final write during the editor
crash, so only that missing role was replaced; the other three frozen results
were not rerun. Its missing receipt identities were completed without changing
the adapter-bound scientific payload.

Adjudication produced:

```text
candidate_finding_supported:       10
candidate_rejected:                 7
unresolved_evidence_required:      46
unresolved_mixed_evidence:         37
unresolved_specialist_conflict:     3
deferred_unreviewed_not_cleared:  307
```

The repeated frozen development score was byte-identical:

```text
exact_or_substantively_equivalent:  1 / 17
partial:                             2 / 17
missed:                             14 / 17
critical_not_exact:                  8
mapped_candidates:                   4 / 10
unmatched_candidates:                6 / 10
```

Relative to adjudicated v3 (`0/1/16`, nine critical not exact), aggregate v5
coverage improved by one exact family and one partial family while misses fell
by two. V5 scores `R11` custom-gradient clipping exact and `R06` batched
termination plus `R10` additional-state transport partial. The retained v3
record does not preserve per-family row identity and its `/tmp` score is no
longer present, so exact family transitions and absence of family regression
are `not checked`. The improvement is valid at the aggregate frozen-score
level, but the unchanged 15/17-and-all-critical gate failed, so validation and
held-out work remain blocked.

Decision:
`valid_improvement_but_development_gate_still_failed_continue_generic_repair`.
The next paper-neutral repair must synthesize explicit target/computed/
consequence relations and missing-operation evidence for the still-missed
families. It must not change the frozen reference, aliases, threshold, or add
Corenflos-specific production rules.

| Artifact | SHA-256 |
| --- | --- |
| grouped integration result | `afc0578758357699a52cdb0e064dd4bd27312765c572872743fe8309e732e40d` |
| manifest | `b7a1d68def8a7cccf40c042b96219d80219544d08c1dbc1db7de6561376cd5a9` |
| sidecar | `2def91773811d16d7a082126bd9e96b90b4408c099537db621fbe856f062250c` |
| obligations | `c5f5d55ce1a62d1efc92d5ee9809c531c9e131e12ecc2955bfe41204421f1bf1` |
| packets | `c74c72bb0588d359cdeeb2d554b45ba6dab4db9342a8217830add4d61e79a650` |
| adjudication | `19e8e5ad5d062061a7a60df90006c82c5129dcc850d79cb622f97d95eeb12aba` |
| projected candidate | `d0129338f33451a1ec93981f983c95b0ff6029b6d6f6a4d7764b1cf453b35d00` |
| development score | `7e5bb715d3b9b33fb98a14c46436e7e81ce09143b1cbcb9b779fb009ac290c52` |

### Superseding Phase 10d Anchor Correction (2026-07-25)

The grouped v5 scientific result above is invalid under the repaired physical
LF-delimited source-coordinate contract. Obligation
`eo-obligation-8c31b2016616023f47cc` was reviewed in two packets using
`04_text_extracts/corenflos21a_supplement_layout.txt:743`, but the physical file
ends at line 737. Form-feed page separators had been counted by Python
`str.splitlines()` as logical lines. The v5 score remains a historical
diagnostic only and cannot establish improvement, close Phase 10d, or unlock
Phase 10e.

The active decision is `execution_invalid_repair_before_scientific_interpretation`.
The repaired implementation passed both mission validators, the focused
`69/69` test surface, compilation, and `git diff --check`. The live frontier is
`milestone20_p10d_anchor_repair_rerun`: two fresh versioned preparations must
produce byte-identical scientific artifacts, every packet source span must be
physically in bounds before reviewer launch, and all four packet-only reviews
must be fresh. The unchanged comparator remains adjudicated v3 at
`0 exact / 1 partial / 16 missed`; old v5 is not an accepted comparator result.

## Fresh Grouped V6 Phase 10d Rerun (2026-07-25)

The repaired Phase 10d rerun is valid. Independent canonical v6 preparation
paths are byte-identical across all six scientific preparation artifacts, and
all four fresh packet-only reviews passed formal adapter validation. A strict
post-review check inspected 648 reviewer and grouped-member anchor values and
found zero missing or out-of-bounds physical spans. No old v4/v5 packet or
review was reused or rebound.

Adjudication retained 7 supported candidates, rejected 1, left 50 evidence
required, 44 mixed, 1 conflicted, and 307 deferred. No conflict was resolved by
vote. The unchanged frozen scorer reports `1 exact / 2 partial / 14 missed`,
with 8 critical families not exact. The exact family is `R11`; `R06` and `R10`
are partial. The score and its repeat are byte-identical.

Decision: `valid_fresh_phase10d_development_result_gate_failed_continue_p10e`.
This is valid development evidence but fails the unchanged `15/17`-and-all-
critical promotion gate. The next repair is paper-neutral consequence-bearing
relation synthesis and missing-operation/absence reasoning. Validation,
held-out work, runtime correctness, generic capability, and product readiness
remain unclaimed and unauthorized.

## Phase 10e Consequence-Relation Implementation And V8e Preparation (2026-07-26)

Status:
`implementation_and_deterministic_preparation_complete_review_pending_external_disclosure_approval`.

The recovered first pass exposed code relations but still represented them as
an unordered context bag and represented grouped sidecar nominations as false
missing-operation chains. The repaired paper-neutral implementation now:

- builds typed source-bound chains containing paper targets, static code
  operations, code relations, observed quantities, consequence questions, and
  falsifiers;
- carries relation-specific effect questions for assignments, predicates,
  calls, returns, reads, writes, and containment;
- preserves per-operation-class absence inventories and creates bound-graph-
  only missing-operation questions without claiming global absence;
- converts every grouped MathDevMCP member's claimed target, observed static
  quantity, possible consequence, and smallest discriminating check into the
  relation chain rather than inventing a missing operation;
- binds relation synthesis and absence questions into the alignment
  fingerprint and specialist packet.

Generic positive, negative, tamper, determinism, source-bound, unaligned-code,
absence, and grouped-sidecar fixtures pass. The focused Audit-Replicate surface
passes `64/64`; compilation, `git diff --check`, both mission validators, and
the production leakage scan pass. The implementation contains no Corenflos
identifier, reference ID, or reference alias.

Fresh absent v8e and v8f preparations are byte-identical across all six
scientific artifacts. A physical audit validates 2,340 line anchors and four
file-level anchors with zero missing or out-of-bounds anchors. The preparation
contains 549 obligations and four frozen packets. All 13 grouped sidecar
obligations contain observed-static-quantity steps and zero false
missing-operation steps.

| Artifact | SHA-256 |
| --- | --- |
| consequence-relation implementation | `9a72eb31bb63bf9a14d8bc904dc0973555fb576544581c6a1ef5dd7d38bb21af` |
| specialist packet adapter | `f82316c8f8d09bd7ef8927c9f5aaf052a69e0ec5348a9455609d1fd5bd076f8e` |
| focused obligation tests | `fc6551e2b0ce8cd64562161c7ae1d8c58cb291e39a40be53d05863b93e0c5d63` |
| unchanged scorer | `c44fe0fb2d0ea5d5090b34cee42f651b9192c1a15a0fe37989f063c43f43d8cd` |
| unchanged development reference | `1f93eac3e37a45c1e4b408a1eda3bb3a42b051f591b75ab1c74b6d8ee2e593c9` |
| source graph, both preparations | `b06e69219ce2970e1ab2205c0ea343412cfacd5a997066193c78cd5db3efb6f9` |
| paper graph, both preparations | `4342847280095df3ebcc71f2390263de0fe78bddec53c439ad60eb98eed1948e` |
| code graph, both preparations | `abda7d7d0677e9632d0b59193c13a78d2bcea4674c491727f56425c20c18fb3c` |
| sidecar, both preparations | `9567119df585a15b9e85c43a83ca636fe1559073c36fc70ca164b3e76be2ff9b` |
| obligations, both preparations | `ac393ce2358d3908a917c5c8b9ce6abca34d9ce7939b886540221d15c6426db8` |
| specialist packets, both preparations | `c7d7930dfcc7559941138e2ec86a7dea858f3c58c23322f7df8724ad92ec4f8a` |

Two configured-model review routes were attempted after packet freeze. Both
were rejected before content transmission because packet and source-derived
workspace disclosure requires explicit user approval. No review process or
partial result remains. Earlier scripted placeholder reviews are harness
checks only and were explicitly rejected as independent specialist evidence.

Decision:
`engineering_gate_passed_scientific_development_score_not_opened`. The next
action is to obtain explicit disclosure approval, launch exactly four fresh
one-packet reviewers against the frozen v8e packets and bound source subsets,
validate every result and source span, adjudicate without vote, freeze candidate
bytes, and only then open the unchanged development reference and score twice.
Grouped v6 remains the latest valid scientific development result. Validation
and held-out work remain blocked; no runtime, recall, generalization, default,
or product claim is made.

## Phase 10e Terminal Development Measurement (2026-07-27)

The authorized terminal measurement is complete. Four fresh source-bound
specialist reviews passed the frozen result validator and covered 48
mathematics/claims, 36 state/control, 67 experiments/statistics, and 55
reproducibility/package obligations. Lossless adaptation changed no scientific
payload. A physical audit checked 814 line anchors and four file anchors with
zero missing or out-of-bounds values. No author code was executed.

Deterministic no-vote adjudication produced:

```text
candidate_finding_supported:       6
candidate_rejected:                1
unresolved_evidence_required:     81
unresolved_mixed_evidence:        15
```

The candidate contains six source-supported findings. The frozen development
score and its repeat are byte-identical:

```text
exact_or_substantively_equivalent:  1 / 17
partial:                             1 / 17
missed:                             15 / 17
critical_not_exact:                  8
mapped_candidates:                   3 / 6
unmatched_candidates:                3 / 6
```

The exact family is `R11`. Critical families `R01`, `R06`, `R08`, `R09`,
`R10`, `R13`, `R16`, and `R17` are not exact. Relative to valid grouped v6 at
`1 exact / 2 partial / 14 missed`, v8e loses one partial family and adds one
miss. The Phase 10e consequence-relation mechanism therefore did not improve
the exposed development case and failed the unchanged `15/17` plus all-
critical-exact promotion gate.

Decision table:

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| `terminal_development_rejection_no_automatic_repair` | failed: `1/17` exact, not `15/17` | eight critical families not exact | one repeatedly exposed development paper cannot establish general failure | stop Corenflos tuning; require explicit scope for a different architecture | runtime correctness, complete recall, validation, held-out generalization, arbitrary-paper capability, default readiness, product readiness |

Inference-status table:

| Evidence class | Status |
| --- | --- |
| hard veto screen | promotion veto fired because the score gate and critical-family gate failed |
| statistically supported ranking | not applicable; this is a deterministic single development case |
| descriptive-only differences | v8e is one partial family worse than grouped v6 |
| default-readiness | not ready |
| next evidence needed | a newly scoped architecture evaluated on a different bounded end-to-end scientific audit, not another Corenflos packet loop |

Post-run red team: the strongest alternative explanation is that conservative
cross-role adjudication suppresses useful isolated findings rather than that
relation synthesis has no value. That does not rescue this candidate under the
predeclared scorer. A materially different architecture that improves a fresh
end-to-end audit without reference-specific tuning would overturn the decision
against this repair route.

| Artifact | SHA-256 |
| --- | --- |
| mathematics review | `78da7031ba4a2af77285edac42d728b5ea6a31357ab14af3b6523b3cd8343951` |
| state/control review | `a539479e8a8148505e9df7d8ba4e91a8f39ab103b0ad8df59fa5c1406f042752` |
| experiments/statistics review | `e65c10999bf680de80f4c24e85502db9ca8584cf3544c99f5a2022e8646fa04d` |
| reproducibility/package review | `54452dd7c483d7c90575b83fa9245ede9e4a4f4f8383e4f14a7f7c083fa19d18` |
| final adjudication | `0d82ebfd3215c1ac28be826c4c8c4e84de7326d53fb6f1a388fb99e899ded529` |
| final candidate | `f2c2a9c1c202bf368488084855aa03a823aeee4b704689112762eaacdb66e583` |
| final score, both runs | `d642a3e3fcc8dd94d5c852ebad23853056d0a8f54f0547aa287b11fcd15115d6` |

Validation and held-out work remain blocked. No automatic Phase 10f or further
Corenflos repair is authorized. A future architecture requires explicit human
scope and should be judged on a smaller end-to-end scientific audit rather
than packet completion or obligation counts.
