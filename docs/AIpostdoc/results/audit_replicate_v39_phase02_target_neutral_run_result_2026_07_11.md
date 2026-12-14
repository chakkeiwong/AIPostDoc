# Audit-Replicate V39 Phase 02 Target-Neutral Run Result

Date: 2026-07-12

Status: `PASSED_WITH_LIMITS_PHASE03A_NOT_AUTHORIZED`

## Objective And Scope

Phase 02 added static `bgs_d447_replay_v1` and `generic_paper_v1` profiles,
target-neutral generic initialization, and exact read-only V38 compatibility
without weakening Phase 01 authority. The phase was local deterministic
controller engineering only. It did not run workers, ingest worker output,
retrieve sources, execute scientific/model runtimes, edit model/data/YAML
files, publish, commit, or push.

## Final Decision

The frozen candidate passed the complete local evidence ladder. R5 found no
authority or migration bypass but returned `REVISE` because its bounded packet
omitted required CLI and plan spans. The user authorized one packet-only R6
exception with the implementation unchanged. R6 recomputed every inherited
binding, reviewed the complete missing surfaces, found no material issue, and
returned `VERDICT: AGREE`.

Phase 02 therefore passes with local engineering limits. The single-use R6
exception is consumed. Phase 03A remains a separate explicit authorization
boundary.

## Implemented Profile Contract

| Property | BGS profile | Generic profile |
| --- | --- | --- |
| Profile ID | `bgs_d447_replay_v1` | `generic_paper_v1` |
| Initialization mode | `bgs_d447_replay_backtest` | `target_neutral_intake` |
| Validator | `bgs_d447_replay_validator_v1` | `generic_target_neutral_validator_v1` |
| Compatibility | exact Phase 01 BGS shape, read-only | explicit profile only, no inference |
| Identity | exact `BGS` paper identity | explicit nonempty non-BGS paper ID/title |
| Scientific state at init | reviewed BGS replay comparator | empty scientific ledgers |
| Initial frontier | exact BGS comparator state | one open typed intake node |
| Phase-3 surfaces | forbidden | forbidden |

Only these two immutable code-defined profiles exist. Unknown profiles,
run-authored profile definitions, conflicting legacy/profile arguments,
BGS-like generic identities, and ambiguous identity inputs fail closed before
run creation.

## Generic Artifact And Leakage Contract

The generic profile creates only the target-neutral controller substrate:

- `source_corpus`, `candidate_tree`, and `diagnostics` directories;
- manifest, controller state, evidence contract, and phase ledger;
- empty scientific ledgers for source witnesses, object surfaces, hypotheses,
  candidate families, runtime/validation rungs, same-object bridges, blocker
  certificates, reconstruction verdicts, and objective deltas;
- Phase 01 frontier definition, transition, migration, scheduler, stop,
  protected-action, authorization, and controller-state-machine surfaces.

It forbids inherited BGS foundation, inventories, code, figures/tables,
appendix, report, review, replay, report-readiness, and close artifacts. It
also forbids `worker_receipts.jsonl`, `worker_proposals.jsonl`,
`promotion_records.jsonl`, and `final_packet.json`.

The leakage validator rejects BGS/D447, active-lambda, pydsge, Dynare-parity,
QE, quantitative-easing, and BGS appendix markers in generic identity and
content. Generic nonclaims explicitly deny arbitrary-paper replication,
scientific correctness, exact replication without same-object evidence,
worker-output ingestion, runtime/retrieval authority, report/close readiness,
product readiness, and universal replication capability.

## Legacy Compatibility And Authority

- The legacy `--paper BGS` invocation resolves exactly to the BGS profile.
- Known frozen V38 BGS runs are recognized only by exact tree, schema-shape,
  semantic-order, profile, and canonical built-in authorization commitments.
- V39 migration is explicit, crash-recoverable, idempotent, and
  evidence-neutral. Historical V38 progress/heartbeat byte prefixes remain
  exact; correlated strict V39 rows may be appended afterward.
- The canonical built-in authorization row is the exact singleton with digest
  `40fbacc2cdfe03cf45aa4d2c5d4910aa296b483380b3095b04ac598af4f5d2d8`.
- Any appended or mutated authorization row fails validation, grants no
  authority, and cannot be erased by the protected-action writer.
- No Phase 03A import, CLI registration, dispatch branch, schema, or authority
  exists in the accepted candidate.

## Evidence Contract Assessment

| Contract item | Status | Evidence |
| --- | --- | --- |
| Static BGS and generic profiles | passed | immutable profile registry and focused tests |
| Generic BGS and Phase-3 isolation | passed | content/tree/CLI leakage tests |
| Exact V38 compatibility and migration | passed | frozen 47-file fixture and migration tests |
| Run-authored authority rejection | passed | singleton authorization invariant and attack tests |
| Valid V39 append after V38 migration | passed | correlated positive scheduler append test |
| Material review convergence | passed | packet-only R6 `AGREE` on unchanged candidate |
| Phase 02 promotion | passed with limits | local engineering target only |

Primary criterion: `PASSED_WITH_LIMITS`.

Veto diagnostics: passed. No generic BGS/Phase-3 leakage, writable authority,
legacy mutation, invented migration evidence, whole-ledger freezing, or Phase
03A surface remained in the accepted binding.

Explanatory diagnostics such as file counts, CLI success, empty ledgers, and
test counts did not substitute for the binding, adversarial tests, or review.

## Verification

All Python tests intentionally hid GPU devices with
`CUDA_VISIBLE_DEVICES=-1` before import.

Frozen-candidate evidence:

```text
historical-prefix positive and negative checks: 8 passed, 276 deselected
run-authored authority and built-in mutation checks: 14 passed, 270 deselected
focused profile/generic/migration/legacy/authorization suite: 115 passed, 169 deselected
Audit-Replicate suite: 284 passed
combined AI Junior PI CLI + Audit-Replicate suite: 384 passed
mission-control tests: 31 passed
trusted CPU-only full repository suite: 1132 passed, 78 subtests passed
Python compilation: passed
both mission-control validators: accepted, zero errors
git diff --check: passed
```

Terminal blocker-state verification before R6 passed `309` focused, `409`
combined, `25` lane-control, and `1134` trusted full-suite tests with 78
subtests. The restricted sandbox's four Unix-socket `EPERM` cases passed in
trusted context. Only the two known TensorFlow Probability deprecation
warnings occurred.

## Review Trail And Binding

R1-R3 exposed and repaired target-neutrality, legacy exactness, migration,
scheduler, and writable-authority defects. R4 and R5 found no exposed
implementation bypass but rejected incomplete bounded review surfaces. The
single human-authorized packet-only R6 exposed the missing CLI and plan spans
without changing the candidate and returned `AGREE`.

Final candidate binding:

```text
f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca
```

Review records:

- `docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r5_2026_07_12.md`
- `docs/reviews/audit_replicate_v39_phase02_material_review_r6_supplement_2026_07_12.md`
- `docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md`

Claude was blocked by external-disclosure policy before process creation; no
repository content was sent. Internal Codex review is a lower evidence class,
so the local binding and adversarial tests retain the evidence burden.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| Candidate binding | `f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca` |
| Environment | repository Python environment; `PYTHONPATH=src` where required |
| CPU/GPU | CPU-only; GPU devices intentionally hidden for Python tests |
| Data version | frozen V38 fixture, 47 regular files |
| Random seeds | N/A, deterministic controller tests |
| Wall time | multiple focused and regression runs; exact command-level times retained in terminal output, not aggregated |
| Scientific runtime | not run |
| Plan | `docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md` |
| Result | this file |
| Review | `docs/reviews/audit_replicate_v39_phase02_material_codex_fallback_review_r6_2026_07_12.md` |

## Changed-File Manifest

Implementation candidate:

- `src/dynaremcp/audit_replicate.py`
- `src/dynaremcp/audit_replicate_profiles.py`
- `src/dynaremcp/cli.py`
- `tests/test_audit_replicate_cli.py`

Phase/control evidence includes the Phase 02 subplan, R3-R6 review packets and
records, this result, reset memos, lane mission control and validator, lane
mission-control tests, execution ledger, and stop handoff. Concurrent AI
Junior PI files are outside this lane and were not edited for this result.

## Three Ledgers

Engineering correctness: passed with local limits at the frozen binding.

Numerical or sampler validity: not applicable; no numerical, sampler, GPU, or
scientific run occurred.

Scientific interpretation: no scientific evidence was generated. A static
generic run substrate does not establish arbitrary-paper support or
replication capability.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept Phase 02 with limits | passed | passed | unknown historical V38 shapes outside the exact fixture intentionally fail closed | preserve binding and draft/review Phase 03A design only | arbitrary-paper support, worker safety, product readiness |
| Stop before Phase 03A execution | not evaluated | Phase 03A surface absent | quarantine schema and crash safety remain unimplemented | request explicit authorization for the reviewed Phase 03A subplan | ingestion safety, proposal safety, definition evolution |

## Post-Run Red Team

Strongest alternative explanation: the exact frozen V38 fixture and two
profiles may underrepresent unknown historical runs or future profile needs.
That does not invalidate the local contract; unknown shapes and profiles
intentionally fail closed rather than receiving inferred compatibility.

What would overturn the engineering conclusion: a reproducible path where a
generic run inherits BGS/Phase-3 state, a mutated/appended authorization row
grants authority, a legacy mutation reaches a write, or post-migration valid
V39 appends are rejected.

Weakest evidence: legacy compatibility covers one exact frozen V38 BGS shape,
not an inventory of private or unknown historical runs.

## Nonclaims

This result does not establish worker safety, Phase 03A execution authority,
arbitrary-paper support, scientific validity, exact arbitrary-paper
replication, fresh-pilot readiness, product readiness, publication readiness,
or unsupervised autonomy.
