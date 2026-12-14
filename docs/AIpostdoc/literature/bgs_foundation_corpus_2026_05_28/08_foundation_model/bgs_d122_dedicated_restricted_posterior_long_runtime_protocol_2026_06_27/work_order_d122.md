# D122 Supervised Timed Worker Work Order

Date: 2026-06-27

Work order ID: `D122_DEDICATED_RESTRICTED_POSTERIOR_LONG_RUNTIME_PROTOCOL`

Supervisor: Codex

Worker: package-local D122 runner

## Objective

Run completed fresh `64 x 8192` restricted fixed-low-`lamb_cbl` DIME replicates
under the D119/D121 evidence contract.

## Allowed Work

- Package-local D122 Python scripts, HDF backends, TSV/JSON summaries, node
  cards, close records, and reports.
- Bounded pydsge/emcee/DIME diagnostics on the restricted 45-dimensional lane.
- Partial backend inspection that uses HDF `iteration` metadata.

## Forbidden Work

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup.
- Unbounded posterior/MCMC.
- Active `lamb_cbl` ordinary-main-lane restoration.
- Shock extraction or counterfactuals.
- Final active-54, QE/CBL headline, or unique BGS truth claims.

## Close Requirements

D122 close must include completed/partial backend status, tau/acceptance
classification, artifact manifest, nonclaims, and next frontier. A single
completed long replicate can nominate the second; it cannot certify the
two-replicate restricted-candidate report gate by itself.
