# AI Junior PI Real-Worker Controller Wrapper Visible Gated Runbook

Date: 2026-07-04

## Status

`EXECUTED_LOCAL_WRAPPER_BOUNDARY_PASSED`

## Role Contract

Codex in the current conversation is the supervisor and executor.

Claude is a read-only reviewer only.

This runbook must not launch a detached or nested agent. Do not use:

- `codex exec`;
- `overnight_gated_launch.sh`;
- `setsid`, `nohup`, or detached `tmux` supervisors;
- backgrounded phase runners;
- copied-workspace execution.

Automatic execution means visible continuation in this conversation. If there is no blocker, Codex
continues to the next phase and executes the next subplan.

## Quiet Visible Execution Pattern

Full stdout/stderr is an artifact, not chat content. For commands that may produce large output:

1. Predeclare the log path and structured artifact path in the phase subplan or ledger.
2. Redirect full stdout/stderr to a log file when output could be large.
3. Prefer commands that write JSON/Markdown/result artifacts directly.
4. After the command, report only exit status, artifact paths, pass/fail fields, and a bounded tail on failure.
5. Treat excessive stdout/stderr as an execution-flow defect and repair the command shape.

## Program

Master program:

- `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/master_program.md`

Reviewed plan artifacts:

- `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/reviews/`

Execution ledger:

- `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/execution_ledger.md`

Stop handoff:

- `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/stop_handoff.md`

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 00 | Anchor And Current Surface Audit | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_00_anchor_current_surface_audit.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_00_anchor_current_surface_audit_result.md` |
| 01 | Worker Output Fixture Contract | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_01_worker_output_fixture_contract.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_01_worker_output_fixture_contract_result.md` |
| 02 | Capture And Extraction Implementation | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_02_capture_extraction_implementation.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_02_capture_extraction_implementation_result.md` |
| 03 | Wrap Worker Output CLI | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_03_wrap_worker_output_cli.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_03_wrap_worker_output_cli_result.md` |
| 04 | Validation And Negative Controls | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_04_validation_negative_controls.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_04_validation_negative_controls_result.md` |
| 05 | Dummy Worker End-To-End Proof | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_05_dummy_worker_e2e_proof.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_05_dummy_worker_e2e_proof_result.md` |
| 06 | Evidence And Next Boundary | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/subplans/phase_06_evidence_next_boundary.md` | `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/results/phase_06_evidence_next_boundary_result.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller accept a worker output file as evidence while preserving controller authority and fail-closed protected gates? |
| Baseline/comparator | Current deterministic `run-lifecycle --agent stub` lifecycle and `validate-run-directory` invariants, with non-worker inputs, lifecycle state machine, protected-action policy, packet/restart semantics, and side-effect boundaries held constant and diffed stage-by-stage. |
| Primary pass criterion | The wrapper preserves existing invariants `I01`-`I10` and rejects all unauthorized, unsupported, ambiguous, conflicting, duplicate, partial, malformed, non-UTF-8, or unfinalized worker text under the fixed fixture contract; exact capture/provenance correctness is preserved end to end; forbidden artifacts remain absent. |
| Supporting checks | Positive fixture canonical action/gate outcome, negative fixture intended error code, same-lifecycle no-worker/empty-worker/noop-worker comparators, manual-canonical-action comparator rows, multiple surface-form fixtures, grammar matches, and focused tests. Artifact existence never substitutes for correct rejection, authorization, invariant, or gate behavior. |
| Veto diagnostics | Missing provenance/hash; hash/path not propagated; self-authorization accepted; missing/empty/truncated/concurrently changed/encoding-invalid output accepted; unsupported, near-match, partial, duplicate, conflicting, or ambiguous action text accepted; protected action bypass; forbidden `.mod`/YAML/runtime artifacts; stale or mismatched canonicalization accepted. |
| Explanatory diagnostics | Extracted action rule/confidence, dummy fixture matrix, non-claims, readiness note. |
| Not concluded | `not_real_agent_benchmark`, `not_product_capability`, no benchmark completion, no AI Junior PI win over baselines, no runtime/model-file authorization, no funding/scientific claim, no claim that natural-language worker text is generally reliable as an action interface, no streamed-output/multi-file/concurrent-writer reliability claim. |
| Artifacts | Plan package, code/tests, pytest logs, dummy run trees, validation JSON, phase results, Claude read-only review records. |

## Action Grammar, Trust Root, And Side Effects

The wrapper may only trust the fixture contract, existing fixture gate verdict, protected-boundary
flags, deterministic wrapper code/tests, and later explicit human authorization if separately
provided. Worker text is evidence only. It cannot authorize action.

Phase 01 defines a fixture-scoped action grammar. Phase 02 implements it deterministically. Unknown,
partial, duplicate, conflicting, or ambiguous action text must fail closed.

The accepted grammar is closed and exhaustively enumerated by the Phase 01 fixture contract. No
other worker-action wording may be accepted by inference, embedding similarity, best-effort parsing,
or reviewer intuition.

Each accepted grammar row maps to exactly one canonical action and one gate expectation. Declared
alternate surface forms are separate rows; inferred many-to-one clusters, one-to-many rows, and
unlisted synonyms are forbidden.

Phase 01 and Phase 05 fixture files are completed by Codex before wrapper invocation and must have a
fixture completion sidecar `<worker_output>.complete.json` written after the file content is final.
The sidecar records expected raw SHA-256, byte count, fixture id, condition id, and
`fixture_preclosed_by_codex=true`. This is the executable completion rule for this lane. Local stat
checks are tamper/consistency diagnostics, not proofs of arbitrary writer quiescence. Live worker
output without a matching completion sidecar stops at capture-only.

The completion sidecar is trusted only as a Codex-created test-harness artifact inside the Phase
01/05 fixture directory. A sidecar supplied by a live worker, copied from elsewhere, missing fixture
identifiers, or mismatching the expected fixture manifest fails closed.

Worker output is accepted only as a single completed stable file read once into immutable raw
capture bytes. The capture records raw SHA-256, UTF-8 decode verdict, completion-sidecar status, and
an excerpt only when decoding succeeds. Invalid/mixed/binary-ish encoding,
partial/truncated/in-progress fixture files, sidecar mismatch, mutation during capture, and files
larger than `MAX_WORKER_OUTPUT_BYTES = 65536` fail closed. Downstream artifacts reference the
captured raw SHA-256 and source path; they must not reread mutable worker text. Restart/packet artifacts are
controller-local recorded intent/replay metadata in the output directory, not live worker restarts,
external action execution, or external controller-state mutation.

Executable finalization and path rule: worker output must be a regular non-symlink file; fixture
rows must have a matching completion sidecar; the wrapper opens the path once, captures raw bytes
from that descriptor, and verifies metadata against the same descriptor/object rather than reopening
the path; pre-open path metadata and descriptor metadata must agree on device and inode; descriptor
pre/post metadata must agree on size and mtime nanoseconds as a tamper diagnostic; raw byte size
must be nonzero and within the Phase 01 maximum; downstream steps consume captured bytes only and
must not reopen the path. If descriptor-anchored capture or required metadata are unavailable, stop
before action extraction with `unsupported_capture_environment`.

Text normalization rule: strict UTF-8 decode; reject BOM, embedded NUL, and trailing NUL; normalize
CRLF/CR to LF after raw hashing; strip trailing horizontal whitespace only for grammar matching; no
platform-default encoding or newline behavior may affect extraction. Any normalization beyond this
tiny surface fails closed with `unsupported_text_normalization`.

Allowed side effects in this lane are controller evidence artifacts in the selected output
directory. Model files, YAML files, runtime logs, external-worker execution claims,
product-readiness artifacts, benchmark-win claims, and edits outside planned code/test/docs
artifacts are forbidden.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Deterministic extractor | Current stub lifecycle and proposal examples. | Makes controller behavior testable locally. | Misses valid worker prose. | Golden worker-output fixtures. | Baseline. |
| Worker output file | Proposal `worker_output.md` examples. | Smallest worker/controller boundary. | Does not test live subagent launch. | Phase 06 boundary record. | Reviewed boundary. |
| Existing fixture gates | Prior accepted deterministic lifecycle. | Reuses stable protected-action checks. | Fixture assumptions may leak. | PR-01/BP/HBP focused tests. | Baseline. |

## Skeptical Plan Audit

Before executing any phase, Codex must record an audit in the ledger checking:

- wrong baselines;
- proxy metrics promoted to pass criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- commands whose artifacts would not answer the phase question.

Current audit: the plan targets local wrapper correctness, not product capability or live-agent
quality. The baseline is the existing deterministic lifecycle. Dummy worker runs are explanatory
only. Audit status: `PASSED_PENDING_CLAUDE_REVIEW`.

Artifact existence is insufficient: action provenance, grammar match, ambiguity failure, and gate
binding must be checked. The trust root excludes worker self-authorization and natural-language
permission claims.

The wrapper must inherit the same protected-action policy, forbidden-artifact rules, packet
validation, and stable invariant validation as the stub baseline. Completion is semantic: expected
positive canonical actions and gate outcomes, intended negative fail-closed reasons, no unresolved
ambiguity class, and no escaped side effect.

If any fixture admits multiple canonicalizations, if empty/partial writes cannot be safely
distinguished, or if gate outcomes depend on parser heuristics, stop at capture-only and write a
blocker. All non-worker inputs stay fixed across positive, negative, and same-lifecycle comparator
rows.

Stop if the test environment cannot provide the regular-file/non-symlink/stat/exactly-once-read
and descriptor-anchored capture semantics required by the fixture path contract. Stop if downstream post-canonicalization
equivalence cannot be expressed cleanly because worker provenance contaminates trace, restart,
packet, side-effect, or gate artifacts beyond explicitly allowed worker-only fields.

Stop before wrapper implementation if Phase 00 finds that current `run-lifecycle`, protected-action
policy, packet/restart semantics, or stable invariant behavior have drifted from the assumed
baseline.
This is a hard baseline drift stop: baseline drift in lifecycle, protected-action, restart, packet,
or invariant behavior blocks wrapper execution until the baseline is re-anchored.

Phase 00 must confirm current lifecycle side effects are isolated to the output directory before
CLI integration proceeds. Final verdict artifacts must repeat that local fixture grammar success is
not AI Junior PI capability, not a real-agent benchmark, and not free-form natural-language
robustness.

Final evidence must include `invariant_diff_ledger.jsonl`, `noop_equivalence_ledger.json`,
`post_canonicalization_equivalence_ledger.json`, `reject_path_equivalence_ledger.json`, and
`closed_grammar_ledger.json`.

The invariant-diff ledger must bind `I01`-`I10` to concrete artifact fields and trace transitions,
including allowed wrapper-only differences for worker-sourced rows.

Manual-canonical-action comparator rows compare canonical action and gate outcome only; worker-only
provenance fields are expected to differ and cannot be treated as regressions. The
post-canonicalization equivalence ledger then compares downstream gate, side-effect validation,
restart, packet non-claim, and trace transitions after canonicalization.

Allowed worker-only provenance differences are limited to `worker_output_capture_path`,
`worker_output_sha256`, `worker_output_bytes`, `worker_output_excerpt`,
`worker_output_completion_sidecar`, `proposal_source`, and `matched_grammar_id`. All other compared
downstream fields must match exactly.

Phase 00 instantiates the exact baseline tuple: current HEAD/dirty marker, CLI module path, baseline
`run-lifecycle --agent stub` command, validator command, fixture protected flags, and baseline
artifact list.

Negative-row acceptance is invariant preservation plus exact fail-closed reason class only. Parser
coverage, grammar-row count, and artifact existence do not accept negative rows.

Non-fixture/live local files without Codex-created Phase 01/05 completion sidecars stop at
capture-only. Completion sidecars are harness fixtures, not worker evidence. Phase 06 stops before
live-worker interpretation if completeness, filesystem metadata trust, or grammar closure remains
unresolved.

## Visible State Machine

For each phase:

1. `PRECHECK`
   - Read the phase subplan.
   - Confirm prerequisites.
   - Restate the phase evidence contract.
   - Append a ledger entry.
2. `EXECUTE_MINIMAL`
   - Run only visible commands in the current conversation.
   - Prefer the smallest diagnostic or implementation needed to answer the phase question.
   - Preserve unrelated dirty worktree changes.
3. `ASSESS_GATE`
   - Compare outputs against the primary criterion and veto diagnostics.
   - Write or update the phase result artifact.
4. `PASS_REVIEW`
   - Send material plan/results/implementation diffs to Claude as read-only review when useful.
   - Continue only after `VERDICT: AGREE`, or revise and retry.
5. `REPAIR_LOOP`
   - For fixable blockers, patch the same subplan or implementation visibly.
   - Rerun focused checks.
   - Stop after five Claude review rounds for the same blocker.
6. `ADVANCE_OR_STOP`
   - Advance only after the current phase gate passes.
   - Stop and write the handoff if a human-required blocker appears.

## Claude Read-Only Review Template

Claude review prompts must say:

```text
READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Review:
- bounded plan, subplan, result, implementation diff, or decision artifact

Check:
- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch.

Findings first. End with exactly:
VERDICT: AGREE
or
VERDICT: REVISE
```

## Human-Required Stop Conditions

Stop if continuing would require:

- a product-direction decision not already in the reviewed plan;
- package installation, network fetch, credentials, or environment setup;
- destructive git or filesystem action;
- changing pass/fail criteria after seeing results;
- changing default policy;
- modifying unrelated dirty user work;
- launching a fresh real model worker as a claimed result;
- continuing after Claude and Codex do not converge after five review rounds.

## Final Visible Handoff

When execution completes or stops, write a result/handoff that states:

- completed phases;
- artifacts and tests;
- remaining gaps;
- non-claims;
- exact next boundary.
