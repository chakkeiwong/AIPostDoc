# BGS Process-History V35 Design Remedy Blueprint Subplan

Date: 2026-07-09

Status: `EXECUTION_PLAN_ACTIVE`

## Phase Objective

Repair the design and remedy part of the BGS process-history monograph so it
does not merely say that future agents need better plans, validators, or
runbooks. The V35 body must explain the concrete engineering blueprint for the
future `audit-replicate` controller: product architecture, run-directory memory,
scheduler/frontier behavior, state objects, validators, CLI surfaces, regression
fixtures, and implementation milestones.

## Entry Conditions

- V34 exists as the current longform candidate:
  `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v34.tex`.
- V34 compiled and passed local mechanical checks in the previous phase.
- The user rejected the design/remedy part as still below the agreed standard.
- Mission-control validation passed locally for the repository control plane.
- The failure register and controller requirement memory are available and must
  be treated as design inputs, not as appendix filler.

## Skeptical Plan Audit

### Risks

- The patch could add another layer of design prose without mechanism.
- The patch could retreat into file/path inventories and become unreadable.
- The patch could shrink the hard design material to avoid errors.
- The patch could claim product readiness merely because the CLI skeleton exists.
- The patch could describe validators without tying them to concrete state
  fields, verdicts, fixture failures, and current local implementation surfaces.

### Repairs Before Execution

- Preserve the V34 longform body and create V35 as a successor, not a small
  replacement.
- Write reader-facing chapters, not sidecar-only matrices.
- Every new design claim must include at least one of: state object, data-flow
  contract, scheduler transition, CLI command surface, validator verdict, kill
  test, or implementation milestone.
- Separate implemented local skeleton surfaces from missing product behavior.
- Preserve nonclaims: no product readiness, no universal replication, no final
  BGS truth, no fresh runtime or public retrieval.

### Audit Verdict

`PASSED_WITH_REPAIR_CONSTRAINTS`: execution may proceed only as a V35 body
rewrite plus rendered checks. Planning-only work does not satisfy this phase.

## Evidence Contract

Scientific/engineering question:

> Does V35 make the design/remedy part concrete enough that a developer could
> see how to build the controller and a PI could see why the proposed mechanisms
> would prevent the BGS failure modes?

Baseline/comparator:

- V34 design/remedy chapters.
- Failure modes FM01--FM16 in
  `docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md`.
- Requirement memory in
  `full_corpus_history/controller_requirement_memory_from_deep_forensics.md`.
- Current local CLI skeleton in `src/dynaremcp/audit_replicate.py` and
  `tests/test_audit_replicate_cli.py`.

Primary pass criterion:

- V35 compiled PDF exists and the design/remedy section contains concrete
  architecture, lifecycle, state contracts, scheduler behavior, validator
  data contracts, CLI-surface mapping, regression fixture mapping, and product
  milestones.

Veto diagnostics:

- No compiled PDF.
- No reader-facing body delta in the design/remedy section.
- Design remains slogans without mechanisms.
- Design claims product readiness for the current skeleton.
- Report regresses to artifact lists or a short safe substitute.

Explanatory diagnostics:

- Page count and word count.
- Anchor scans for scheduler, frontier queue, state objects, validator
  contracts, CLI surfaces, regression fixtures, and implementation milestones.
- Rendered readback against failure register.

What will not be concluded:

- Product readiness of `audit-replicate`.
- General automatic replication capability.
- Final BGS scientific truth.
- Fresh public-source retrieval, runtime execution, or posterior validation.

Preserving artifact:

- V35 TeX, V35 PDF, V35 extracted text, V35 anti-regression gate result, V35
  rendered readback review, and V35 phase result.

## Required Artifacts

- `bgs_replication_bumpy_ride_monograph_v35.tex`
- `bgs_replication_bumpy_ride_monograph_v35.pdf`
- `bgs_replication_bumpy_ride_monograph_v35_pdf_text.txt`
- `full_corpus_history/v35_anti_regression_gate_result.md`
- `full_corpus_history/v35_rendered_readback_review.md`
- `full_corpus_history/v35_phase_result.md`

## Required Checks

- `latexmk -pdf -interaction=nonstopmode bgs_replication_bumpy_ride_monograph_v35.tex`
- `pdftotext bgs_replication_bumpy_ride_monograph_v35.pdf bgs_replication_bumpy_ride_monograph_v35_pdf_text.txt`
- `pdfinfo bgs_replication_bumpy_ride_monograph_v35.pdf`
- Anchor scan for the new design blueprint terms.
- Manual rendered-text readback against the failure register.

## Forbidden Claims And Actions

- Do not claim final memoir acceptance solely from compile success.
- Do not claim `audit-replicate` product readiness.
- Do not claim universal paper replication.
- Do not claim the current local CLI skeleton is a long-running autonomous
  supervisor.
- Do not run fresh BGS runtime, public retrieval, or broad MCMC.
- Do not replace reader-facing prose with dense artifact/path tables.

## Handoff Conditions

Pass to close this phase:

- V35 PDF and text extract exist.
- Checks pass or any build failure is repaired.
- The new design/remedy body has a real objective delta over V34.
- The phase result states remaining gaps honestly.

Stop conditions:

- Build failure that cannot be repaired locally.
- File permission or environment blocker.
- Discovery that the desired change requires fresh runtime/public retrieval or
  product implementation outside this document phase.
