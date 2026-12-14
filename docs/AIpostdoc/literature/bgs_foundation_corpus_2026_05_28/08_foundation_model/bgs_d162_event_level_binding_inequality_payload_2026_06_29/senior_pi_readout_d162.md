# Senior PI Readout: D162

Bottom line:

We now have an event-level payload for the binding-dominant official-mask failures. It preserves the event identity, mask semantics, candidate pair, threshold, binding margin, and available state/shock context.

Result:
- Exported events: `74`.
- Expected events from D161: `74`.
- All exported events have negative binding margins: `True`.
- Self-check pass: `True`.

Important limitation:

The payload exports summary state/shock context, not the full `q` vector. If the independent comparator needs full-vector equality, the next step is D163: regenerate and export the full pre-state, masked shock vector, and `q` arrays from the B16 wrapper for the same payload IDs.
