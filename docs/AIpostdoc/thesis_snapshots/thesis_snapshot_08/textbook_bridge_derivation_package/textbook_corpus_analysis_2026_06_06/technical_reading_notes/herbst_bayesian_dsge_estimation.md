# Technical Reading Note: Herbst-Schorfheide Bayesian DSGE Estimation

Source ID: `TB-CORP-049`

Local source:

```text
.localsources/textbooks/basyesian estimation of DSGE models Herbst(16).pdf
```

Extract:

```text
/tmp/dynaremcp_tb_herbst.txt
```

## Inspected Anchor

| anchor_id | line window | content inspected | gap support |
| --- | --- | --- | --- |
| `TB-ANCH-016` | lines 4755-4835 | MH algorithms, run time, acceptance rates, autocorrelation, proposal-distribution effects | `BGS-EXT-GAP-13` method background |

## Technical Takeaway

This source is useful only for method literacy around Bayesian DSGE estimation diagnostics. It
helps explain why acceptance rates and autocorrelation matter in MCMC, but it cannot certify
anything about a BGS posterior because no BGS estimation run was performed in this task.

## What It Can Support

- A methodological caution note for future BGS posterior/MCMC claims.
- A reminder that sampler diagnostics must be interpreted before ranking empirical results.

## What It Cannot Support

- It does not validate BGS likelihood, EnKF, posterior, MCMC, HMC, or shock decompositions.
- It does not supply a BGS replication path by itself.
- It is not a Snapshot 08 foundation-derivation source.

Status:

```text
usable_for_search_not_page_verified
```
