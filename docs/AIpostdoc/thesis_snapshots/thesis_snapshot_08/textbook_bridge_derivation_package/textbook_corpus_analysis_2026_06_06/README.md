# Snapshot 08 Textbook Corpus Analysis

Date: 2026-06-06

Scope:

```text
Snapshot 08 textbook bridge derivation package
Separate BGS extension derivation package support map
```

This package records a bounded inspection of the local textbook/course-note corpus under
`.localsources/textbooks/`. It answers whether the corpus can help produce a better, more
detailed derivation layer for Snapshot 08 and the separate BGS extension package.

## Verdict

```text
TEXTBOOK_CORPUS_ANALYSIS_DONE_PARTIAL_ANCHORS_ONLY
USABLE_TEXTBOOK_ANCHORS_FOUND_FOR_EULER_KKT_ENVELOPE_DP_Q_CALVO_NK_SDF_TERM_STRUCTURE
LIKELY_ENOUGH_LOCAL_TEXTBOOK_MATERIAL_FOR_BETTER_DERIVATION_VERSION
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED
NOT_ENOUGH_TO_CLAIM_FULL_TEXTBOOK_SOURCE_CLOSURE
BGS_EXTENSION_TEXTBOOK_SUPPORT_BACKGROUND_ONLY
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

The corpus is adequate for a stronger derivation repair pass. It is not adequate, by itself,
to certify full first-year textbook closure, BGS primitive derivation closure, executable
alignment, empirical validation, or thesis progress.

## Copy Discipline

Allowed for the next study-copy/derivation-package step:

- mirror mathematical sequence, equation order, notation choices, and derivation structure
  with explicit source attribution;
- paraphrase explanations in our own words;
- use short source phrases only where attribution or exact terminology matters;
- keep GK2013 source order as the controlling Snapshot 08 sequence;
- keep BGS extension rows separate from the Snapshot 08 textbook bridge.

Forbidden:

- copying long textbook prose into reader-facing chapter material;
- replacing GK2013 with a generic textbook chapter;
- treating textbook background as proof of BGS extension equations;
- treating textbook or ResearchAssistant extraction as executable or empirical validation.

## Files

| file | role |
| --- | --- |
| `textbook_corpus_manifest.jsonl` | manifest of 53 visible PDF files, excluding metadata sidecars |
| `research_assistant_preflight.md` | RA/local parser preflight and low-confidence parser warning |
| `extraction_quality_ledger.md` | extraction status for inspected priority texts |
| `equation_anchor_inventory.md` | compact inspected anchors by source and gap |
| `textbook_gap_to_candidate_source_map.md` | TB-GAP source support map |
| `technical_reading_notes/` | PI-style reading notes for priority source clusters |
| `bgs_extension_textbook_support_map.md` | BGS-EXT-GAP textbook support and limits |
| `tb_gap_closure_verdict.md` | conservative gap-level verdict |
| `chapter_repair_recommendation.md` | next same-artifact repair recommendation |
| `page_image_anchor_verification.md` | page-window verification ledger for `TB-ANCH-001` through `TB-ANCH-018` |
| `page_image_verification_2026_06_06/` | rendered PNG page witnesses for selected anchors |

## Next Frontier

```text
package_status_repair_then_separate_bgs_extension_derivation_slice
```

The page-window verification step has now been executed for the selected anchors. The next repair
is package-status consistency plus the separate BGS extension derivation slice. Do not write broad
new TeX or generate another PDF from this package alone.
