# BGS Real Test Phase 2 Subplan: Replication-Code And Data Triage

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: DynareMCP
Status: governed planning artifact; no execution yet

## Goal

Inventory any public replication code/data as fallible evidence without installing old dependencies
or running expensive estimation. Treat code/YAML as a noisy witness that may be buggy or may
implement a different world than the paper.

## Governance

Allowed after human approval:

- inspect public author/code URLs,
- clone or download a source tree into `/tmp/dynaremcp_bgs_real_test/00_sources`,
- run static triage tools over local files.

Requires human approval:

- cloning any repository,
- downloading data files,
- running any script from the replication source,
- installing `pydsge`, `grgrlib`, `econsieve`, or other dependencies.

Forbidden:

- running MCMC/posterior scripts,
- treating author code as automatically correct,
- treating non-running pydsge code as a reference implementation,
- changing external source files in place without a patch log,
- adding a BGS-specific DynareMCP adapter during this pilot phase.

## Inputs

- Phase 1 evidence bundle.
- Approved public source URLs, if any.
- Pilot workspace.

## Execution Instructions

1. Record source URLs and approval decisions in `07_process_logs/replication_source_decisions.md`.
2. If approved, clone/download source into `00_sources` read-only.
3. Run DynareMCP `triage_replication` on the source tree.
4. Record:
   - model specification files,
   - estimation scripts,
   - data files,
   - package imports,
   - hard-coded paths,
   - posterior/large artifact references,
   - runtime blockers,
   - expensive execution paths,
   - code-witness reliability notes,
   - places where source conventions differ from the paper or derived worlds.
5. Link source/code records to Phase 1 paper records where possible.

## Checks

- Triage output is static and does not execute external model code.
- Blockers are classified by layer.
- Optional pydsge runtime is blocked/skipped unless later approved.
- Tool-call trace captures source URL, commit/hash if available, and command.

## Outputs

- `03_dynaremcp/replication_triage.json`
- `03_dynaremcp/source_manifest.json`
- `07_process_logs/replication_source_decisions.md`
- `07_process_logs/dynaremcp_phase_2.md`

## Success Criteria

- Code/data evidence is inventoried.
- Static blockers are known.
- No dependency installation or expensive runtime was required.
- Code evidence is explicitly marked as a witness, not ground truth.

## Veto Conditions

- Stop before clone/download without approval.
- Stop if license/size/availability makes the source inappropriate for the pilot.
- Stop if useful triage requires old dependency installation before static audit.

## Handoff To Phase 3

Proceed only with a paper evidence bundle plus either source-code triage or a clear record that code
triage is unavailable.
