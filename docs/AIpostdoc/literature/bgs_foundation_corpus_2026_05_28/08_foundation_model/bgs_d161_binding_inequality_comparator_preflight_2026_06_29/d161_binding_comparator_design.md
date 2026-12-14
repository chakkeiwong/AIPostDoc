# D161 Binding-Inequality Comparator Design

D160 showed that the dominant official-mask failure family is the binding condition at the candidate spell. D161 ties that family to the source-code condition and author mask timing.

## What Must Be Compared

For each flagged event, a valid comparator must use the same pre-state, same masked shock vector, same lower-bound threshold `x_bar`, and same candidate spell convention. It must then evaluate the family-4 inequality:

```text
check_cnst(bmat, bterm, 4, l, k, q) - x_bar >= 0
```

If this inequality is negative for every candidate `(l,k)`, pydsge correctly reports no exact regime under its own convention. If an independent comparator evaluates a different inequality or a different timing convention, the comparison is not like-for-like.

## What D161 Shows

- Binding-dominant official events: `74`.
- Most affected mask: `official_no_e_r_from_2007q4` with `29` binding-dominant events.
- Most affected date: `2008-07-01 00:00:00` with `21` binding-dominant events.
- Max official source-vs-stronger plotted-variable delta from D157: `99.46808934573954`.

## Next Node

Build an event-level binding-inequality comparator before writing a full Dynare counterfactual. The comparator should compute, for the same pre-state and masked shock vector, the notional-rate/lower-bound binding inequality used by pydsge family 4 and compare it against the author-mask timing. Only after this event-level comparator agrees should a full OccBin/Dynare counterfactual path be attempted.

Nonclaim: this is not exact-OBC validation. It is the preflight specification for the comparator needed to reopen that gate.
