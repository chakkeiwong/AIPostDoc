# Phase 63 Subplan: V25 Failure Theory And Engineering Design Rewrite

Date: 2026-07-08

Status:

```text
DRAFT_PHASE63_V25_STRUCTURAL_REWRITE_SUBPLAN
```

## Phase Objective

Produce `bgs_replication_bumpy_ride_monograph_v25.tex/pdf/text` as a
structural rewrite of the V24 process-history/tool-design monograph. The new
draft must explain the BGS background, why the manual replication was hard,
why the agent repeatedly stopped after small local completions, why the
governance harness failed despite a strong model, and which concrete
engineering controls should prevent recurrence.

This is not a continuity polish pass. It is a reader-facing rewrite from
first principles, using V24 and its sidecars as evidence.

## Entry Conditions Inherited From Previous Phase

- V24 exists and builds: `bgs_replication_bumpy_ride_monograph_v24.pdf`.
- V24 readback accepted it only as a continuity/design-memory checkpoint.
- V24 explicitly did not claim product readiness, public retrieval, runtime
  execution, automatic derivation, fresh-pilot launch, committee readiness, or
  final BGS truth.
- The user critique says V24 remains too fragmented, lacks background, does
  not explain why the agent/harness failed, and gives tool design that reads
  like slogans rather than engineering.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase63_v25_failure_theory_engineering_design_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_phase63_v25_visible_gated_runbook_2026_07_08.md
docs/reviews/bgs_process_history_v25_structural_rewrite_plan_review_bundle_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v25.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v25.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v25_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v25_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase63_result.md
```

## Required Checks, Tests, And Reviews

- Skeptical plan audit before execution.
- Claude read-only plan review if available and allowed by disclosure policy;
  Codex remains supervisor and executor. If Claude review is blocked by
  external-disclosure policy, record the blocker and replace the material
  review with a local Codex skeptical review rather than routing around the
  boundary.
- PDF build with `latexmk -pdf`.
- Rendered text extraction with `pdftotext`.
- `pdfinfo` page count and `wc -w` word count.
- Chapter-heading scan for the new background, failure-diagnosis, and
  engineering-design structure.
- Stale-current scan for V24-current identity.
- Overclaim scan for product readiness, final truth, public retrieval,
  runtime execution, automatic derivation, fresh-pilot launch, and committee
  readiness contexts.
- Focused controller tests: `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Repository mission-control validator:
  `python3 docs/AIpostdoc/validate_mission_control.py`.
- Audit-replicate mission-control validator:
  `python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V25 become a coherent explanatory book rather than a readable but fragmented design-memory checkpoint? |
| Baseline | V24 continuity checkpoint and its readback limits. |
| Primary criterion | V25 builds and rendered readback accepts that it adds background, deep failure diagnosis, and concrete engineering mechanisms tied to implementation objects and validators. |
| Veto diagnostics | Rename-only delta; prose-only polish; slogan design; thin chapter multiplication; artifact-list filler; failure to explain why; overclaims of product/scientific readiness; failed PDF build. |
| Explanatory diagnostics | Page count, word count, chapter list, phrase scans, test output, mission-control validators. |
| Not concluded | Product readiness, universal replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, final BGS truth. |
| Preserving artifacts | V25 TeX/PDF/text, readback review, phase result, review bundle, plan/runbook. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use V24 as source substrate | Current checkpoint | It preserves the latest accepted evidence spine and nonclaims. | V25 may inherit fragmentation. | New chapter-heading and readback scans must show structural change. | Baseline |
| Do not reread all 37k inventory rows | Prior full-corpus lane | Phase 63 is a writing/rewrite phase using accepted evidence, not a new corpus archaeology phase. | Could overclaim total absorption. | Boundary text must state V25 relies on bounded evidence spine. | Reviewed default |
| Do not launch public retrieval or runtime | Mission control | V25 is a local document/tool-design phase; fresh pilot/runtime remain protected. | Could claim evidence not generated in this phase. | Protected-action and overclaim scans. | Reviewed default |
| Use Claude read-only review for plan | User instruction and review guide | Material plan benefits from independent review. | Claude may be unavailable or prompt too broad. | Compact bundle and probe/review gate; record fallback if needed. | Hypothesis |

## Skeptical Plan Audit

Verdict before execution:

```text
PASS_AFTER_REWRITE_SCOPE_NARROWED_TO_READER_FACING_STRUCTURE_AND_ENGINEERING_MECHANISMS
```

Risks checked:

- Wrong baseline: V24 is the correct baseline because it is the packaged
  current checkpoint, but it is not accepted as final.
- Proxy metric risk: page count and word count are explanatory only; they do
  not certify quality.
- Missing stop condition: phase can stop only after V25 builds, text extracts,
  readback/result exist, or a true blocker appears.
- Hidden assumption: V25 may not claim full 37k-file reading; it must preserve
  bounded evidence language.
- Stale context: mission-control validators must pass before and after.
- Artifact mismatch: plan/review bundles alone cannot answer the question;
  the actual TeX/PDF must change materially.
- Slogan risk: every major design prescription must name an implementation
  object, validator, and residual risk.

## Review Status

Claude read-only plan review was attempted through the review gate:

```text
bgs-process-history-v25-structural-rewrite-plan
```

It was blocked by approval review because sending the workspace plan bundle to
an external Claude service would disclose private workspace content. This is a
valid boundary, not a plan failure. No workaround was attempted. The material
review for this phase is therefore a local Codex skeptical review using the
same evidence contract and veto diagnostics.

Local Codex review verdict:

```text
AGREE_WITH_DISCLOSURE_BOUNDARY_RECORDED
```

The plan may proceed because the execution is local document rewriting, does
not require public retrieval or runtime, and has explicit checks for the user's
core critique: background, why, failure mechanism, and concrete engineering
mechanisms.

## Forbidden Claims And Actions

- Do not claim product readiness or universal audit-replicate ability.
- Do not claim public retrieval, runtime execution, automatic derivation, or a
  launched fresh pilot.
- Do not claim final BGS truth or committee submission readiness.
- Do not claim every one of the 37,269 inventory rows was read line by line.
- Do not edit source model/YAML/data files.
- Do not use appendices, raw artifact inventories, or governance file lists as
  page filler.
- Do not treat Claude review as authority to cross human, runtime, product,
  model-file, funding, or scientific-claim boundaries.

## Exact Next-Phase Handoff Conditions

On pass, update the current checkpoint note and audit-replicate state so V25 is
the latest process-history/tool-design memory checkpoint with explicit
nonclaims. The next frontier should be one of:

- another reader-facing repair if readback finds named comprehension gaps;
- implementation hardening for a specific controller mechanism; or
- protected fresh-pilot authorization.

## Stop Conditions

Valid stops:

- V25 TeX/PDF/text/readback/result exist and checks pass.
- A true blocker appears that requires senior-PI direction.
- Claude review is unavailable and local Codex review identifies a material
  unfixable issue.

Invalid stops:

- The subplan exists.
- Claude review agrees.
- A small paragraph patch is complete.
- A PDF builds but the actual body delta does not address background,
  failure-theory, and engineering-mechanism gaps.
