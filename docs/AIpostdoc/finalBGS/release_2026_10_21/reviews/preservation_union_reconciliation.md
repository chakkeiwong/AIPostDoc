# Baseline-to-v5 preservation union reconciliation

The four preservation ledgers contain **1,329 review entries covering exactly 1,327 normalized source spans, plus two include-path relocations**. No canonical span is missing, multiply assigned, or mismatched in exact old/new text and source location. The discrepancy is counting convention, not an unreviewed content loss.

Reviewer: `/root/chapter1_fresh_review`. This is a mechanical reconciliation of the existing reviews, not independent mathematical acceptance. The original ledgers remain unchanged.

The protected August source and frozen `integrated_v5/source` hashes match `baseline_source_delta_inventory.json`. The reconstruction used the inventory's declared include-prefix normalization and `difflib.SequenceMatcher(autojunk=False)`. All 1,327 exact source opcodes match exactly one ledger entry after this normalization. Repeated identical text at different line positions remains distinct.

| Ledger | Reviewed entries |
|---|---:|
| `root_preservation_spans.json` | 199 |
| `chapters_6_11_preservation_spans.json` | 299 |
| `central_preservation_review.json` | 470 |
| `late_preservation_spans.json` | 361 |
| Total | 1,329 |

The two additional entries are in `chapters_6_11_preservation_spans.json`, both in `parts_ii_iii_causal_reader_route.tex`:

| Entry | Baseline line | v5 line | Change |
|---|---:|---:|---|
| P241 | 1363 | 1467 | `sme_scene_obc` include moves from the August prefix to `release_2026_10_21/source/` |
| P264 | 1785 | 1928 | `sme_scene_efficient_obc` include moves to the same release prefix |

The route therefore has 82 normalized content spans and 84 reviewed entries. Both extra entries become identical after the same normalization already used by the inventory; neither is a substantive removal or addition.

[The JSON record](preservation_union_reconciliation.json) preserves source and ledger hashes, the two extra exact entries, and a one-to-one map from every canonical span to its original review entry. The candidate PDF binding remains v5 SHA256 `9e90c2bb4b516d79afc7b775f521393c85ce942612a6c1ed51ae55194e074ffb`. This reconciliation must not be relabeled as final-source preservation; post-v5 deltas need their own review.
