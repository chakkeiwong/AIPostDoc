# Phase 5ZC Pre-Exposure Hardening Amendment

Date: 2026-07-13

Status: `ACCEPTED_BEFORE_WORKER_EXPOSURE_NO_WORKER_SLOT_CONSUMED`

The first independent pre-exposure review found three implementation defects:

1. response absence was inferred only from response bytes, so a dispatched
   worker with no response could be misreported as consuming no slot;
2. invocation rows were not reconciled with the first replay stop, so a later
   row could survive after an earlier malformed or vetoed response;
3. the mutable Phase 5ZC builder regenerated its own expected prompt and task
   contract, leaving prompt-skeleton validation circular.

The repair preserves the original pre-source freeze bytes and its historical
validation record. It does not claim that this amendment existed before source
selection. Before any worker exposure it must:

- bind an exact prompt template whose placeholders are limited to the original
  freeze's dynamic-field allowlist plus the already frozen neutral schema;
- record each dispatch durably before launch, including a consumed slot even
  if no response returns;
- require manifest steps to equal replayed attempted steps through the first
  stop, with no later dispatch after malformed, blocked, protected,
  non-reducing, copied, or otherwise vetoed output;
- freeze the repaired template, builder, validator, contract, first prompt,
  task, and source capture before launch;
- rerun focused and selected regression tests and obtain focused read-only
  review of the repaired bundle.

The exact prompt renderer is frozen before worker exposure, not retroactively
before source selection. The scientific conclusion therefore remains limited
to one source-fit-screened development task under the originally frozen
controller, schema, legend, ownership, progress, section, and dynamic-field
contracts. It cannot establish general transfer, held-out performance,
replication, scientific correctness, or product reliability.

Final verification before exposure: `18 passed` focused tests, `201 passed`
selected Phase 5C-through-5ZC and mission-control regressions, live validator
accepted with zero consumed slots, and final fresh read-only review returned
`AGREE` with no material unresolved findings.
