# BGS whole-document natural analytical prose repair

Date: 2026-08-02

Status: `inventory_repair_in_progress_no_candidate_edits_yet`

Restart note, 2026-08-03: the stalled turn was recovered from rollout
`019fbea5-d301-7681-9088-bbe2e974a54b`. Schema v5 supersedes v4 after rendered
page 19 exposed reader-facing questions and captions emitted by
`\BGSVisualPlacement` macros that v4 had excluded with the TikZ structure.
V5 accounts for all 6,621 paragraph hooks with 2,736 auditable prose units,
1,872 explicitly excluded structural groups, zero low rendered matches, and no
fixture error. It resolves 238 executed visual placements to exactly 238
questions and 238 explanatory captions while keeping diagram labels
structural. The protected baseline hash is unchanged. Existing diagnoses for
pages 2--8 revalidate directly against v5 because their IDs and text did not
change; pages 9--18 remain empty contents/Part-title windows. Diagnosis resumes
from a regenerated physical-page-19 packet. See
`bgs_whole_document_natural_prose_audit_2026_08_02/restart_v5/restart_checkpoint_2026_08_03.md`.

## Objective

Apply `write-natural-analytical-prose` to every rendered prose paragraph in the
515-page BGS candidate.  Give every paragraph exactly one final disposition:

- `fine`: retain the paragraph, with a paragraph-specific reason;
- `revised`: change the reader-facing TeX and record the old and new text; or
- `unresolved`: retain or isolate it only when a source, mathematical, or human
  decision prevents a safe rewrite.

Produce an isolated successor, a machine-readable paragraph ledger, a complete
human-readable audit report, and a rebuilt PDF.  Do not overwrite the August 2
forensic-opening candidate or its August 1 protected technical source tree.

## Reader And Genre Contract

Target reader: an educated public reader willing to learn macro-finance but not
already fluent in DSGE notation or repository history.

Genre: a source-grounded forensic research monograph.  The prose should have
the directness, economy, concrete explanation, calibrated confidence, and
occasional dry wit of strong analytical journalism without imitating a named
publication or writer.  Technical chapters may remain formally scholarly.

Purpose: explain why the BGS result matters, what the paper and code compute,
which parts survive scrutiny, which claims fail a stronger test, and why the
foundations and derivations are necessary to judge those findings.

Claim boundary: preserve every number, equation, citation, source attribution,
assumption, uncertainty statement, reproduction-versus-validation boundary,
restricted-model scope, lower-bound result, identification conclusion, and
final restricted-reconstruction verdict unless a separately checked scientific
repair authorizes a change.

## Canonical Baseline

- Entry TeX:
  `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_2026_08_02.tex`
- Main TeX:
  `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_2026_08_02/bgs_forensic_opening_repaired_main.tex`
- PDF:
  `docs/AIpostdoc/finalBGS/bgs_forensic_opening_repaired_2026_08_02.pdf`
- PDF SHA-256:
  `eb386fbe7b0ce6aa60ca32f1b2f00b83a552892d67c6a015a35ed26a792dc2e7`
- Scale: 515 pages and 211,703 extracted words.

## Paragraph Definition And Coverage Contract

A paragraph is a rendered reader-facing prose unit begun by TeX's paragraph
builder.  The inventory includes ordinary prose, quotations, captions,
footnotes, list items, theorem prose, callouts, and reader-facing table notes
when TeX renders them as paragraphs.

The paragraph ledger excludes headings, displayed equations, raw table cells,
bibliography entries, page headers/footers, and non-rendered conditional source
branches from the prose disposition count.  Those objects remain in the
existing structural/equation inventory and receive interface regression checks.

Coverage is complete only if:

1. an instrumented build logs every paragraph start actually executed by TeX;
2. every log row resolves to an active source path and line or has an explicit
   generated-paragraph classification;
3. every row has exact rendered-page evidence and an owning Part/chapter/section;
4. duplicate hook events caused by boxes or reruns are resolved without
   discarding distinct rendered occurrences;
5. every final row has exactly one of `fine`, `revised`, or `unresolved`;
6. every `fine` reason is specific to that paragraph's actors, epistemic role,
   and boundary;
7. every `revised` row maps to a TeX delta and preserved-meaning check;
8. no row uses a stock rationale repeated across materially different text;
9. paragraph hashes before and after account for every retained, revised,
   moved, split, or merged paragraph; and
10. the final report lists zero missing, duplicate, pending, or unmapped rows.

## Natural-Prose Standard

For each paragraph, determine:

- its new fact, source claim, inference, uncertainty, judgment, or navigation job;
- whether the source of the statement is clear;
- whether concrete people, institutions, programs, equations, data, or economic
  quantities perform the main action when available;
- whether the finding arrives before modifiers and scope limits;
- whether a qualification prevents a plausible mistaken inference;
- whether the paragraph advances the subject rather than classifying the report;
- whether repeated disclaimers, administrative abstractions, modifier stacks,
  nominalizations, self-reference, balanced verdict formulas, or mixed metaphors
  make the prose mechanistic; and
- whether the paragraph's cadence fits its technical burden.

Do not revise merely to prefer a synonym.  Do not reject necessary passive
voice, formal terminology, or local repetition that performs a new explanatory
job.

## Skeptical Plan Audit

- **Wrong baseline:** bind the exact August 2 PDF and source hashes before any
  successor is copied.
- **Rendered/source mismatch:** inventory actual TeX paragraph hooks rather than
  blank-line blocks across recursively included but inactive source.
- **Proxy promotion:** word counts, flagged-term counts, sentence length, and
  automated classifications nominate rows only.  They cannot supply `fine` or
  `revised` verdicts.
- **Stock-rationale risk:** reject generic reasons, title substitution, and one
  rationale repeated across unrelated paragraphs.
- **Scientific drift:** freeze the meaning ledger before rewriting; compare every
  removed number, citation, assumption, source boundary, and qualification.
- **Shared-source mutation:** create a new source namespace and redirect active
  includes there; do not edit the August 1 or August 2 baselines.
- **False completeness:** a full audit report must be generated from the final
  ledger, not written independently from it.
- **Long-run failure:** checkpoint by Part and preserve the next paragraph ID so
  a restart cannot skip or silently repeat rows.
- **Human-voice overclaim:** author and model review remain process evidence.
  Final naturalness and pleasure-in-reading remain PI-reader pending.

Audit verdict: the plan may proceed only in the order below.  Diagnosis must
complete and validate before candidate prose edits begin.

### Inventory Defect Reset, 2026-08-02

The first 2,299-row inventory failed its own coverage purpose.  It included
headings, image paths, TikZ nodes, table syntax, displayed equations, preamble
definitions, and stale source blocks reverse-mapped from generated contents
entries.  It also missed reader-facing captions when a caption shared a source
block with the end of a diagram.  Render-match failures confirmed the defect:
82 rows scored below 0.20 and another 148 scored below 0.35.

Revised preflight: generated contents pages are a named structural exclusion;
paragraph-producing macros are extracted as independent source units; headings,
assets, diagram labels, tables, mathematics, and conditional/preamble machinery
receive explicit non-prose dispositions; and executable introduction fixtures
must demonstrate both required inclusions and required exclusions.  The old
ledger is provisional and cannot authorize prose judgments or candidate edits.

## Execution Order

1. Build the paragraph instrumentation and validate it on the introduction.
2. Generate the complete baseline paragraph ledger and reconcile it with the
   PDF and active `.fls` source route.
3. Complete all baseline paragraph dispositions before editing.
4. Freeze and hash the diagnosis ledger.
5. Create the isolated successor and apply the mapped paragraph repairs.
6. Rebuild and reconcile every final paragraph against the baseline ledger.
7. Inspect each Part in order, every two-Part cumulative prefix, and the whole
   document; check the introduction/conclusion relationship separately.
8. Publish the final JSONL ledger, Markdown audit report, source/PDF hashes,
   repair summary, unresolved rows, and human-reader boundary.

## Bounded Read-Only Review Loop

The complete diagnosis uses the installed `claude-readonly-review-probe` skill
because an earlier unbounded rewrite stalled.  Codex remains supervisor,
meaning-fidelity checker, and editor.  Claude is a read-only review witness.

- Command surface: `timeout 180s claude --bare --print
  --no-session-persistence --output-format text --permission-mode plan
  --setting-sources project --model sonnet --effort high --max-budget-usd 0.80
  --tools Read -- <prompt>`.
- Target class: one self-contained packet covering at most six ordered rendered
  pages and listing every prose paragraph on those pages exactly once.
- Artifacts: packets and raw/validated JSON responses live under
  `bgs_whole_document_natural_prose_audit_2026_08_02/segment_reviews/`.
- Maximum rounds: one initial review plus at most two narrower correction
  attempts for a malformed, incomplete, stock-rationale, or fidelity-unsafe
  response.  No more than three calls per segment and no more than 258
  substantive calls for the 86 possible page windows; empty windows make no
  model call.
- Per-call cost ceiling: USD 0.80.  A cost-ceiling exit is a failed response,
  not authority to accept partial rows.
- Stop conditions: missing, extra, reordered, or duplicated paragraph IDs;
  repeated stock rationales; absent roles; weak meaning-preservation records;
  dropped citations, equation references, labels, or numbers; review timeout;
  or three failed responses for one segment.  Independent safe diagnosis may
  continue with `review_pending`; no candidate edit may rely on the failed
  segment.
- Nonclaim: a validated Claude response is paragraph-review evidence only.  It
  does not certify naturalness, scientific correctness, or human acceptance,
  and Codex must inspect every proposed revision before applying it.

## Stop Conditions

Stop candidate editing if any paragraph is missing, duplicated without a
rendered-occurrence explanation, unmapped, pending, or supported only by a stock
rationale; if a protected baseline hash changes; if the successor omits a Part,
equation, citation, figure, table, qualification, or source boundary; or if the
new build cannot be mapped back to the frozen diagnosis ledger.
