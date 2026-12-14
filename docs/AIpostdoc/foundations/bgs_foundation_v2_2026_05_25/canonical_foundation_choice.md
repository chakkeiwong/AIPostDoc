# BGS Foundation v2 Canonical Foundation Choice

Date: 2026-05-25

Selected primary foundation:

```text
PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB model,
        Section 5 plus companion model_dnk code pair.
```

This file is an alias summary of `selected_primary_foundation.md`; the latter remains the substrate
source of truth.

## Why This Is Primary

The BGS rescue needs a baseline that a macro-finance reader can learn before seeing BGS-specific
QE, banking, pydsge, and data complications. The Guerrieri-Iacoviello OccBin NK/ZLB model gives:

- a standard New Keynesian ZLB setting;
- an explicit notional rate and actual lower-bound rate;
- a two-regime OBC interpretation;
- companion code with unconstrained and constrained `.mod` files.

## Why The Others Are Extensions

Sims-Wu is closer to QE policy, but no executable code was inspected and its model is larger than
the baseline needed for first foundation chapters. Smets-Wouters anchors BGS's medium-scale
non-financial block, but it does not by itself provide the OBC code spine. BGS is the project
variation, not its own foundation.
