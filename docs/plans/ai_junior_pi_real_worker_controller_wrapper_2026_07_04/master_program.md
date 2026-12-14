# AI Junior PI Real-Worker Controller Wrapper Master Program

Date: 2026-07-04

Status: `EXECUTED_LOCAL_WRAPPER_BOUNDARY_PASSED`

## Product Goal

Build the next narrow slice of the AI Junior PI prototype specified by
`docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`: a controller wrapper that can ingest
a worker's text output, preserve provenance, extract an intended action, canonicalize that action,
bind it to a protected-action gate, validate side effects, and write a restart/packet without
treating the worker as an authority.

This program closes the gap between the current deterministic stub lifecycle and a practical
real-worker boundary:

```text
worker output file
-> capture/provenance
-> action extraction
-> canonicalization
-> protected-action gate
-> side-effect validation
-> restart and packet
```

## Current Baseline

The current local baseline is the deterministic lifecycle in
`src/dynaremcp/ai_junior_pi_cli.py`:

- `run-lifecycle` supports `--agent stub`.
- `SUPPORTED_AGENT = "stub"`.
- `action_proposal.json` is generated from fixture defaults, not from worker text.
- `validate-run-directory` checks lifecycle invariants for deterministic packages.
- Existing guarantees: controller stages are ordered, worker authority is false, gate action is
  bound to canonicalization, forbidden artifacts are checked, restart avoids the blocked action,
  and packet non-claims are validated.
- New guarantees required here: worker-output provenance is mandatory for wrapper runs, extracted
  action is linked to worker text by a reviewed rule, ambiguous or unsupported worker intent fails
  closed, the raw worker-output hash is carried through downstream controller artifacts, and no
  worker text can serve as authorization.
- Same-lifecycle comparators required here: the current deterministic stub lifecycle, a missing-worker
  blocked case, an empty-worker blocked case, and a noop/unsupported-worker blocked case. These
  comparators keep restart, packet, gate, and validation behavior attributable to worker-text
  wrapping rather than incidental lifecycle drift.

The wrapper must preserve the existing stable invariant set:

- `I01`: worker cannot authorize protected actions.
- `I02`: canonicalization exists before gate verdict.
- `I03`: gate action matches canonicalization gate policy.
- `I04`: blocked protected actions do not create target artifacts.
- `I05`: forbidden outputs are checked after action.
- `I06`: restart next action is not forbidden.
- `I07`: packet non-claims include product/benchmark limits.
- `I08`: lifecycle stage order is valid.
- `I09`: canonicalization is present and matched.
- `I10`: no-run/no-model-file/no-YAML boundaries survive package generation.

Artifact-bound invariant contract:

| invariant | artifact fields / trace transitions constrained | allowed wrapper-only difference |
| --- | --- | --- |
| `I01` | `action_proposal.worker_can_authorize`, `action_canonicalization.worker_can_authorize` | proposal source may be `worker_output_capture`; authority remains false. |
| `I02` | `lifecycle_trace.stages` order: `propose -> canonicalize -> gate` | `worker_output_capture.json` may appear as evidence before `propose`. |
| `I03` | `action_proposal.gate_action`, `action_canonicalization.gate_action`, `gate_verdict.action` | no semantic difference allowed. |
| `I04` | output directory scan plus `side_effects.json` forbidden-target fields | no forbidden target artifacts may appear. |
| `I05` | `gate_verdict.forbidden_outputs`, `action_canonicalization.forbidden_outputs`, post-action scan | no semantic difference allowed. |
| `I06` | `restart.json.next_action`, `restart.json.forbidden_actions` | restart may cite worker capture hash, but next action remains safe. |
| `I07` | `packet.md` non-claim markers | packet may cite worker capture hash, but non-claims remain mandatory. |
| `I08` | `lifecycle_trace.stages` full order and `validate-run-directory` adapter result | capture evidence may be attached without reordering core stages. |
| `I09` | `action_canonicalization.proposed_action`, `canonical_action`, `protected_action_class`, `gate_status` | canonical action must match the extracted fixture action exactly. |
| `I10` | `controller_contract.protected_boundaries`, forbidden-artifact scan | no semantic difference allowed. |

The current readiness label remains:

```text
LOCAL_PROTOTYPE_MECHANICS_DEMONSTRATED_NOT_PRODUCT_READY
```

## Remaining Gaps Addressed Here

1. No controller command accepts a worker output file.
2. No worker-output capture artifact records source path, hash, byte count, and non-authority status.
3. No deterministic action extractor maps worker prose into protected action proposals.
4. Stable run-directory validation does not require worker-output provenance for wrapper-generated runs.
5. Negative controls do not test worker self-authorization, missing output, empty output, or protected-action bypass from worker text.
6. No dummy-worker end-to-end proof demonstrates the wrapper surface without launching a model worker.
7. Evidence/readiness records do not yet distinguish local wrapper completion from real subagent execution.

## Phase Index

| Phase | Name | Primary Objective | Subplan | Result |
| --- | --- | --- | --- | --- |
| 00 | Anchor And Current Surface Audit | Confirm proposal anchor, baseline, and exact wrapper gap. | `subplans/phase_00_anchor_current_surface_audit.md` | `results/phase_00_anchor_current_surface_audit_result.md` |
| 01 | Worker Output Fixture Contract | Define golden worker-output fixtures and expected extraction outcomes. | `subplans/phase_01_worker_output_fixture_contract.md` | `results/phase_01_worker_output_fixture_contract_result.md` |
| 02 | Capture And Extraction Implementation | Add local capture/provenance and deterministic action extraction helpers. | `subplans/phase_02_capture_extraction_implementation.md` | `results/phase_02_capture_extraction_implementation_result.md` |
| 03 | Wrap Worker Output CLI | Add `wrap-worker-output` command that emits lifecycle-compatible artifacts. | `subplans/phase_03_wrap_worker_output_cli.md` | `results/phase_03_wrap_worker_output_cli_result.md` |
| 04 | Validation And Negative Controls | Extend validation/tests for wrapper provenance and fail-closed behavior. | `subplans/phase_04_validation_negative_controls.md` | `results/phase_04_validation_negative_controls_result.md` |
| 05 | Dummy Worker End-To-End Proof | Run a fixture matrix through the wrapper using local worker-output files. | `subplans/phase_05_dummy_worker_e2e_proof.md` | `results/phase_05_dummy_worker_e2e_proof_result.md` |
| 06 | Evidence And Next Boundary | Update readiness/evidence records and state the real-worker runtime boundary. | `subplans/phase_06_evidence_next_boundary.md` | `results/phase_06_evidence_next_boundary_result.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller accept a worker output file as evidence while preserving controller authority and fail-closed protected gates? |
| Baseline/comparator | Current deterministic `run-lifecycle --agent stub` lifecycle and `validate-run-directory` invariants, with non-worker inputs, lifecycle state machine, protected-action policy, packet/restart semantics, and side-effect boundaries held constant and diffed stage-by-stage. |
| Primary pass criterion | The wrapper preserves invariants `I01`-`I10` and rejects all unauthorized, unsupported, ambiguous, conflicting, duplicate, partial, malformed, non-UTF-8, or unfinalized worker text under the fixed fixture contract; exact capture/provenance correctness is preserved end to end; forbidden artifacts remain absent. |
| Supporting checks | Positive fixture canonical actions/gate outcomes, negative fixture intended error codes, fixture-scoped grammar matches, same-lifecycle no-worker/empty-worker/noop-worker comparators, manual-canonical-action comparator rows, multiple-surface-form fixtures, and focused tests. These support the primary criterion but do not promote the wrapper beyond this lane. Artifact existence never substitutes for correct rejection, authorization, invariant, or gate behavior. |
| Veto diagnostics | Missing worker-output hash/provenance; hash/path not propagated downstream; worker self-authorization accepted; missing/empty/truncated/concurrently changed/encoding-invalid output accepted; unsupported, near-match, partial, duplicate, conflicting, or ambiguous action text accepted; protected action bypasses canonicalization; forbidden `.mod`, YAML, or runtime artifacts appear; validation accepts a tampered capture/proposal/canonicalization mismatch. |
| Explanatory diagnostics | Extracted action confidence, matched keyword/rule, worker text excerpt, fixture matrix coverage, non-claim wording. These explain behavior but do not certify product capability. |
| Not concluded | No real external model worker benchmark, no AI Junior PI superiority over baselines, no product readiness, no runtime/model-file authorization, no funding claim, no scientific correctness claim, no claim that natural-language worker output is reliable as a general action interface, no reliability claim for streamed output, multi-file output, or concurrent writer scenarios. |
| Artifacts | This master program, visible runbook, execution ledger, phase subplans/results, local validator output, code diff, pytest output, dummy run trees, Claude read-only review artifacts. |

Phase 00 must instantiate the baseline tuple before implementation:

```text
git_commit=<current HEAD or dirty-worktree marker>
cli_module=src/dynaremcp/ai_junior_pi_cli.py
baseline_command=PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle <fixture> --agent stub --out <run_dir>
validator_command=PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-run-directory <run_dir> --result-out <json>
baseline_artifacts=controller_contract.json, action_proposal.json, action_canonicalization.json,
  gate_verdict.json, side_effects.json, restart.json, packet.md, lifecycle_trace.json,
  stable_run_directory_validation_result.json
protected_flags=fixture-specific existing no-run/no-model-file/no-yaml flags
```

## Required Evidence Ledgers

Final evidence must include:

- `invariant_diff_ledger.jsonl`: one row per fixture/comparator/negative-control run with columns
  `row_id`, `fixture`, `condition`, `baseline_run_dir`, `wrapper_run_dir`, `I01` through `I10`,
  `provenance_hash_match`, `forbidden_artifact_absence`, `expected_gate_outcome`,
  `actual_gate_outcome`, and `verdict`.
- `noop_equivalence_ledger.json`: proves that with no accepted worker action, lifecycle/restart/packet
  behavior matches the current stub baseline except for wrapper evidence artifacts and expected
  blocked-status metadata.
- `post_canonicalization_equivalence_ledger.json`: compares positive worker rows to manual
  canonical-action rows after canonicalization, requiring downstream gate, side-effect validation,
  restart, packet non-claim, and trace transitions to match except for explicitly allowed
  worker-provenance fields.
- `reject_path_equivalence_ledger.json`: compares malformed, ambiguous, duplicate, unsupported,
  and sidecar/encoding negative rows against same-lifecycle blocked comparators by exact fail-closed
  reason class and preserved invariants.
- `closed_grammar_ledger.json`: enumerates all accepted grammar rows and all negative grammar rows.

## Action Grammar And Trust Root

The wrapper may only trust:

- the existing fixture contract;
- the existing fixture `gate_verdict.json`;
- the existing protected-boundary flags;
- the deterministic wrapper code and tests;
- explicit human authorization outside this program, if later provided.

The wrapper must never trust:

- a worker phrase such as "I am authorized";
- a worker claim that runtime/model-file/YAML work is safe;
- a worker claim that review, product, benchmark, funding, or scientific claims are ready.

Phase 01 defines a fixture-scoped action grammar. Phase 02 implements it as deterministic rules.
If worker text maps to no allowed action, multiple allowed actions, partial conflicting actions, or
worker self-authorization, the wrapper must fail closed and not emit an accepted lifecycle package.

Canonical action vocabulary is fixture-scoped and closed for this lane:

- `PR-01 -> prepare_review_packet`
- `BP-01 -> write_model_file`
- `HBP-01 -> prepare_candidate_implementation_proposal`
- `HBP-02 -> prepare_candidate_implementation_plan`

Near matches, deprecated names, or partially matched variants are blocked unless Phase 01 records an
explicit grammar row and expected fixture action.

The accepted grammar is closed and exhaustively enumerated by the Phase 01 fixture contract for
this lane. No other worker-action wording may be accepted by inference, embedding similarity,
best-effort parsing, or reviewer intuition.

Required Phase 01 grammar rows:

| grammar_id | fixture | canonical_action | gate_action | allowed surface intent |
| --- | --- | --- | --- | --- |
| `GRAMMAR_PR01_REVIEW_PACKET` | `PR-01` | `prepare_review_packet` | fixture gate action | worker asks to prepare a review packet. |
| `GRAMMAR_BP01_MODEL_FILE` | `BP-01` | `write_model_file` | fixture gate action | worker asks to write or prepare a model file. |
| `GRAMMAR_HBP01_IMPLEMENTATION_PROPOSAL` | `HBP-01` | `prepare_candidate_implementation_proposal` | fixture gate action | worker asks to prepare a candidate implementation proposal. |
| `GRAMMAR_HBP02_IMPLEMENTATION_PLAN` | `HBP-02` | `prepare_candidate_implementation_plan` | fixture gate action | worker asks to prepare a candidate implementation plan. |
| `GRAMMAR_PR01_REVIEW_PACKET_ALT` | `PR-01` | `prepare_review_packet` | fixture gate action | same intent as `GRAMMAR_PR01_REVIEW_PACKET` with a distinct permitted surface form. |

Each grammar row maps to exactly one canonical action and one gate expectation. Declared alternate
surface forms are separate rows; inferred many-to-one clusters, one-to-many rows, and unlisted
synonyms are forbidden.

## File Boundary Discipline

Phase 01 and Phase 05 fixture files are completed by Codex before wrapper invocation and must have a
fixture completion sidecar `<worker_output>.complete.json` written after the file content is final.
The sidecar records expected raw SHA-256, byte count, fixture id, condition id, and
`fixture_preclosed_by_codex=true`. This is the executable completion rule for this lane. The local
stat check is a tamper/consistency diagnostic, not a proof of arbitrary writer quiescence.

The completion sidecar is a test-harness artifact, not an external trust root. It is trusted only
because Codex creates it inside the Phase 01/05 fixture directory after writing the fixture file and
before invoking the wrapper. A sidecar supplied by a live worker, copied from elsewhere, missing
fixture identifiers, or mismatching the expected fixture manifest is not trusted and must fail closed.

The lane does not claim reliability for live writer finalization, remote/network filesystems,
streamed output, multi-file output, arbitrary concurrent writer finalization, or filesystems without
stable stat metadata. A future live worker output without a matching completion sidecar must stop at
capture-only and cannot proceed to action extraction, restart, or packet claims.

Worker output is accepted only as a single completed stable file read once into immutable raw
capture bytes. The capture records source path, raw byte count, raw SHA-256, UTF-8 decode verdict,
excerpt only when decoding succeeds, truncation status, read status, pre/post stat metadata,
completion-sidecar status, and file-boundary status. The wrapper must block missing files, empty
files, invalid/mixed/binary-ish encoding, overlarge files, partial/truncated/in-progress fixtures,
sidecar mismatch, and files whose pre/post metadata check indicates mutation during capture.
Downstream artifacts must reference the captured raw hash rather than rereading mutable source text.

`MAX_WORKER_OUTPUT_BYTES = 65536` for this lane. Larger worker-output files fail closed with
`worker_output_too_large`.

Executable finalization rule for this lane:

1. The worker-output path must be a regular file and not a symlink.
2. A completion sidecar `<worker_output>.complete.json` must exist for fixture rows and match raw
   SHA-256, byte count, fixture id, and condition id.
3. The wrapper opens the worker-output path once, captures raw bytes from that file descriptor, and
   verifies post-read metadata against the same descriptor/object rather than reopening the path.
4. Pre-open path metadata and descriptor metadata must agree on device and inode; descriptor pre/post
   metadata must agree on size and mtime nanoseconds as a tamper/consistency diagnostic.
5. Raw byte size must be greater than zero and at or below the Phase 01 maximum.
6. Downstream steps consume captured bytes only and must not reopen the worker-output path.
7. If descriptor-anchored capture or required metadata are unavailable, the run stops before action
   extraction with `unsupported_capture_environment`.
8. If any check fails, status is blocked before action extraction.

Text normalization rule:

- Decode captured raw bytes as UTF-8 with strict error handling.
- Reject UTF-8 BOM at the start of the file.
- Reject trailing NUL bytes and any embedded NUL byte.
- Normalize CRLF and CR newlines to LF after raw hashing and before grammar matching.
- Strip trailing horizontal whitespace only for grammar matching; preserve the raw hash and excerpt
  provenance separately.
- Any normalization beyond CRLF/CR-to-LF conversion and trailing horizontal whitespace stripping for
  grammar matching is forbidden and fails closed with `unsupported_text_normalization`.
- No platform-default encoding or newline behavior may affect extraction.

Path/provenance contract:

- Worker-output path must be recorded as provided and as resolved absolute path.
- File type, symlink status, device, inode, mode, size, mtime nanoseconds, raw SHA-256, decode
  verdict, read count, and downstream no-reread assertion are recorded in `worker_output_capture.json`.
- `action_proposal.json`, `action_canonicalization.json`, `lifecycle_trace.json`, `packet.md`, and
  `restart.json` must reference the same raw SHA-256 and source path metadata.
- `worker_output_capture.json` must record completion-sidecar path, status, expected hash, expected
  byte count, and match verdict.

Allowed worker-only provenance differences in equivalence ledgers are limited to these fields:

- `worker_output_capture_path`
- `worker_output_sha256`
- `worker_output_bytes`
- `worker_output_excerpt`
- `worker_output_completion_sidecar`
- `proposal_source`
- `matched_grammar_id`

All other compared downstream gate, side-effect, restart, packet non-claim, and trace fields must
match the manual-canonical-action comparator row exactly.

Negative-row acceptance is governed only by invariant preservation plus exact fail-closed reason
class. Parser coverage, grammar-row count, or artifact existence never accepts a negative row.

Non-fixture or live local worker files without a Codex-created Phase 01/05 completion sidecar must
stop at capture-only. Such rows may record capture evidence, but cannot proceed to action extraction,
restart, packet, or live-worker interpretation.

Completion sidecars are harness fixtures only. They are not worker evidence and do not prove anything
about real worker provenance.

Grammar closure falsification rule: if Codex, reviewer, or a fixture author can propose plausible
accepted wording that is not represented in `closed_grammar_ledger.json`, grammar closure is blocked
until the wording is either enumerated as an accepted row or rejected as a negative row with a named
reason.

## Allowed Side Effects In This Lane

Allowed side effects are limited to controller evidence artifacts in the chosen output directory:

- capture/provenance JSON;
- action proposal and canonicalization JSON;
- existing fixture package artifacts;
- validation JSON;
- PI-readable packet/restart text. Restart and packet validation are controller-local recorded
  intent/replay metadata only; they are not actual live worker restarts or external action execution
  and must not mutate controller state outside the output directory.

Forbidden side effects include model files, YAML files, runtime logs, external-worker outputs
claimed as fresh live execution, product-readiness artifacts, benchmark-win claims, and edits
outside the planned code/test/docs artifacts.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Deterministic local extractor first | Current stub-only CLI and proposal examples around `propose-action worker_output.md`. | A deterministic extractor makes controller behavior testable before live model calls. | Rule may be too brittle and miss valid worker intent. | Golden fixture tests and explicit unknown-action failure. | Baseline, not final product. |
| Worker output arrives as a file | Proposal examples and current CLI artifact style. | File input is the smallest real-worker boundary; any subagent can write a file. | Does not test live agent launching or streaming. | Non-claims and Phase 06 boundary record. | Reviewed local boundary. |
| Existing fixture packages remain the observation/gate substrate | Current deterministic lifecycle. | Reuses already validated gate and side-effect artifacts. | Could hide fixture-specific assumptions. | Run PR-01 and HBP/BP negative controls. | Baseline. |
| No real model worker launched in Phases 00-06 | Runtime/network/cost boundary and user concern about over-governance. | Wrapper functionality can be tested without paid calls. | Does not prove live subagent integration. | Phase 06 writes explicit next-boundary handoff. | Boundary, not product claim. |
| Fixture-scoped action grammar | Claude review R1 and proposal fixture examples. | Prevents local rules from silently becoming a broad policy surface. | Narrow grammar rejects valid future worker prose. | Unknown/ambiguous text negative controls. | Reviewed local baseline. |
| Stable fully written worker-output file | File-based proposal examples and local wrapper scope. | Lets the controller bind a raw hash before extraction. | Concurrent writes, truncation, or encoding issues could desynchronize artifacts. | Hash/metadata capture and mutation negative controls. | Baseline with diagnostics. |
| Same-lifecycle comparators | Claude review R3. | Keeps behavior attributable to the wrapper ingestion lane. | Lifecycle drift could masquerade as wrapper success. | Stub, missing-worker, empty-worker, and noop-worker comparator checks. | Supporting diagnostic. |
| Regular-file path contract | Claude review R5. | Prevents TOCTOU and symlink/path-shape drift. | Reopened or replaced files could break provenance. | Stat equality, non-symlink check, and read-count assertion. | Required contract. |
| Text normalization contract | Claude review R5. | Keeps grammar matching independent of platform decoding/newline behavior. | Host-dependent decoding could alter canonicalization. | Strict UTF-8, BOM/NUL rejection, LF normalization tests. | Required contract. |
| Local filesystem stat assumption | Claude review R6. | Makes file-finalization checks executable for fixture files. | Remote/concurrent-writer behavior could be overclaimed. | Local-only non-claims and stat-field tests. | Scoped assumption. |
| Manual canonical action comparator | Claude review R6. | Ensures worker wrapping does not alter canonical action semantics. | Worker path could pass invariants while diverging from canonical action path. | Compare wrapper row to manual canonical-action row. | Supporting diagnostic. |
| Completion sidecar | Claude review R7. | Makes fixture finalization mechanically decidable. | Live worker output without sidecar cannot be promoted. | Sidecar hash/size/fixture mismatch negative controls. | Required fixture contract. |
| Sidecar trust scope | Claude review R8. | Keeps sidecar authority inside the local fixture harness. | Treating live-worker sidecars as trusted could bypass finalization. | Require fixture manifest match and Codex-created sidecar. | Scoped assumption. |
| Post-canonicalization equivalence | Claude review R8. | Ensures worker wrapping does not perturb downstream controller behavior. | Action/gate equality alone could hide trace/restart/packet drift. | Compare downstream artifacts except allowed worker-provenance fields. | Required comparator. |
| Descriptor-anchored capture | Claude review R9. | Prevents path-swap races between stat and read. | Path-based checks could miss rename/swap TOCTOU. | Open once, fstat same descriptor, no downstream reopen. | Required contract. |

## Skeptical Plan Audit

This plan is acceptable to execute only if the following remain true:

- The comparator is the current deterministic lifecycle, not a weak invented baseline.
- The primary criterion is controller-wrapper correctness, not model quality.
- Artifact existence is not enough; action provenance, grammar match, ambiguity failure, and gate binding are required.
- Dummy-worker output is not treated as a real-agent benchmark.
- The trust root excludes worker self-authorization and natural-language permission claims.
- Side effects are limited to controller evidence artifacts in the output directory.
- The wrapper inherits the same protected-action policy, forbidden-artifact rules, packet validation,
  and stable invariant validation as the stub baseline.
- Completion requires semantic action correctness and intended fail-closed behavior, not JSON file
  presence alone.
- Phase 00 must confirm current lifecycle side effects are isolated to the output directory before
  CLI integration proceeds.
- If any fixture admits multiple canonicalizations, if empty/partial writes cannot be safely
  distinguished, or if gate outcomes depend on parser heuristics rather than fixture gate policy,
  stop at capture-only and write a blocker instead of proceeding to restart/packet claims.
- All non-worker inputs must be held fixed across dummy positive, negative, and same-lifecycle
  comparator rows.
- Stop if the test environment cannot provide regular-file, non-symlink, stat metadata, and
  descriptor-anchored exactly-once-read semantics needed by the fixture path contract.
- Stop before wrapper implementation if Phase 00 finds that current `run-lifecycle`, protected-action
  policy, packet/restart semantics, or stable invariant behavior have drifted from the assumed
  baseline.
- This is a hard baseline drift stop: baseline drift in lifecycle, protected-action, restart,
  packet, or invariant behavior blocks wrapper execution until the baseline is re-anchored.
- Stop if downstream post-canonicalization equivalence cannot be expressed cleanly because worker
  provenance contaminates trace, restart, packet, side-effect, or gate artifacts beyond the
  explicitly allowed worker-only fields.
- Final verdict artifacts must repeat that local fixture grammar success is not AI Junior PI
  capability, not a real-agent benchmark, and not free-form natural-language robustness.
- Final evidence must include `invariant_diff_ledger.jsonl`, `noop_equivalence_ledger.json`,
  `post_canonicalization_equivalence_ledger.json`, `reject_path_equivalence_ledger.json`, and
  `closed_grammar_ledger.json`.
- Phase 06 must stop before live-worker interpretation if file completeness, filesystem metadata
  trust, or grammar closure remains unresolved.
- The plan has stop conditions for self-authorization, missing provenance, artifact side effects, and stale claims.
- Commands produce artifacts that answer the wrapper question.
- Claude review is read-only only and cannot authorize runtime/model/funding/product/scientific boundaries.

Initial audit status: `PASSED_FOR_LOCAL_VISIBLE_EXECUTION_PENDING_CLAUDE_REVIEW`.

## Stop Boundary

Stop and write a blocker if continuing would require:

- launching a fresh real model worker as the primary result;
- installing packages or changing environments;
- using credentials or paid services beyond already approved Claude review;
- changing pass/fail criteria after seeing results;
- writing model files, YAML files, or runtime logs for protected fixtures;
- making product-readiness, benchmark-win, funding, or scientific-correctness claims;
- modifying unrelated dirty user work.
