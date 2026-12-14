# Senior PI Readout: D139A Same-Surface Bridge

Date: 2026-06-28

## Bottom Line

Goal 1 passed. We now have a package-local B16 pydsge-Dynare consistency bridge
on the B16 raw/mode surface.

The key number is the likelihood residual: `0.0535` log units. The remaining
objective gap, `1.8231`, is the same kind of prior-normalization/accounting
gap already seen in D76, not a substantive likelihood disagreement.

## What This Means

D139A removes one major alternative explanation before any stronger claim:
our B16 raw/mode pydsge implementation and a Dynare replay of the same surface
are internally consistent at the likelihood level.

It does not mean the paper is wrong, and it does not mean we replicated the
paper's headline results. D139B is still required before any published-result
challenge.

## Best Evidence Row

| quantity | value |
| --- | ---: |
| pydsge raw `lprob` | -992.0206707582074 |
| Dynare objective | -993.8438 |
| pydsge `llike` | -952.7910998947327 |
| Dynare implied likelihood | -952.8445861069526 |
| likelihood residual | 0.05348621221992289 |

## Read These Files

| purpose | file |
| --- | --- |
| phase result | `d139a_phase_result.md` |
| numerical result | `run/objective_accounting.tsv` |
| implementation map | `run/same_surface_mapping_table.tsv` |
| runnable Dynare replay | `local_inputs/d139a_m.mod` |
| full JSON | `run/d139a_same_surface_replication_gate_result.json` |

## Next Goal

D139B should now decide whether any specific published BGS claim can be
challenged. The default high-bar expectation is still conservative: if the
claim cannot be named and alternative explanations cannot be ruled out, the
correct verdict is `published_claim_unverified_under_current_reconstruction`,
not "the paper is wrong."
