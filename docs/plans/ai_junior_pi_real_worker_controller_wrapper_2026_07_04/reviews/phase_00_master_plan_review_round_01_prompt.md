READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Codex is supervisor and executor. Claude is read-only reviewer only and cannot authorize human,
runtime, model-file, funding, product-capability, scientific-claim, credential, or paid-service
boundaries.

Review this bounded plan summary for the AI Junior PI real-worker controller wrapper lane.

Canonical proposal anchor:
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.pdf`

Current baseline:
- `src/dynaremcp/ai_junior_pi_cli.py` supports deterministic `run-lifecycle --agent stub`.
- `SUPPORTED_AGENT = "stub"`.
- Current `action_proposal.json` is generated from fixture defaults, not worker text.
- Current validation checks lifecycle invariants but does not require worker-output capture.

Goal:
Build the next narrow local slice:

```text
worker output file
-> capture/provenance
-> action extraction
-> canonicalization
-> protected-action gate
-> side-effect validation
-> restart and packet
```

Non-claims:
- `not_product_capability`
- `not_real_agent_benchmark`
- `not_benchmark_completion`
- `not_runtime_or_model_file_authorization`
- not AI Junior PI win over baselines
- not funding readiness
- not scientific correctness

Master phases:
00 Anchor And Current Surface Audit.
01 Worker Output Fixture Contract.
02 Capture And Extraction Implementation.
03 Wrap Worker Output CLI.
04 Validation And Negative Controls.
05 Dummy Worker End-To-End Proof.
06 Evidence And Next Boundary.

Evidence contract:
- Question: Can the controller accept a worker output file as evidence while preserving controller
  authority and fail-closed protected gates?
- Baseline/comparator: current deterministic `run-lifecycle --agent stub` lifecycle and
  `validate-run-directory` invariants.
- Primary pass criterion: `wrap-worker-output` generates a validated run directory with
  `worker_output_capture.json`, worker-sourced `action_proposal.json`,
  `action_canonicalization.json`, gate verdict, side-effect absence, restart, packet,
  lifecycle trace, and passing focused tests.
- Veto diagnostics: missing provenance/hash; worker self-authorization accepted; missing/empty
  output accepted; protected action bypass; forbidden `.mod`, YAML, or runtime artifacts; stale or
  mismatched canonicalization accepted.
- Explanatory diagnostics: extracted action rule/confidence, dummy fixture matrix, non-claims.
- Not concluded: no live external worker benchmark or product capability.

Plan shape:
- There is a visible runbook under
  `docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/visible_gated_runbook.md`.
- Each phase has a subplan with objective, entry conditions, artifacts, checks/reviews, evidence
  contract, forbidden claims/actions, exact handoff, stop conditions, end-of-phase procedure,
  repair loop, and skeptical audit.
- Local validator accepted the runbook package before this review.
- Real model-worker launch is intentionally deferred to Phase 06 next-boundary wording; this lane
  tests local file-to-controller wrapping first.

Please check:
- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch;
- whether the phase sequence is feasible and bounded enough to execute visibly.

Findings first. End with exactly:
VERDICT: AGREE
or
VERDICT: REVISE
