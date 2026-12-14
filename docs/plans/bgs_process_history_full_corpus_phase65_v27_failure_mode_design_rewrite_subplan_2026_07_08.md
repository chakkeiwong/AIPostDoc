# Phase 65 Subplan: V27 Failure-Mode Register And Design-Mechanism Rewrite

Date: 2026-07-08

Status:

```text
DRAFT_PHASE65_V27_FAILURE_MODE_DESIGN_REWRITE_SUBPLAN
```

## Phase Objective

Produce V27 of the BGS process-history and audit-replicate tool-design
monograph by repairing the V26 design weakness. V26 is useful as a fresh
structure checkpoint, but the design and proposed-fix chapters remain too
compressed: they often move directly from observed failure to sensible
controller object without enough root-cause analysis, mechanism specification,
validator detail, or worked BGS example.

V27 must first record the recurring failures in a reusable failure-mode
register, then run a preflight against those failures, then rewrite the design
part so each mechanism is earned by failure evidence and specified as something
a future controller can implement and test.

## Entry Conditions Inherited From Previous Phase

- V26 TeX/PDF/text exist and build.
- V26 is the current checkpoint with a longform completeness limit.
- User critique after V26 is accepted as correct: V26 repaired structure but
  not design depth.
- Audit-replicate and repository mission-control validators accepted before
  Phase 65.
- Claude review remains unavailable for workspace-content review under the
  current disclosure boundary; use local skeptical review unless explicit
  disclosure approval is later supplied.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase65_v27_failure_mode_design_rewrite_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_phase65_v27_visible_gated_runbook_2026_07_08.md
docs/reviews/bgs_process_history_v27_local_skeptical_review_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_failure_mode_preflight.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_design_mechanism_traceability_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase65_result.md
```

## Required Checks, Tests, And Reviews

- Skeptical plan audit before prose execution.
- Failure-mode register before V27 acceptance.
- V27 failure-mode preflight before TeX body rewrite.
- Design traceability audit:
  - every major mechanism has failure evidence;
  - each mechanism states root cause and invariant;
  - each mechanism specifies inputs, state fields, algorithm, validator,
    kill test, and residual risk;
  - each mechanism includes a BGS/process-history example.
- PDF build with `latexmk -pdf`.
- Text extraction with `pdftotext`.
- Objective-delta audit against V26.
- Rendered readback by senior PI, first-year PhD student, future tool
  developer, and skeptical reviewer personas.
- Focused controller tests: `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Audit-replicate mission-control validator:
  `python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`.
- Repository mission-control validator:
  `python3 docs/AIpostdoc/validate_mission_control.py`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V27 turn V26's weak design part into failure-case-driven engineering design? |
| Baseline | V26 fresh-structure checkpoint: coherent, but design analysis remains too handwavy. |
| Primary criterion | V27 builds, extracts, and passes failure-register, preflight, traceability, objective-delta, and rendered-readback gates. |
| Veto diagnostics | Failure register is generic; V27 hides V26's failure; mechanisms lack root cause, implementation contract, or kill test; design cannot become state/artifact/CLI/test; PDF build is treated as enough; raw artifact filler returns; overclaims appear. |
| Explanatory diagnostics | Page/word counts, heading comparison, mechanism traceability counts, body-delta examples, tests, validators, readback comments. |
| Not concluded | Product readiness, universal replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, exact full BGS replication, final BGS truth, or final 100--200 page memoir completion. |
| Preserving artifacts | Failure register, preflight, V27 TeX/PDF/text, traceability audit, objective-delta audit, readback, phase result. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use V26 as base text | V26 is current checkpoint | Keeps the repaired structure while replacing the weak design part. | V27 may become insertion-only. | Objective-delta and traceability audits must inspect body changes. | Reviewed default |
| Treat user critique as authoritative reader evidence | User explicitly rejected V26 design depth | The task is to fix the reader-facing design standard, not defend V26. | Overcorrecting into governance bulk. | Failure register must feed design prose, not appendix filler. | Reviewed default |
| Use local skeptical review | Current disclosure boundary | Avoids external disclosure while still checking the plan. | Review may be too generous. | Review must include concrete vetoes and failure-mode preflight. | Reviewed default |
| Focus on design part rather than full memoir expansion | User named design/proposed-fix weakness | This is the blocking gap; longform history can follow later. | V27 may remain below 100--200 page target. | Nonclaim boundary states checkpoint, not final memoir. | Reviewed default |

## Skeptical Plan Audit

Verdict before execution:

```text
PASS_WITH_FAILURE_REGISTER_AND_TRACEABILITY_GATES
```

Risks checked:

- Wrong baseline: V26 is the correct comparator because it is the current
  checkpoint being criticized.
- Proxy metric risk: page count, word count, and PDF build are explanatory
  only.
- Missing stop condition: the phase cannot stop with only a register, plan, or
  compiled PDF.
- Hidden assumption: design prose is not engineering unless it can become a
  state field, artifact, CLI check, or test.
- Stale context: mission-control validators must pass before and after.
- Artifact mismatch: a failure register cannot substitute for rewritten
  reader-facing design chapters.

## Review Status

Claude review is not attempted in this phase because prior equivalent
workspace-content review was blocked by external-disclosure policy. This phase
uses local skeptical review and records the review artifact under
`docs/reviews/`.

## Forbidden Claims And Actions

- Do not call V27 final unless the failure-register, preflight, traceability,
  objective-delta, and readback gates pass.
- Do not claim product readiness, universal replication, public retrieval,
  runtime execution, automatic derivation, or fresh-pilot launch.
- Do not claim final BGS truth, exact full-paper replication, committee
  acceptance, or completion of the final 100--200 page memoir.
- Do not use raw artifact lists as page filler.
- Do not edit source model/YAML/data files.

## Exact Next-Phase Handoff Conditions

On pass, update the current checkpoint and audit-replicate state so V27 is the
latest process-history/tool-design memory checkpoint with explicit nonclaims.
The next frontier should be either:

- implementation hardening of objective-delta and invalid-stop validators; or
- V28 longform expansion using the stronger V27 design spine; or
- protected fresh-pilot authorization.

On fail, preserve V27 as a partial checkpoint and write the next repair queue.
Do not call the overall goal achieved.

## Stop Conditions

Valid stops:

- V27 TeX/PDF/text/register/preflight/traceability/objective-delta/readback/result
  exist and gates pass.
- V27 builds but traceability/readback fails, and the phase result records a
  precise next repair queue.
- A true senior-PI decision boundary appears.

Invalid stops:

- The failure register exists.
- The preflight exists.
- A small design paragraph patch is complete.
- A PDF builds without design traceability acceptance.
- Tests pass while the reader-facing design remains handwavy.
