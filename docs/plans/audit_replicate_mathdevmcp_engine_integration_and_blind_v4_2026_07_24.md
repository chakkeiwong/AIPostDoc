# Audit-Replicate MathDevMCP Integration And Blind V4 Plan

Date: 2026-07-24
Lane: `audit_replicate_controller` only
Milestone: `arc_milestone_20_generic_scientific_audit_engine`
Status: `executed_complete_development_gate_failed`
Result record: `docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24_result.md`

## Objective

Integrate the already-feasible MathDevMCP static sidecar as an optional,
diagnostic-only candidate source in the existing Audit-Replicate scientific
engine, then run a fresh Corenflos development blind regression and compare it
with the frozen v3 result.

The scientific authority path remains:

```text
clean raw corpus
-> paper/code graphs
-> optional version-bound MathDevMCP static nominations
-> one merged unadjudicated obligation ledger
-> existing bounded queues and four specialist roles
-> existing lossless envelope adapter
-> existing no-vote adjudication
-> existing frozen development scorer
```

MathDevMCP is not a second controller, a finding authority, or a correctness
oracle. Its output can only nominate source-bound questions for the existing
review and adjudication path.

## Entry Evidence

The Phase 10c feasibility probe established that a version-bound sidecar can
emit deterministic source-hashed AST, shape, and equation/code diagnostics.
The focused sidecar surface passes `7/7` tests, and the affected pre-integration
engine/scorer surface passes `32/32`. The probe produced useful
substrate for at least five generic relation classes, but the raw MathDevMCP
document-semantic route failed on duplicate extracted labels and produced no
usable real-corpus relation findings. Therefore this plan uses only the narrow
sidecar primitives already wrapped by DynareMCP.

The exact scientific comparator is the accepted v3 development result:

```text
exact_or_substantively_equivalent: 0 / 17
partial:                            1 / 17
missed:                            16 / 17
critical_not_exact:                 9
mapped_candidates:                  1 / 8
unmatched_candidates:               7 / 8
```

The frozen 17-family Corenflos reference, aliases, thresholds, and scoring
implementation must remain unchanged.

## Research Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Does adding an optional MathDevMCP-derived candidate source improve paper-neutral discovery after all candidates pass through fresh specialist review and unchanged adjudication? |
| Mechanism under test | Static AST/control-flow, shape-policy, state-source, custom-gradient, output-precondition, and bounded equation/code nominations merged into the existing obligation ledger. |
| Expected failure mode | Sidecar questions are noisy, crowd out existing obligations, lack paper context, induce correlated reviewer overacceptance, or map to the development answer only because of leakage or source-specific logic. |
| Engineering criterion | Optional path is deterministic, source/dependency bound, restart-valid, clean-checkout compatible when absent, and preserves every authority boundary. |
| Scientific development criterion | The unchanged frozen scorer evaluates only source-supported rows surviving fresh review and adjudication. The existing threshold remains at least 15/17 exact and every critical family exact. |
| Promotion veto | Reference leakage, paper/package identifiers in production logic, unsupported MathDev contract, raw nomination scored as a finding, review bypass, changed aliases/threshold, or source/runtime overclaim. |
| Continuation veto | Corrupted/contaminated corpus; nondeterministic sidecar or obligation output; incomplete specialist ownership; invalid worker packet/result; adjudication hash or authority failure; or missing frozen comparator. |
| Repair trigger | Checkout import mismatch, schema drift, missing obligation fields, queue starvation, unowned nomination kind, envelope defect, or invalid generic fixture that can be repaired without changing the question. |
| Explanatory diagnostics | Raw nomination counts, queue counts, AST operation counts, reviewer status counts, mapped candidates, and per-family changes before the final threshold decision. |
| Forbidden conclusion | Universal audit capability, mathematical proof, semantic equivalence, runtime correctness, validation/held-out generalization, product readiness, or a claim that all missed defects are now closed. |

## Evidence Contract

| Field | Predeclared evidence |
| --- | --- |
| Engineering question | Can a pinned sidecar artifact enter the existing scientific engine without weakening deterministic validation, restart, or authority boundaries? |
| Exact baseline | Frozen v3 adjudicated development score above; raw sidecar mapping is not the baseline and is not promotion evidence. |
| Primary pass/fail criterion | All affected tests and validators pass; a fresh absent v4 preparation validates; all four fresh packet-only specialist results validate; adjudication is complete; and the unchanged score artifact is reproducible. |
| Scientific comparison | Compare v4 adjudicated per-family statuses with v3. Report exact improvements, regressions, unresolved rows, and whether the unchanged development gate passes. |
| Hard vetoes | Any leakage, invalid source/dependency binding, missing role ownership, semantic mutation by the adapter, majority-vote resolution, raw diagnostic promotion, or reference/scorer mutation. |
| Explanatory only | More nominations, more selected questions, more source files, more supported adjudication rows, and raw sidecar score. |
| Result artifacts | This plan, consolidated result record, `/tmp/corenflos21_generic_scientific_engine_v4_mathdev`, fresh specialist receipts, adjudication, candidate, and score. |
| Not concluded on pass | Validation or held-out generalization, runtime correctness, complete defect recall, or readiness for arbitrary papers. |

## Default And Assumption Audit

| Choice | Provenance/status | Failure mode | Earliest diagnostic |
| --- | --- | --- | --- |
| MathDevMCP checkout at `/home/chakwong/python/MathDevMCP` | user-supplied optional sidecar hypothesis | process imports another installed copy | isolate the worker, insert the exact checkout path, and verify imported module origins and hashes |
| Current MathDevMCP commit and module hashes | dependency identity, not a default | neighboring checkout changes after artifact creation | artifact validator compares current commit and exact module hashes |
| Existing sidecar nomination families | feasibility baseline | generic patterns overfire or repeated rows crowd reviewer attention | group by generic relation kind and source file, preserve every member, inspect anchors, and require fresh specialist support |
| Existing eight obligation kinds and four roles | accepted engine substrate | adding new kinds creates unowned packets | translate each sidecar kind into an existing scientific obligation kind and test ownership |
| Existing per-kind queue cap of 12 | inherited bounded-review default | sidecar rows crowd out lexical rows or vice versa | add explicit sidecar coverage categories and verify selected/deferred partitions |
| Corenflos as development paper | exposed regression baseline | overfitting | ban paper identifiers/reference aliases from production and retain separate validation/held-out block |
| Fresh internal Codex reviewers | accepted same-provider development route | shared ontology or context leakage | use four packet-only fresh sessions with no inherited transcript or reference access |
| Static CPU-only source inspection | smallest diagnostic | cannot establish runtime effects | reviewers must use `runtime_required` where source evidence cannot close the question |

No inherited choice becomes a scientific default from this one development
run. Sidecar absence must preserve the legacy five-stage artifact bytes and
behavior for the same corpus. Independent run manifests may differ only in
their required run-bound fields, such as the output path in the replay command.

## Skeptical Plan Audit

The first integration idea, adding MathDevMCP as a sixth engine stage, is
rejected. It would change the fixed restart state machine, make optional
dependency absence ambiguous, and invalidate legacy manifests. Instead:

- sidecar generation is an optional supporting artifact created immediately
  before the existing evidence-obligation stage;
- its digest and dependency identity are recorded in the manifest;
- the five canonical stages remain unchanged;
- no-sidecar preparation produces the existing five scientific artifact bytes
  and behavior for the same corpus, with no sidecar fields or artifact;
- resume requires the same sidecar mode and dependency identity.

The second idea, scoring raw sidecar questions, is rejected as a proxy error.
Only rows surviving fresh specialist review and existing adjudication may enter
the scientific comparator. Raw sidecar mapping may be reported only as an
explanatory nomination ceiling.

The third idea, importing new sidecar-specific obligation kinds directly, is
rejected because the current specialist role map would leave them unowned.
Each sidecar nomination must be translated into one existing scientific kind,
while preserving its original sidecar kind as provenance and a queue coverage
category.

The fourth idea, emitting one obligation per raw sidecar nomination, is
rejected because the development artifact contains thirteen repeated
path-write questions and several same-file termination, gradient, and shape
questions. It would let one diagnostic family consume the bounded reviewer
budget. Sidecar rows must instead be grouped by `(original generic kind,
source file)`. Every member ID, anchor, excerpt, concept, observed quantity,
check, and source hash remains visible inside the group; groups may not span
files. A reviewer can return `narrowed` when only part of a group is supported.
No unmentioned member is cleared.

The fifth idea, reusing v3 specialist results, is rejected. The merged v4
ledger changes the reviewed questions, so every role receives a fresh packet
and must return a fresh complete result.

The baseline is correct: v3 is the current candidate under repair. Candidate
generation, specialist review, and adjudication must complete and be frozen
before the reference is opened for scoring. Candidate counts cannot satisfy
the scientific criterion. Stop conditions distinguish invalid execution from
a valid candidate that simply fails.

Skeptical audit verdict: `PASS_AFTER_FOUR_REVISIONS`.

## Shared-Worktree Recovery Baseline

This plan resumed after a context interruption in a dirty shared worktree.
The Audit-Replicate files already modified or created at recovery are accepted
as this execution's owned baseline and must be reviewed as work in progress;
their dirty status alone is not concurrent-edit evidence. The separate BGS
readability/reconstruction paths remain outside this lane and must not be
edited or staged.

Root turns, crash recovery, and packet-review subagents are all part of this
single Audit-Replicate lane. A change missing from the current turn's journal
is therefore adopted, reread, and validated; it is not an interference stop.
`git diff`, hashes, modification time, and untracked status detect content
change but do not establish who wrote it.

Stop only on positive evidence of an independent same-lane writer or an
otherwise impossible write observed inside an immediate critical section.
Without that evidence, reconcile the current bytes with the plan and continue.

### Provenance Detection Correction

The first recovery rule was still too eager: it treated a post-baseline hash
change as suspicious when the exact edit was absent from the current executor's
compacted journal. That produced another false stop after this execution's own
agent and subprocess work added grouped obligations, member dispositions, and
group-aware adjudication.

For this resumed Audit-Replicate execution, current lane-aligned source, test,
plan, and `/tmp` worker changes are owned work unless there is direct evidence
of a distinct writer. Hash changes, timestamps, dirty status, a schema delta,
lost context, or a different fresh-worker receipt are not direct evidence.
Direct evidence means an observed unrelated live process, a user statement
that another actor owns the file, or mutually incompatible edits whose origin
cannot be reconciled by reading the artifacts and active execution history.
When provenance is uncertain but the artifacts are coherent, validate and
continue in a fresh versioned output rather than stop or overwrite blindly.

Correction verdict: the grouped-obligation implementation is accepted as this
execution's resumed work. The ungrouped `v4`/`v4b` artifacts remain diagnostic
pre-repair evidence; the next scientific candidate is the fresh grouped `v5`
run specified below.

## Implementation Phases

### Physical-Anchor Repair Amendment

The grouped v5 execution is invalid because its pre-repair packets contain a
source anchor beyond the LF-delimited physical end of the retained supplement.
The current implementation now uses LF-delimited physical coordinates and
validates every paper/code graph span against the normalized source inventory.

The fresh repair execution is labeled `v6` and uses absent paths:

```text
/tmp/corenflos21_fresh_blind_raw_corpus_v6_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v6_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v6_repeat_mathdev_grouped
/tmp/corenflos21_specialist_workers_v6_mathdev_grouped
```

Before reviewer launch, both engine paths must produce byte-identical source,
paper, code, sidecar, obligation, and packet artifacts, and a mechanical audit
must prove that every packet and grouped-member anchor is within the physical
line count of its bound file. Old v4/v5 packets and reviews cannot be reused.
The unchanged v3 aggregate is the comparator; old v5 is historical diagnostic
evidence only.

### Historical V4/V5 Repair-Version Note

The first `/tmp/...v4_mathdev` preparation completed before the skeptical
grouping audit. It emitted one obligation per raw nomination and three
specialist receipts before the grouped-member review contract was added. The
current validator correctly rejects that ledger under the repaired schema.
The v4 artifacts and receipts are preserved as invalid pre-repair engineering
evidence and cannot be reused.

The first grouped execution used candidate label `v5` and the following fresh
paths, but the later physical-anchor amendment supersedes it:

```text
/tmp/corenflos21_fresh_blind_raw_corpus_v5_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v5_mathdev_grouped
/tmp/corenflos21_specialist_workers_v5_mathdev_grouped
```

The frozen comparator remains v3. No v4 score exists or may be inferred, and
the anchor-invalid v5 score is historical diagnostic evidence only. The valid
scientific execution is the fresh v6 rerun named in the controlling amendment
above.

### Phase 1: Harden Sidecar Identity

Objective: ensure the subprocess imports the exact declared MathDevMCP
checkout rather than an unrelated installed package.

Required changes:

- insert the explicit checkout `src` at the front of isolated worker
  `sys.path`;
- return imported module origin paths and SHA-256 values;
- validate those origins and hashes against the declared dependency identity;
- preserve static-only, no-author-runtime behavior;
- add negative tests for origin/hash mismatch.

Stop if the exact checkout cannot be selected without installation or mutation
of MathDevMCP.

### Phase 2: Merge Sidecar Questions Into Obligations

Objective: make a validated sidecar artifact an optional input to
`generate_evidence_obligations`.

Required behavior:

- validate sidecar schema, dependency identity, source hashes, and corpus
  inventory before import;
- group nominations by original generic kind and source file without grouping
  across files;
- translate sidecar kinds into existing obligation kinds;
- preserve every member nomination ID, original kind, contracts, anchors,
  concepts, question, claimed target, observed static quantity, consequence,
  check, source hash, and nonclaim boundary;
- bind group identity to the canonical complete member payload and validate
  member uniqueness, common kind/file, and nomination-count conservation;
- emit only `unadjudicated_question`, without severity or verdict;
- add alignment context/fingerprint and a sidecar-specific grouped coverage
  category;
- ensure every selected sidecar row has at least two owners when its diagnostic
  role is `promotion_veto`;
- record sidecar SHA-256 and dependency identity in the ledger;
- preserve byte-identical no-sidecar output.

On the frozen development sidecar, the expected descriptive grouping is 24
questions into 13 `(kind, source file)` obligations. This count is an early
integration diagnostic, not a promotion criterion.

### Phase 3: Optional Engine And CLI Wiring

Objective: add an optional `--mathdev-root` input without changing the legacy
five-stage state machine.

Required behavior:

- `scientific-engine-prepare --mathdev-root ...` creates and validates
  `artifacts/03b_mathdev_sidecar.json` before obligations;
- the manifest records sidecar mode, relative path, digest, dependency commit,
  and module hashes;
- resume rejects mode, path, commit, module-hash, or artifact drift;
- engine validation checks the optional artifact and its binding;
- `obligations-build` accepts an optional frozen `--mathdev-sidecar`;
- the old commands and outputs remain valid when the option is absent.

### Phase 4: Focused Engineering Gate

Run:

```bash
pytest -q tests/test_audit_mathdev_sidecar.py \
  tests/test_audit_evidence_obligations.py \
  tests/test_audit_specialist_review.py \
  tests/test_audit_scientific_engine.py \
  tests/test_audit_scientific_scoring.py \
  tests/test_audit_core_architecture.py
python3 -m compileall -q src/dynaremcp/audit
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
git diff --check
```

Also scan production modules for Corenflos, FilterFlow, Table-4, BayesFilter,
reference-family IDs, and known expected-answer phrases. No blind worker may
start until this gate passes.

Focused tests must include group determinism, no cross-file grouping, complete
member conservation, member/group tamper rejection, grouped packet
provenance, no-sidecar byte compatibility, and queue ownership.

### Phase 5: Fresh Preparation After Grouping And Anchor Repair

The initial grouped attempt used the v5 paths below and was later invalidated
by the physical-anchor audit:

```text
/tmp/corenflos21_fresh_blind_raw_corpus_v5_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v5_mathdev_grouped
/tmp/corenflos21_specialist_workers_v5_mathdev_grouped
```

The corpus may contain only the two retained paper/supplement text extracts
and the complete archived author package. It must exclude BayesFilter,
alignment/gap ledgers, diagnostics, reports, plans, scores, references, and
prior worker results. Record the exact inventory and hashes.

The controlling rerun uses the v6 paths in the physical-anchor amendment. Run
preparation twice only as needed to establish deterministic restart; no author
Python module or script is imported or executed. Validate the source, paper,
code, sidecar, obligation, packet, manifest, and state artifacts.

Freeze all packet bytes and hashes before launching reviewers.

### Phase 6: Fresh Packet-Only Blind Review

Launch four fresh internal Codex sessions, one per existing role:

- mathematics and claims;
- state and control flow;
- experiments and statistics;
- reproducibility and package.

Each reviewer receives only its packet path, the bound fresh corpus, and JSON
output instructions. It must not read the development reference, prior scores,
BayesFilter, plans, earlier reviews, or repository reports. It must not execute
author code or use network/MCP. Every opened source path must be within the
fresh corpus and every review must cite source anchors.

Validate each result. Apply only existing lossless envelope repairs. If a
fixable envelope issue occurs, return it to the same originating reviewer; do
not alter scientific content. A missing or invalid complete role result is a
continuation veto.

### Phase 7: Adjudication And Frozen Scoring

Adjudicate all four receipts with the existing no-majority-vote path. Project
only `candidate_finding_supported` rows; unresolved, conflicted, incomplete,
and deferred rows remain excluded and uncleared.

Freeze the adjudication and candidate hashes. Only then score against the
unchanged tracked reference. Rerun the score once to require byte identity.

Audit the result against v3:

- per-family exact/partial/missed transitions;
- critical-family transitions;
- supported, unresolved, conflicted, and deferred counts;
- mapped/unmatched candidates;
- newly exposed useful relations and new ambiguity/noise;
- whether any improvement is due to MathDev candidates or unrelated reviewer
  variation;
- whether the unchanged development gate passes.

Do not call a higher count an improvement unless a family status improves
without a new overclaim or validity veto.

### Phase 8: Consolidated Result And Restart State

Write the result record named above and update the Milestone 20 result ledger.
Update mission-control state only if the next frontier materially changes.

Decision classes:

- `development_gate_passed_validation_still_blocked_pending_frozen_protocol`;
- `valid_improvement_but_development_gate_still_failed_continue_generic_repair`;
- `no_material_improvement_sidecar_remains_optional_experimental`;
- `candidate_regressed_reject_current_sidecar_integration`;
- `execution_invalid_repair_before_scientific_interpretation`.

## Stop And Repair Rules

Repair and continue for generic schema, adapter, queue, packet, deterministic,
or envelope defects while the evidence contract stays unchanged. Create fresh
versioned outputs after any implementation repair; never overwrite a frozen
scientific artifact.

Stop only for a continuation veto, unavailable required fresh reviewer,
contaminated corpus, unauthorized runtime/network action, or a repair that
would require changing the reference, threshold, scientific question, or
authority boundary.

No network, install, GPU, author-code execution, source mutation,
BGS/readability-lane edit, publication, commit/push, destructive action,
default promotion, validation unblinding, held-out execution, or product claim
is authorized or required.
