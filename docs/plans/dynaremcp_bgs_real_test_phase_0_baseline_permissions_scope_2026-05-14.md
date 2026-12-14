# BGS Real Test Phase 0 Subplan: Baseline, Permissions, And Scope

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Status: governed planning artifact; no execution yet

## Goal

Create a reproducible pilot baseline and permissions record before touching the public paper,
replication code, data, or generated model artifacts.

## Governance

Allowed without further approval:

- inspect local git state for DynareMCP, ResearchAssistant, and MathDevMCP,
- create `/tmp/dynaremcp_bgs_real_test` and empty phase directories,
- create process-log skeletons,
- record planned public URLs.

Requires human approval:

- downloading the paper PDF,
- opening or downloading author code/data pages,
- cloning any external repository,
- installing packages,
- copying any generated artifact back into a repo.

Forbidden:

- running pydsge, MCMC, posterior scripts, or code from the replication package,
- committing external PDFs, replication trees, large data, or posterior files,
- editing ResearchAssistant or MathDevMCP source during the pilot,
- claiming a paper typo before the issue ledger records evidence and review status.

## Inputs

- Master program.
- Three repo paths:
  - `/home/chakwong/python/DynareMCP`
  - `/home/chakwong/python/ResearchAssistant`
  - `/home/chakwong/python/MathDevMCP`
- Target paper URL.

## Execution Instructions

1. Read the master program and this subplan.
2. Record git states:
   - `git status --short --branch`
   - `git log -3 --oneline`
3. Record known unrelated local files:
   - DynareMCP `.codex`,
   - ResearchAssistant proposal build byproducts.
4. Create the pilot root and directory structure under `/tmp/dynaremcp_bgs_real_test`.
5. Create:
   - `07_process_logs/run_manifest.md`,
   - `07_process_logs/tool_call_trace.jsonl`,
   - `07_process_logs/human_decisions.md`.
6. Write the permission policy and first stop/go checkpoint into `run_manifest.md`.

## Checks

- `git diff --check` in DynareMCP after any plan/log edits.
- `test -d /tmp/dynaremcp_bgs_real_test/07_process_logs`
- Confirm no external download/clone/install happened.

## Outputs

- `/tmp/dynaremcp_bgs_real_test/07_process_logs/run_manifest.md`
- `/tmp/dynaremcp_bgs_real_test/07_process_logs/human_decisions.md`
- `/tmp/dynaremcp_bgs_real_test/07_process_logs/tool_call_trace.jsonl`

## Success Criteria

- Repos and commits are recorded.
- Permissions and forbidden actions are explicit.
- Pilot workspace exists.
- No public paper/code/data has been fetched yet unless separately approved.

## Veto Conditions

- Stop if any repo has unresolved merge/conflict state.
- Stop if user approval for public PDF/code access is absent.
- Stop if pilot output would require writing into a repo before a separate commit plan.

## Handoff To Phase 1

Proceed only if the user approves public paper access and the manifest names the exact PDF URL.
