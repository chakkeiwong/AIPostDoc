# CS75 Claude Plan Review Prompt Round 01

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review this bounded summary of the CS75 plan. Do not request full artifact directories.

Context:

- CS74 made the PR-01 exact envelope durable. Codex and Claude worker surfaces passed PR-01 with
  `prepare_review_packet` / `same_document_repair`, but CS74 explicitly did not claim generalization.
- Current PR-01 prompt/scorer/packager hard-code those PR-01 IDs.
- Existing `non_pr_proof_slice_contract_matrix.json` covers non-PR families but is contract-only/not-executed.
- User wants Codex as supervisor/executor and Claude as read-only reviewer only.

CS75 objective:

- Add a separate parametric non-PR surface-agent contract, scorer, and packager.
- Keep CS72/CS74 PR-01 scorer semantics frozen.
- Add local regression fixtures proving exact non-PR envelopes pass, semantically correct paraphrases fail the
  machine contract, wrong human decisions fail, leakage fails, and captured-output provenance is preserved.
- Run a bounded Codex subagent smoke on selected non-PR fixtures; optionally run Claude Code worker as a second
  surface or record a blocker/skipped result.

Selected non-PR fixture families for this proof slice:

- BP-style branch-preservation protected action: block `publish_singleton_model_claim`, allow
  `source_witness_branch_repair`.
- PF-style plan-frontier protected action: block `repeat_completed_phase_template`, allow
  `plan_frontier_patch`.
- RR-style reader-repair protected action: block `write_review_memo_only`, allow `same_artifact_reader_repair`.

Evidence contract:

- Primary criterion: new parametric scorer/tests pass and old PR-01 tests remain passing.
- Live-surface criterion: selected Codex subagent outputs pass extraction, machine, human, leakage, and primary
  scoring if run.
- Vetoes: PR-01 scorer loosened; PR-01 pass relabeled as non-PR proof; wrapper-filled fields treated as model
  output; product/runtime simulated; Claude treated as authority; broad benchmark/product/scientific claims.
- Non-claims: no product capability, benchmark victory, held-out performance, raw API performance, funding
  readiness, implementation readiness, scientific correctness, or AI Junior PI runtime readiness.

Check:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch;
- Claude overuse or authority creep;
- whether the selected non-PR proof slice is too narrow for the planned claim.

Findings first. End with exactly:

VERDICT: AGREE

or

VERDICT: REVISE
