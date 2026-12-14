# V9 Rendered Readback Review

Date: 2026-07-08

Reviewed artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v9.pdf
```

Text extract:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v9_pdf_text.txt
```

## Mechanical Checks

Commands run:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v9.tex
pdftotext bgs_replication_bumpy_ride_monograph_v9.pdf bgs_replication_bumpy_ride_monograph_v9_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v9.pdf
wc -w bgs_replication_bumpy_ride_monograph_v8_pdf_text.txt bgs_replication_bumpy_ride_monograph_v9_pdf_text.txt
rg -n "Candid Note About This V9|The Stop Bug And The Meeting-Time Standard|Protected Actions And Pilot Launch Packets|Part I|Part II|Part III" bgs_replication_bumpy_ride_monograph_v9_pdf_text.txt
rg -n "This V8|serious V8|V8 checkpoint|current V8|V8 draft" bgs_replication_bumpy_ride_monograph_v9_pdf_text.txt
```

Results:

- PDF build passed.
- PDF page count: 77 pages.
- V8 extracted word count: 21,416.
- V9 extracted word count: 22,638.
- Rendered text contains the V9 candid note.
- Rendered text contains the three required parts.
- Rendered text contains the new process-history chapter:
  `The Stop Bug And The Meeting-Time Standard`.
- Rendered text contains the new tool-design chapter:
  `Protected Actions And Pilot Launch Packets`.
- Stale current-version V8 wording was not found in the V9 rendered text.

## Senior PI Read

Verdict:

```text
PASS_WITH_LIMITS
```

V9 makes the process-history side easier to supervise. The early governance
chapter no longer carries the stop-failure lesson by itself. The new stop-bug
chapter directly explains the meeting-time standard: the agent should keep
working on safe nodes and return only for true decisions, budget frontiers, or
real blockers.

The protected-action chapter also connects recent controller implementation to
the story. A senior PI can now see why the next fresh-pilot launch requires a
specific authorization packet rather than a vague "continue" instruction.

## First-Year PhD Student Read

Verdict:

```text
PASS_WITH_LIMITS
```

The student can now separate four ideas:

- plans can be useful without being scientific progress;
- stopping can be invalid even after a useful local artifact;
- safe local work should continue;
- web/runtime/source-edit/publication/final-claim actions need explicit
  authority.

This is clearer than V8 for explaining why the tool design contains both an
invalid-stop detector and a protected-action gate.

## Future Tool Developer Read

Verdict:

```text
PASS_AS_DESIGN_MEMORY_NOT_PRODUCT_SPEC
```

The new chapter gives a concrete implementation bridge:

- `protected_actions.json`;
- `authorization_records.jsonl`;
- `check-action`;
- pilot launch packet;
- no-run fallback.

The remaining limit is still implementation depth. The chapter explains the
objects and motivation, but the full one-command controller still needs fresh
pilot execution, target screening, report generation, and product-readiness
review.

## Skeptical Reviewer Read

Verdict:

```text
PASS_WITH_BOUNDARY
```

The nonclaims are preserved. V9 does not claim final BGS truth, universal
paper-replication capability, product readiness, or that Part II is a shipped
controller.

The reviewer should still treat V9 as design memory and process history. It is
not evidence that the fresh small-paper pilot has run.

## Overall Verdict

```text
V9_RENDERED_READBACK_PASS_WITH_LIMITS
```

V9 is a better process-history/tool-design checkpoint than V8. It has shorter
themed process-history structure where V8 was still compressed, and it adds a
tool-design chapter tied to the actual Phase 26--27 protected-action and pilot
launch packet work.

The next frontier remains the bounded fresh-pilot launch decision.
