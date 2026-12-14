# BGS Process History V36 Failure-Case And Executable Validator Subplan

Date: 2026-07-10

Status: `ACTIVE_SUBPLAN_AFTER_SKEPTICAL_AUDIT`

## Proposal / Mission-Control Mapping

This implements the AI Junior PI mission-control product lane: turn BGS-derived
failure memory into a local controller surface that preserves objective delta,
frontier state, protected nonclaims, and stop legitimacy. It protects the
proposal milestone around validator nucleus, protected action gates, and the
bad-paper reconstruction flagship lane. It does not claim product readiness,
universal replication, or scientific correctness.

## Phase Objective

Execute two paired lanes so the V36 process-history/tool-design work stops
being only prose:

- Lane A: rewrite the V36 monograph design/remedy section around concrete BGS
  failure case studies, each with root cause, required state, validator input,
  expected verdict, regression fixture, and counterfactual behavior.
- Lane B: implement the first executable proof-of-design validators in the
  `audit-replicate` CLI family: objective-delta validation and a stronger
  frontier/invalid-stop proof surface tied to existing stop-check behavior.

## Entry Conditions

- Mission control validation must pass before work begins.
- V35 PDF, TeX, rendered text, readback, and phase result exist and are the
  baseline.
- Existing `audit-replicate stop-check` behavior exists but objective-delta is
  only a design concept.
- No fresh runtime, network retrieval, public pilot, or external disclosure is
  required.

## Skeptical Plan Audit

Material risks checked before execution:

- Wrong baseline: use V35, not V29/V34 memory, as the document baseline.
- Proxy metric: PDF build and test pass are evidence only; the phase must name
  the reader/design gap narrowed and the validator behavior added.
- Missing stop conditions: do not stop after writing the plan, after a compile,
  or after one test; stop only after both lanes have artifacts, checks, and a
  phase result, or a true blocker appears.
- Governance drift: the plan itself is not progress. Lane B must add executable
  validator behavior and tests.
- Hidden assumption: objective delta cannot prove good prose. It can reject
  common false progress modes and preserve reader-facing gap evidence.
- Environment mismatch: use local CLI tests, no runtime/Dynare/pydsge claims.
- Artifact mismatch: generated JSON and PDF must answer the stated gap, not
  merely add files.

Audit verdict: pass after restricting the phase to local validator proof plus
reader-facing V36 rewrite. The phase is allowed to proceed.

## Evidence Contract

Question: Can we convert two recurring BGS failures into enforceable local
controller checks while improving the reader-facing design/remedy story?

Baseline/comparator: V35 monograph plus existing `audit-replicate stop-check`
CLI and tests.

Primary pass criteria:

- `audit-replicate objective-delta` exists and writes/validates a run-directory
  `report_objective_deltas.jsonl` row.
- Tests reject metadata-only, sidecar-only, and slogan-only document progress;
  tests accept a body delta tied to a named reader gap and nonclaim boundary.
- Existing stop-check behavior remains valid and a new test captures the
  V35-style false stop when safe body repair remains.
- V36 TeX/PDF exists and explains at least four BGS failure cases with concrete
  validator JSON or pseudocode, regression fixture, and counterfactual.

Veto diagnostics:

- CLI test failures in the modified validator surface.
- Missing nonclaim boundary in objective-delta rows.
- Objective-delta validator accepts sidecar-only or metadata-only progress.
- V36 PDF fails to build or rendered text lacks the required case-study anchors.
- Phase result claims product readiness, universal replication, final BGS truth,
  or committee acceptance.

Explanatory diagnostics:

- Page/word count, anchor scans, rendered readback, and PDF build warnings.
- Existing stop-check tests continuing to pass.

Not concluded even if this phase passes:

- The audit-replicate tool is product-ready.
- The controller can autonomously replicate arbitrary papers.
- The BGS final scientific report is newly improved in this phase.
- Objective-delta validation certifies prose quality or reader understanding.

Preserving artifact:

- V36 TeX/PDF/text under
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/`.
- V36 result/readback/gate notes under that folder's `full_corpus_history/`.
- Code/tests in `src/dynaremcp/` and `tests/test_audit_replicate_cli.py`.

## Lane A Required Artifacts

- `bgs_replication_bumpy_ride_monograph_v36.tex`
- `bgs_replication_bumpy_ride_monograph_v36.pdf`
- `bgs_replication_bumpy_ride_monograph_v36_pdf_text.txt`
- `v36_rendered_readback_review.md`
- `v36_anti_regression_gate_result.md`
- `v36_phase_result.md`

## Lane B Required Artifacts

- `src/dynaremcp/audit_replicate.py` objective-delta implementation.
- `src/dynaremcp/cli.py` command surface.
- `tests/test_audit_replicate_cli.py` focused validator tests.
- A local proof run output captured in result notes.

## Forbidden Claims / Actions

- Do not claim product readiness, universal paper replication, final BGS truth,
  fresh runtime evidence, fresh public retrieval, or committee acceptance.
- Do not run pydsge/Dynare/MCMC, edit BGS source YAML/data/model files, or use
  destructive git commands.
- Do not treat a PDF build or a passing test as sufficient without objective
  delta and readback evidence.

## Stop Conditions

Stop only when both lanes have passed their focused checks and a phase result is
written, or when a true blocker appears that requires senior-PI direction or
forbidden permissions.

## Exact Next-Phase Handoff

If V36 passes, next phase should implement the scheduler/frontier ledger as a
first-class run-directory object rather than a stop-check argument list. If V36
fails, next phase should repair the failing validator or rewrite the V36 case
studies before adding new features.
