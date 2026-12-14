# Senior PI Readout: D163

Bottom line:

The event-level comparator lane now has full-vector inputs. D163 regenerated the D162 binding events from the B16 wrapper and exported pre-state, masked shock, and `q` arrays for every payload event.

Result:
- Expected events: `74`.
- Exported events: `74`.
- Unmatched events: `0`.
- All recomputed binding margins are negative: `True`.
- Max margin absolute error versus D162: `0.0`.
- Self-check pass: `True`.

Next work:

Build an independent event-level binding-sign comparator using the D163 `q` arrays before attempting a full Dynare/OccBin counterfactual path.
