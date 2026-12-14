# T7 Legacy Isolation Result

Date: 2026-07-15  
Status: `PASS_WITH_LEGACY_MONOLITH_RETAINED`

## Result

New generic orchestration accesses BGS only through `BGSLegacyPlugin` and the
target-neutral `CasePlugin`/`StageAdapter` boundary. `LegacyBGSFacade` exposes
only the inventoried public compatibility functions and resolves the old
module lazily. The generic core contains no BGS identifiers or reverse import.

The historical `audit_replicate.py` implementation remains unchanged and owns
legacy public behavior. Moving or deleting its roughly 15,000 lines without a
complete behavioral replacement would create risk without improving the new
architecture, so this phase isolates rather than mechanically relocates it.

## Checks

- BGS generic nine-stage reviewed-evidence close: passed;
- legacy public compatibility inventory: callable;
- target-neutral architecture scan: passed;
- combined T7/T8/core suite: `21 passed in 1.85s`.

## Boundaries

This establishes an engineering isolation boundary and compatibility route. It
does not establish fresh BGS science, exact author-runtime identity, or removal
of legacy implementation debt.

T8 may proceed.
