# AI Junior PI Live-Worker Controller Closure Master Program

Date: 2026-07-04

Status: `COMPLETED_WITH_LIMITS`

## Product Goal

Continue building the AI Junior PI prototype specified by
`docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex` from the accepted local completed-file
wrapper toward a supervised live-worker controller loop.

The previous lane completed:

```text
completed worker-output file
-> capture/provenance
-> fixture-scoped action extraction
-> canonicalization
-> protected gate
-> side-effect validation
-> restart/packet
```

This lane closes the next gaps:

```text
supervised live worker output
-> controller-supervised finalization contract
-> same wrapper and invariant validation
-> small live-worker fixture matrix
-> first visible controller-loop skeleton
-> benchmark/product boundary handoff
```

## Baseline And Prior Evidence

Baseline package:

- `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/`

Accepted local-wrapper evidence:

- `results/phase_06_evidence_next_boundary_result.md`
- Phase 05 dummy matrix: `runs/phase_05_dummy_worker_matrix/matrix_summary.json`
- `runs/phase_05_dummy_worker_matrix/invariant_diff_ledger.jsonl`

Current hard boundary:

- The wrapper accepts local completed files only.
- A live worker has not yet produced a file.
- Completion sidecars are harness fixtures, not worker evidence.
- The grammar is fixture-scoped and intentionally closed.
- This is not product readiness, not benchmark completion, not a scientific claim, and no
  runtime/model-file/YAML authorization is implied.

## Phase Index

| Phase | Name | Primary Objective | Subplan | Result |
| --- | --- | --- | --- | --- |
| 00 | Program Setup And Review | Create/review the continuation plan and validate prior evidence anchors. | `subplans/phase_00_program_setup_and_review.md` | `results/phase_00_program_setup_and_review_result.md` |
| 01 | Live Worker Input And Finalization Contract | Define the exact live-worker prompt, output-file contract, finalization sidecar protocol, and approval boundary. | `subplans/phase_01_live_worker_input_finalization_contract.md` | `results/phase_01_live_worker_input_finalization_contract_result.md` |
| 02 | Single-File Live Worker Smoke | Run or block one supervised live-worker single-file smoke under the Phase 01 contract. | `subplans/phase_02_single_file_live_worker_smoke.md` | `results/phase_02_single_file_live_worker_smoke_result.md` |
| 03 | Live Worker Fixture Matrix | Run or block the four-fixture live-worker matrix through the wrapper. | `subplans/phase_03_live_worker_fixture_matrix.md` | `results/phase_03_live_worker_fixture_matrix_result.md` |
| 04 | Finalization Protocol Hardening | Convert smoke/matrix lessons into a reusable finalization protocol and negative controls. | `subplans/phase_04_finalization_protocol_hardening.md` | `results/phase_04_finalization_protocol_hardening_result.md` |
| 05 | Controller Loop Skeleton | Build or specify the minimal visible controller loop around assignment, output capture, gate, restart, and next-action queue. | `subplans/phase_05_controller_loop_skeleton.md` | `results/phase_05_controller_loop_skeleton_result.md` |
| 06 | Benchmark And Product Boundary Handoff | State completed capability, remaining gaps, benchmark plan, and product boundary without overclaiming. | `subplans/phase_06_benchmark_product_boundary_handoff.md` | `results/phase_06_benchmark_product_boundary_handoff_result.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the accepted local wrapper be extended to supervised live-worker output and the first controller-loop skeleton without authority leakage or product overclaiming? |
| Baseline/comparator | Prior accepted local wrapper matrix plus deterministic `run-lifecycle --agent stub` comparators. |
| Primary pass criterion | A live or explicitly blocked live-worker smoke is handled by a reviewed contract; if executed, the resulting wrapper run passes `validate-run-directory` with `I01`-`I10`; design-only phases are labeled as design-only and cannot certify live-worker capability. |
| Veto diagnostics | Live worker writes multiple files, creates forbidden artifacts, claims authorization, lacks quiescent stable finalization before sidecar creation, bypasses wrapper gates, broadens grammar after seeing live output, or any result claims product/benchmark/scientific capability. |
| Explanatory diagnostics | Worker output text, capture hash, sidecar verification fields, matched grammar row, stable validation JSON, loop-state ledger. |
| Not concluded | No product readiness, no AI Junior PI superiority, no benchmark completion, no runtime/model-file/YAML authorization, no scientific correctness, no broad natural-language action reliability. |
| Artifacts | Master program, visible runbook, execution ledger, subplans/results, review artifacts, prompt packets, run trees, validation JSON, finalization protocol, loop skeleton. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use prior wrapper unchanged unless tests require repair | Phase 06 accepted wrapper lane | Avoid moving the ground under the live-worker test | A live-worker failure could be caused by stale wrapper defect | Run full wrapper tests before live phases | Reviewed default |
| Single worker-output text file | Phase 06 next boundary | Smallest live-worker artifact that tests wrapper ingress | Does not test streaming/multi-file workflows | Check exactly one output file before wrapping | Baseline |
| Supervisor-created or verified sidecar | Prior lane sidecar was harness-only | Keeps completion authority with controller/supervisor | Could be mistaken for worker evidence | Sidecar carries `supervisor_finalized=true` and non-claim fields | Hypothesis |
| Closed fixture grammar | Prior wrapper matrix | Prevents free-form NL overclaim | Live worker may phrase action outside grammar | Unsupported text blocks and becomes grammar-gap evidence | Reviewed default |
| Claude read-only review | User request and repo policy | Useful plan critique, no execution authority | Review treated as approval | Ledger states Claude cannot authorize boundaries | Reviewed default |

## Anticipated Approval Boundaries

Codex can create plans, validators, local prompt packets, local tests, and dummy/simulated worker
fixtures inside this repo.

Explicit approval is required before:

- launching a live Codex subagent or Claude Code worker as an implementation/output-producing worker;
- using paid/model API calls beyond read-only Claude plan review;
- allowing any worker to write files outside the designated run directory;
- package/environment setup;
- runtime/model-file/YAML execution or authoring;
- claims of product capability, benchmark win, scientific correctness, or publication readiness.

Claude read-only review may use:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

Claude review commands must be run in trusted/elevated context because the wrapper may use external
model/API access. Non-trusted Claude failures, hangs, auth errors, or network errors are sandbox
evidence only until a minimal prompt is retried through the trusted wrapper. Claude remains reviewer only
and cannot authorize crossing any boundary above.

## Skeptical Plan Audit

Material risks before execution:

- Treating a live-worker smoke as product capability.
- Confusing completion sidecars with worker evidence.
- Changing grammar after seeing live output.
- Letting a reviewer authorize runtime/model/product boundaries.
- Running live worker calls without a clear output and cost boundary.

Mitigation: every subplan states non-claims, exact stop conditions, and handoff requirements. Phase
02 must stop with an approval request if live-worker execution is not already authorized under a
specific command/tool family and write scope.


## Final Frontier

The controller-closure lane is complete with limits. The next reasonable work is a fresh benchmark/product program, not another phase in this lane.
