# Phase 64 Subplan: V26 Fresh-Structure Rewrite And Objective-Delta Repair

Date: 2026-07-08

Status:

```text
DRAFT_PHASE64_V26_FRESH_STRUCTURE_REWRITE_SUBPLAN
```

## Phase Objective

Produce `bgs_replication_bumpy_ride_monograph_v26.tex/pdf/text` as a true
structural rewrite of the BGS process-history and audit-replicate tool-design
monograph. V26 must repair the Phase 63 failure: V25 compiled and improved the
draft, but it mostly preserved V24 and inserted failure-theory/design material.
That is a partial checkpoint, not a finished book.

The V26 objective is a coherent human narrative and concrete engineering
design. The reader should understand what BGS was, why replication was hard,
how the process unfolded, why the agent/harness repeatedly stopped or produced
artifact work, why governance text did not bind the next action, and what
implementation objects and validators a future audit-replicate controller needs.

## Entry Conditions Inherited From Previous Phase

- V25 TeX/PDF/text exist and build.
- V25 contains useful material: BGS background, short process-history chapters,
  failure-theory chapters, and engineering mechanism cards.
- The user critique after V25 is accepted as correct: V25 is not done to the
  target standard because it is largely V24 plus inserted material.
- Claude review for workspace plan bundles was previously blocked by
  external-disclosure policy. Phase 64 therefore uses local Codex skeptical
  review unless explicit disclosure approval is later supplied.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase64_v26_fresh_structure_rewrite_subplan_2026_07_08.md
docs/plans/bgs_process_history_full_corpus_phase64_v26_visible_gated_runbook_2026_07_08.md
docs/reviews/bgs_process_history_v26_local_skeptical_review_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_fresh_structure_blueprint.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_keep_rewrite_discard_map.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v26_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_objective_delta_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v26_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase64_result.md
```

## Required Checks, Tests, And Reviews

- Skeptical plan audit before prose execution.
- Local skeptical review because Claude review is blocked by disclosure policy.
- V26 blueprint and keep/rewrite/discard map before TeX writing.
- PDF build with `latexmk -pdf`.
- Text extraction with `pdftotext`.
- Objective-delta audit against V25:
  - heading structure comparison;
  - line and word counts;
  - copied-heading and stale-current scans;
  - qualitative body-delta judgment.
- Rendered readback from four personas:
  - senior PI;
  - first-year PhD student;
  - future audit-replicate developer;
  - skeptical reviewer.
- Focused controller tests: `python3 -m pytest tests/test_audit_replicate_cli.py`.
- Audit-replicate mission-control validator:
  `python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py`.
- Repository mission-control validator:
  `python3 docs/AIpostdoc/validate_mission_control.py`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V26 become a real structural rewrite rather than another V25 insertion patch? |
| Baseline | V25 partial checkpoint: useful material, but not accepted final structure. |
| Primary criterion | V26 builds, extracts, has a fresh blueprint and keep/rewrite/discard map, passes objective-delta audit, and readback accepts it as coherent reader-facing narrative plus concrete engineering design. |
| Veto diagnostics | V26 copies V25 wholesale; the delta is mostly insertion; chapters remain piecemeal; BGS background is insufficient; failure theory is not grounded in episodes; design remains slogans; page filler returns; overclaims appear; PDF build fails. |
| Explanatory diagnostics | Page/word counts, heading comparison, copied-heading scan, stale-label scan, tests, validators, readback comments. |
| Not concluded | Product readiness, universal replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, exact full BGS replication, final BGS truth. |
| Preserving artifacts | V26 TeX/PDF/text, blueprint, keep/rewrite/discard map, objective-delta audit, readback, phase result. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use V25 as evidence but not as structure | User critique and Phase 63 audit | V25 has useful paragraphs but failed as a true rewrite. | V26 may still inherit V25 order and rhythm. | Fresh blueprint and keep/rewrite/discard gate before TeX writing. | Reviewed default |
| Do not reread all 37k files in Phase 64 | Prior Phase 10--17 evidence spine | Phase 64 is a rewrite using accepted forensic substrates, not a new corpus-enumeration phase. | Overclaiming total absorption. | Boundary text and objective-delta audit must state evidence limits. | Reviewed default |
| Prefer local review over Claude | Prior disclosure blocker | Sending workspace content externally was blocked. | Missing independent review. | Local skeptical review must explicitly test the user's critique. | Reviewed default |
| Build from a fresh skeleton | V25 failure | Prevents insertion-patch behavior. | Fresh skeleton may omit useful V25 material. | Keep/rewrite/discard map identifies selective imports. | Reviewed default |

## Skeptical Plan Audit

Verdict before execution:

```text
PASS_WITH_HARD_OBJECTIVE_DELTA_GATE
```

Risks checked:

- Wrong baseline: V25 is the correct comparator because it is the failed/partial
  checkpoint being repaired.
- Proxy metric risk: page count and word count are explanatory only.
- Missing stop condition: compile success alone is invalid.
- Hidden assumption: V26 may use the established forensic substrate but may not
  claim line-by-line reading of every generated artifact.
- Stale context: both repository and lane mission-control validators must pass.
- Artifact mismatch: a plan/runbook cannot answer the reader-facing critique;
  the TeX/PDF/readback must change materially.
- Slogan risk: design chapters must name implementation objects, validators,
  failure modes, and residual risks.

## Review Status

Claude review is not attempted in this phase because the previous equivalent
workspace-content review was blocked by external-disclosure policy. This is a
valid boundary. The phase uses local skeptical review and records the review
artifact under `docs/reviews/`.

## Forbidden Claims And Actions

- Do not call V26 accepted unless objective-delta and readback gates pass.
- Do not claim product readiness or universal audit-replicate ability.
- Do not claim public retrieval, runtime execution, automatic derivation, or a
  launched fresh pilot.
- Do not claim final BGS truth, exact full-paper replication, or committee
  acceptance.
- Do not claim every one of the 37,269 inventory rows was read line by line.
- Do not edit source model/YAML/data files.
- Do not use raw artifact inventories or appendices as page filler.

## Exact Next-Phase Handoff Conditions

On pass, update the current checkpoint and audit-replicate state so V26 is the
latest process-history/tool-design memory checkpoint with explicit nonclaims.
The next frontier should be either:

- implementation hardening of objective-delta and invalid-stop validators; or
- a protected fresh-pilot authorization; or
- a named V27 repair if readback finds material reader gaps.

On fail, preserve V26 as a failed or partial checkpoint and write the next
repair queue. Do not call the overall goal achieved.

## Stop Conditions

Valid stops:

- V26 TeX/PDF/text/objective-delta/readback/result exist and gates pass.
- V26 builds but objective-delta/readback fails, and the phase result records a
  precise next repair queue.
- A true senior-PI decision boundary appears.

Invalid stops:

- The subplan exists.
- The blueprint exists.
- A small paragraph patch is complete.
- A PDF builds without objective-delta acceptance.
- Tests pass while the reader-facing body remains V25 with insertions.
