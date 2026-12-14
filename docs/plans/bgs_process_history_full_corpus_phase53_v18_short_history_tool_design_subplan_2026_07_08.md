# BGS Process-History Full Corpus Phase 53 Subplan

## Phase Objective

Rewrite the current process-history/tool-design monograph into V18 by splitting
the process history into shorter themed chapters and then adding a clearer
tool-design part. The document should read less like one long project log and
more like a sequence of teachable episodes followed by a practical manual for
building the `audit-replicate` controller.

## Entry Conditions

- V17 exists and builds as a 115-page themed-acts/tool-design draft.
- Phase 50 foundation workbench scaffold passed.
- Phase 51 source-corpus manifest scaffold passed.
- Phase 52 candidate-family registry scaffold passed.
- Public retrieval, fresh runtime, source edits, publication claims, product
  readiness claims, and final scientific truth claims remain forbidden.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase53_v18_short_history_tool_design_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v18_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v18_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase53_result.md
```

## Required Checks, Tests, And Reviews

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v18.tex
pdftotext bgs_replication_bumpy_ride_monograph_v18.pdf bgs_replication_bumpy_ride_monograph_v18_pdf_text.txt
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
python3 -m pytest tests/test_audit_replicate_cli.py
```

Additional readback checks:

```text
table-of-contents heading scan
stale V17-current label scan
internal shorthand scan for unexplained D/Phase-heavy prose
appendix-padding scan
four-persona rendered readback
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V18 make the BGS process-history/tool-design monograph more readable by splitting the history into short themed chapters and making the tool-design chapters concrete? |
| Baseline | V17: 115-page built draft with themed acts, but still too close to a long chronology. |
| Primary criterion | V18 builds, text extract exists, history chapters are shorter and theme-named, tool-design chapters are distinct and concrete, stale V17-current labels are absent, and readback accepts the architecture with limits. |
| Veto diagnostics | V18 only renames V17; history remains a long procession; tool design is a file list; raw appendix padding returns; internal labels replace explanation; nonclaims weaken; PDF build fails. |
| Explanatory diagnostics | Heading list, page count, word count, scan results, readback notes. |
| Not concluded | Product readiness, universal paper replication, final BGS truth, exact Appendix I--L replication, public retrieval/runtime authorization, source completeness, or fresh-pilot launch. |
| Artifact preserving result | `phase53_result.md` plus V18 PDF/text extract/readback review. |

## Forbidden Claims And Actions

- Do not claim product readiness or universal paper replication.
- Do not claim final BGS truth or exact same-object replication.
- Do not perform public retrieval, fresh runtime, source edits, package installs,
  or destructive git actions.
- Do not add raw artifact tables as page filler.
- Do not replace reader-facing explanation with internal D-number or phase-label
  shorthand.

## Exact Next-Phase Handoff Conditions

- V18 TeX, PDF, and text extract exist.
- The heading scan shows short themed history chapters followed by tool-design
  chapters.
- Readback identifies the improvement and remaining limits.
- Result note states the next local-safe frontier.

## Stop Conditions

Stop only if the PDF cannot be built after a focused repair loop, the TeX source
is missing or structurally corrupt, the checks reveal weakened nonclaims, or the
phase reaches a genuine protected-action boundary requiring PI approval.

## Skeptical Plan Audit

Verdict:

```text
PASS_WITH_BODY_DELTA_REQUIRED
```

This phase is legitimate because it responds directly to a reader-facing defect:
V17 improved the architecture but still risks feeling like one long procession
of project history. The plan avoids fake progress by requiring a body delta in
the TeX, a rebuilt PDF, text readback, and a check that tool-design chapters are
not artifact inventories. The main risk is cosmetic renaming; the readback must
look for that specifically. The second risk is overclaiming controller maturity;
the nonclaims and mission-control validators remain required.
