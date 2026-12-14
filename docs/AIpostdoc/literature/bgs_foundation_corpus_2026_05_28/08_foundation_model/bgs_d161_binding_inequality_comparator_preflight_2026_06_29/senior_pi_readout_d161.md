# Senior PI Readout: D161

Bottom line:

The next comparator should be event-level first, not a full Dynare counterfactual immediately. The dominant official-mask failure is the pydsge family-4 binding inequality, so a comparator must first evaluate the same lower-bound binding inequality on the same pre-state and masked shock vectors.

Evidence:
- Binding-dominant official events: `74` out of `145` D157 official events.
- Most affected mask: `official_no_e_r_from_2007q4`.
- Most affected date: `2008-07-01 00:00:00`.
- D157 max official plotted-variable delta remains `99.46808934573954`.

Next work:

Build `event_level_binding_inequality_comparator`: for the flagged D157 events, export the pre-state, masked shock vector, candidate `(l,k)`, `x_bar`, and family-4 margin, then compare the same inequality against any Dynare/OccBin or independent event-level implementation.
