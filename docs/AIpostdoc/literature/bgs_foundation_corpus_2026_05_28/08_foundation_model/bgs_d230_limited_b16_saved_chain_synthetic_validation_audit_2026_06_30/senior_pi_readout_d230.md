# Senior PI Readout D230

D230 verdict: `D230_SAVED_CHAIN_AUDIT_PASS_VALIDATION_BLOCKER_OPEN`.

Saved D228 chains are readable and internally usable, but they do not close the independent synthetic-data/known-truth blocker. 4 watched truth rows remain outside 5--95 percent intervals, 3 watched split-chain rows exceed R-hat 1.1, 12 watched rows have early/late median drift above 0.5 within-chain standard deviations, and the worst best-minus-truth target gap is about 18.85.

Next meaningful node: design or execute a reviewed generated-data validation protocol; do not treat saved-chain feasibility as committee validation.
