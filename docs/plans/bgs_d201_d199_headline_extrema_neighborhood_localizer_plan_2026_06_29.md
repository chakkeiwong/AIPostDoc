# BGS D201 D199 Headline-Extrema Neighborhood Localizer Plan

Date: 2026-06-29

## Objective

D201 follows D200. D200 found that most D199 independent-regeneration
headline-style extrema fall directly on official-mask exact-OBC failure dates,
but not all of them do. D201 asks whether the remaining D199 headline dates are
near already-flagged dates, whether they appear as the other extremum of the
same draw, and whether the aggregate headline dates from D199 carry the same
boundary interpretation.

The goal is not to rescue or reject the D199 counterfactual quantities. The
goal is to make the independent-regeneration blocker more precise for a
committee reader.

## Skeptical Plan Audit

Wrong-baseline risk: D201 must use D199 fresh generated headline summaries and
D199 aggregate comparison rows, not D140 stored author-output rows.

Proxy-metric risk: proximity to OBC-flagged dates is a localization diagnostic
only. It cannot prove an exact structural OBC path or prove the paper wrong.

Hidden-assumption risk: D199 is still a bounded four-draw diagnostic. D201 must
not treat the four-draw date map as posterior evidence, publication-grade
counterfactual evidence, or full-sample evidence.

Artifact-answer risk: a useful artifact must identify the exact non-overlap
rows, nearest flagged dates, quarter distances, and same-draw alternative
extrema. A prose-only note would not answer the question.

Audit verdict:

```text
D201_PLAN_AUDIT_PASS_FOR_HEADLINE_EXTREMA_LOCALIZATION_ONLY
```

## Evidence Contract

Question: Are the D199 headline-style dates that do not directly overlap the
D160/D165 exact-OBC failure ledgers isolated, or are they adjacent to or
otherwise connected with already-flagged OBC dates?

Baseline or comparator:

- D199 draw-level headline summaries;
- D199 aggregate D140-comparison headline dates;
- D160 official flagged-date summary;
- D165 event-level no-exact-candidate reconciliation;
- D200 direct-overlap result.

Primary diagnostic:

- A headline-date localizer table with one row per D199 draw-level selected
  extremum and one row per D199 aggregate headline selected extremum. Each row
  must report direct overlap, D165 no-exact-candidate overlap, nearest flagged
  date before/after, quarter distance, and same-draw alternative-extremum
  overlap when relevant.

Diagnostics that can veto stronger claims:

- missing D199/D160/D165/D200 inputs;
- no joinable dates;
- any attempt to treat date proximity as exact OBC validation or paper-error
  proof.

Diagnostics that are explanatory only:

- number/share of headline selected dates directly flagged;
- number/share within one or two quarters of a flagged date;
- whether non-overlap investment dates share the same draw-date neighborhood
  as inflation or consumption extrema.

Nonclaims:

- no final structural counterfactual replication;
- no committee readiness;
- no paper-error claim;
- no posterior claim;
- no source YAML/data/model edits.

## Work Order

1. Load D199 draw-level headline summaries and aggregate comparison rows.
2. Load D160 flagged-date summary, D165 reconciliation rows, and D200 direct
   overlap rows.
3. Build a dated localizer for all selected D199 headline dates.
4. Write result JSON, localizer TSV, summary TSV, phase result, gap ledger,
   node card, and senior-PI readout.

## Close Criteria

Mostly localized to direct or nearby OBC-failure dates:

```text
D201_HEADLINE_EXTREMA_MOSTLY_LOCALIZED_TO_OBC_FAILURE_NEIGHBORHOOD
```

Not localized:

```text
D201_HEADLINE_EXTREMA_NOT_LOCALIZED_BY_OBC_FAILURE_NEIGHBORHOOD
```

Blocked:

```text
D201_HEADLINE_EXTREMA_LOCALIZER_BLOCKED_WITH_EXACT_NEXT_NODES
```
