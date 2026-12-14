# Chapter Repair Recommendation

Date: 2026-06-06

## Recommendation

Proceed with a same-artifact textbook-source anchor repair pass after page verification.

```text
same_artifact_textbook_source_anchor_repair_AFTER_PAGE_VERIFICATION
```

Do not begin by writing broad new Chapter 1 prose. The next work should be a controlled
repair of the existing bridge package and the exact chapter locations already mapped by
`bridge_to_gk2013_equation_map.md`.

## Execution Update

Status on 2026-06-06:

```text
FIRST_SMALL_SAME_ARTIFACT_TEXTBOOK_SOURCE_REPAIR_EXECUTED
PDF_READY_BODY_DELTA_CREATED_FOR_SELECTED_ANCHORS
FULL_TEXTBOOK_SOURCE_CLOSURE_STILL_BLOCKED_PENDING_FULL_PAGE_VERIFICATION
```

The executed first repair integrates selected local textbook anchors into the existing
Snapshot 08 TeX body:

| repair_id | integrated anchors | TeX target |
| --- | --- | --- |
| `PDF-REPAIR-01` | Ireland Euler/transversality | SDF/Euler textbook bridge |
| `PDF-REPAIR-02` | Ireland KKT/envelope | dynamic-programming/envelope and multiplier-as-wedge bridges |
| `PDF-REPAIR-03` | Galí chapter 3 NK source | CES/Calvo/New Keynesian closure bridge |

This update permits compiling a meaningfully new reading PDF. It does not close the full
textbook-source inspection gate or BGS extension derivation gate.

## Repair Sequence

1. Verify page-image anchors for `TB-ANCH-001` through `TB-ANCH-018`.
2. Pick one controlling textbook source per bridge topic, avoiding citation clutter:
   - Ireland for Euler/transversality and KKT/envelope basics.
   - Heer or Wickens for dynamic programming, envelope, and q/investment background.
   - Gali for CES/Calvo/NK closure and ZLB background.
   - Ljungqvist-Sargent or Handbook Expectations Chapter 16 for term-structure/SDF support.
3. Patch `bridge_source_registry.md` so old textbook placeholders become historical and cross-link
   to this package.
4. Patch `assumed_toolkit_gap_map.md` and `textbook_source_gap_status.md` with the new candidate
   anchors, preserving the `pending_page_verification` limitation.
5. Only after those package repairs, patch same-chapter citations/explanations in the existing
   Snapshot 08 TeX locations if the anti-fake-work gates allow it.
6. Keep the BGS extension package separate. Use the textbook support map only to prioritize BGS
   primitive derivation notes, not to certify BGS closure.

## What To Write Later

Allowed later edits should be small and local:

- add source-visible references near existing bridge derivations;
- add one or two explanatory paragraphs where a line window supplies a missing first-year concept;
- add displayed fill-ins only when they unpack a GK2013/BGS/SW source-compressed step;
- add sidecar notes for any page/source ambiguity.

Do not add pages of generic textbook exposition. Do not copy source prose. Do not reframe the chapter
away from GK2013 source order.

## Stop Conditions

Stop and label the repair blocked if:

```text
page_verification_fails_for_selected_textbook_anchor
generic_textbook_prose_substituted_for_source_led_learning
textbook_background_promoted_to_bgs_derivation_closure
chapter_repair_attempted_before_package_anchor_repair
```
