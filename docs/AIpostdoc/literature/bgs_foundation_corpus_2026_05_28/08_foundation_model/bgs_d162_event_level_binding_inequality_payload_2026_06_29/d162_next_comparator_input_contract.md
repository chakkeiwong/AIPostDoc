# D162 Next Comparator Input Contract

A future event-level comparator should read:

`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d162_event_level_binding_inequality_payload_2026_06_29/run/d162_event_level_binding_payload.tsv`

For each row, it should evaluate the same binding inequality:

```text
check_cnst(bmat, bterm, 4, l, k, q) - x_bar >= 0
```

Required comparator behavior:

1. Preserve `payload_event_id`, mask, horizon, date, and candidate pair.
2. Use the same lower-bound threshold `x_bar` and same event timing convention.
3. Report whether the independent event-level inequality has the same sign as `best_binding_margin_f4`.
4. Do not escalate to full-path counterfactual validation until event-level signs are understood.

Known payload limitation:

D162 exports summary state/shock context where D153 provides it. It does not yet export full state vectors or the full `q` vector. If the independent comparator needs the full vector, D163 should regenerate and export those arrays directly from the B16 wrapper.
