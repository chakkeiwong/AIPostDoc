# BGS Process-History V32 Deep Rewrite Subplan

Date: 2026-07-09

Parent goal: recover the failed BGS process-history/tool-design memoir by
producing an actual rendered document and gate report, while refusing to call a
short checkpoint final.

## Phase Objective

Expand V31 into V32 as a deeper human-readable candidate. V31 built cleanly but
remained only 38 pages and about 10.3k extracted words. V32 must add substantive
reader-facing explanation, especially around why the agent failed repeatedly,
why the harness did not bind behavior, how the BGS forensic episodes forced the
tool design, and what exact mechanisms a future audit-and-replicate controller
would need.

## Entry Conditions

- V31 TeX/PDF/text exist.
- V31 build and readback show a useful but too-short document.
- The final memoir anti-regression gate remains active.
- Safe next work remains and requires no senior-PI decision.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v32_anti_regression_gate_result.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v32_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v32_phase_result.md
```

## Required Body Additions

V32 must add non-padding prose to at least these topics:

1. why prompt/goals/time budgets failed as control mechanisms;
2. why governance artifacts failed unless compiled into stop-time validators;
3. a richer process-history chronology from false starts to D447;
4. how runtime archaeology, data-source discovery, and pydsge/Dynare bridges
   became evidence rather than mere debugging;
5. how Appendix I--L changed the scientific behavior from no-claim caution to
   best-available reconstruction;
6. what a serious controller architecture would implement, including ledgers,
   validators, kill tests, run directory shape, and restart behavior;
7. a frank description of what V32 still cannot claim if it remains below the
   final 100--200 page memoir standard.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the V31 checkpoint be turned into a materially deeper process-history/tool-design candidate without regressing to artifact lists or governance filler? |
| Baseline | V31, 38 pages and about 10.3k extracted words. |
| Primary criterion | V32 has a substantial reader-facing body delta, builds to PDF, extracts to text, and narrows the depth/readability gap. |
| Vetoes | metadata-only patch, page padding, appendix filler, raw artifact lists, ungrounded design slogans, final success claim despite open gates. |
| Diagnostics | page count, word count, body section scan, key-term scan, rendered readback, anti-regression gate table. |
| Not concluded | Final memoir acceptance, product readiness, universal one-command audit tool readiness, final BGS truth, or committee acceptance. |

## Skeptical Audit

Wrong-baseline risk: V31 might be treated as a near-final document because it
builds. Repair: V31 is explicitly baseline-only for V32.

Proxy-metric risk: V32 might chase pages. Repair: page/word count is
explanatory only; the body additions must answer named reader failures and
design failures.

Artifact-list risk: V32 might list D-series labels instead of explaining them.
Repair: D-labels may appear only as anchors inside prose explanation.

Stop-risk: the agent may stop after V32 builds even if gates fail. Repair: write
an invalid-stop-aware gate result. If V32 fails final gates, say so and name safe
next nodes.

Audit verdict:

```text
SUBPLAN_ACCEPTED_FOR_V32_DEEP_REWRITE_AND_GATE_RERUN
```

## Stop Conditions

Stop only after V32 PDF/text/gate/readback/result exist, or if TeX compilation
or local file writing is genuinely blocked. A V32 gate failure is not overall
goal completion.
