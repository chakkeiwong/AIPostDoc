# Scholarly Harness H7R2 Veto: Clean Restart Reset Memo

Date: 2026-07-20

Status: `RESET_READY_NEW_HARNESS_REPAIR_REQUIRED`

## Mission

Develop a reusable long-horizon scholarly-authoring behavior that preserves
technical content and source/math fidelity while making the reader's argument
learnable. The harness is an experimental instrument for that mission; it is
not itself a readability result and it must not be applied to the live M7
industry-DSGE dossier until a valid comparison justifies that action.

## Last Valid State

- Historical H7 remains immutable development evidence:
  `/tmp/scholarly_harness_h7/live_comparison_2026_07_20_v2`.
- Revised H7R2 contract:
  `tests/fixtures/scholarly_harness/h7r2/h7_contract.json`.
- H7R2 closeout run:
  `/tmp/scholarly_harness_h7r2_live_2026_07_20`.
- H7R2 result:
  `docs/AIpostdoc/results/ai_junior_pi_long_horizon_scholarly_authoring_harness_h7r2_result_2026_07_20.md`.
- H7R2 contract hash:
  `0f71ceec6106e3757d06c8cfb3a7b4ab4b8f3e267b0aa67e10ad337accef6591`.
- H7R2 was authorized for 74 attempts and consumed 12 attempts: 10 accepted,
  2 failed-counted.
- f101 C1 completed both units with independent verifier acceptance.
- f101 B0 unit-001 completed after one malformed verifier response was preserved
  and retried in a distinct immutable attempt directory.

## True Blocker

B0 unit-002 used a persistent conversational worker. The worker edited and
compiled the active unit, but its readback omitted a required post-edit page.
The controller rejected the readback. Because the persistent thread and
workspace had already advanced, the frozen recovery path correctly refused to
retry or restore the action. Manually changing the SQLite state, replaying the
thread, or copying a candidate would invalidate the comparison.

Classification:

```text
continuation_veto_b0_persistent_edit_readback_state_unknown
```

This is an engineering comparison veto. It is not evidence against the
scholarly argument, against C1, or against the research direction.

## Repository State Policy

The repository now distinguishes durable claim-supporting artifacts from
generated runtime output.

Track:

- source code, tests, contracts, manifests, plans, reset memos, result notes;
- source PDFs and technical reading notes that support a named scholarly claim;
- reader-facing TeX/PDF artifacts and durable provenance/code registries.

Ignore:

- run/controller workspaces, locks, SQLite state, packet copies, raw streams;
- LaTeX auxiliaries and generated render/contact-sheet surfaces;
- caches, generated figures, numerical arrays, sampler outputs, and smoke-run
  directories;
- downloaded mirrors or third-party working trees unless a durable manifest or
  reading note makes them claim-supporting evidence.

Existing tracked files are preserved even when a new ignore rule matches them.
No generated output should be staged merely because it exists locally.

## Clean Restart Frontier

The next agent must not resume H7R2. The next frontier is a new engineering
repair revision:

1. Define persistent-worker edit validation so a pagination/readback failure is
   detected before thread/workspace advancement, or is closed atomically as a
   comparison veto without leaving a logical action `running`.
2. Add a regression test for exactly this B0 failure path.
3. Recompute the implementation manifest and create a new fixture/contract
   namespace. Do not mutate H7R2 or reuse its outputs as a fresh comparison.
4. Run deterministic tests and preflight only. Request new model authorization
   only after the revised contract and worst-case budget pass.

Do not edit M7, integrate the harness into the readability skill, build a DSGE
model, calibrate, simulate, estimate, publish, or claim whole-document
readability from the partial H7R2 evidence.

## Restart Checklist

```text
read mission control and this memo
-> verify H7R2 remains immutable evidence
-> audit overlapping worktree changes
-> repair persistent-worker recovery boundary
-> add failure-path test
-> create new contract/manifest namespace
-> run full deterministic suite and preflight
-> stop at the new authorization boundary
```

## Repository Reset Closure

The cleanup commit associated with this reset keeps claim-supporting source
copies, technical notes, manifests, selected audited code, reader-facing
TeX/PDF, tests, contracts, plans, and result records under version control.
It ignores reproducible runtime workspaces, locks, SQLite state, LaTeX
intermediates, generated render surfaces, numerical arrays, sampler outputs,
unpacked third-party trees, notebooks, and downloaded archives. The compact
three-industry baseline summaries and run manifest remain tracked because they
are the evidence cited by the historical S1 result. Existing unrelated dirty
tracked files are intentionally not part of the reset commit.

After the commit, a clean restart means:

```text
read this memo and mission control
-> inspect the new repair namespace
-> run deterministic tests only
-> stop at the next authorization boundary
```

## Skeptical Cleanup Audit

The cleanup was checked against the current worktree rather than an assumed
file list. The promotion criterion is whether a path supports a named claim,
reproduction, source/math provenance, reader-facing exposition, or deterministic
tests; extension, size, and location are not sufficient by themselves. Runtime
directories, locks, caches, intermediates, generated plots/arrays, unpacked
third-party trees, archives, notebooks, and controller drafts are ignored, not
deleted. The compact S1 result files are the one deliberate runtime exception
because the historical result cites them. No unrelated tracked modification is
part of the cleanup commit, and the reset does not authorize fresh model or
worker execution.
