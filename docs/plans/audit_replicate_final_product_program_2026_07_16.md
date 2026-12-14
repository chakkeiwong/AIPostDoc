# Audit-Replicate Final Product Master Program

Date: 2026-07-16  
Lane: `audit_replicate_controller` only  
Status: `COMPLETE_FINAL_CONTROLLER_WITH_SCIENTIFIC_LIMITS`  
Supervisor/executor: Codex  
Optional material reviewer: Claude, read-only only  
Runbook: `docs/plans/audit_replicate_final_product_program_2026_07_16/runbook.md`

## Mission

Produce the final single-user academic Audit-Replicate controller:

```bash
dynaremcp audit-replicate run \
  --paper <paper-metadata.json> \
  --corpus <corpus-dir> \
  --out <fresh-output-dir>
```

The command must carry declared paper and corpus evidence through a resumable,
source-grounded scientific workflow and produce either exact replication,
partial replication, the strongest defensible reconstruction, or a true
blocker with the best reconstruction still available.

The controller does not invent paper-specific mathematics. A typed research
recipe inside the corpus owns source locations, equations or transformations,
candidate definitions, runtime/no-run instructions, numerical vetoes, target
comparisons, and nonclaims. Target-neutral adapters validate and execute that
recipe, preserve provenance, apply vetoes, rank candidates, and assemble the
report and code package.

## Scope And Product Boundary

This program may edit Audit-Replicate source, tests, control-plane files,
program documents, and a new unseen-paper pilot corpus. It must not modify the
concurrent industry-DSGE/AIpostdoc lane or unrelated dirty worktree files.

The product is a local, single-user academic controller over declared local or
bounded-public evidence. It is not a hosted autonomous scientist, a universal
paper interpreter, or a guarantee of exact replication.

## Gap Mapping

The authoritative gap ledger is
`docs/AIpostdoc/audit_replicate_controller/mission_gap_backlog.json`.

| Phase | Gaps primarily addressed |
| --- | --- |
| P0 | establishes truthful baseline for all gaps |
| P1 | `arc_gap_07`, `arc_gap_08` |
| P2 | `arc_gap_02`, `arc_gap_03`, `arc_gap_04`, `arc_gap_05`, `arc_gap_09` |
| P3 | `arc_gap_01`, `arc_gap_06` and integration of P2 |
| P4 | scientific preflight for the unseen-paper proof |
| P5 | behavioral proof for all nine controller gaps |
| P6 | six `arc_ag_gap_*` rows, closure or true blocker |
| P7 | final gap audit, package, mission-control close or honest partial close |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can one reusable local controller take a fresh paper plus declared corpus evidence through scientific reconstruction, restart, report, and close without manual state authoring? |
| Baseline | Direct expert orchestration used for Hansen, Born-Pfeifer, and Aguiar-Gopinath, plus the accepted reviewed-evidence core from the 2026-07-15 refactor. |
| Primary criterion | One supported paper/corpus/output command completes a genuinely unseen-paper run with substantive evidence at every applicable stage, valid restart behavior, a reader report, a code package, and a state-derived scientific verdict. |
| Vetoes | Reviewed package used as unseen input; manual state mutation; paper branch added to generic core; wrong baseline; silent default; proxy promoted to scientific evidence; numerical veto ignored; duplicate effect after restart; unavailable raw witness overclaimed; default test command not green; report generated from empty stage receipts. |
| Explanatory only | Test count, stage count, file count, adapter count, runtime, reviewer agreement, and code size. |
| Not concluded | Universal replication, exact replication of arbitrary papers, correctness of every paper, hosted autonomy, product readiness, publication acceptance, or guaranteed closure of source-contingent Aguiar questions. |
| Durable artifacts | This program and runbook, phase results, source/tests, HP pilot corpus/run/package, Aguiar closure audit, updated gap ledger, final mission-control state, and release verification. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Manifest-driven research recipe | successful cases show paper mathematics cannot be target-neutral | separates reusable orchestration from paper-specific scientific content | recipe merely wraps a completed result | require source inputs, executable/no-run method, targets, vetoes, and fresh stage outputs | product architecture |
| Existing event/artifact store | accepted refactor and restart tests | already provides locking, provenance, recovery, and idempotency substrate | context cannot reconstruct a manifest plugin after restart | persist recipe identity and reconstruct adapters from manifest | reviewed baseline |
| In-process adapters for deterministic stages | smallest reliable local implementation | avoids unnecessary subprocess complexity | crash occurs between effect and receipt | atomic workspace outputs plus replay-safe execution and interruption tests | baseline |
| Subprocess runtime adapter | runtime may be non-idempotent and needs timeout/environment capture | preserves command and process evidence | duplicate execution on uncertain restart | indeterminate boundary and explicit resolution; never blind retry | reviewed design |
| HP filter paper as unseen pilot | durable primary source exists; no completed Audit-Replicate package or case plugin exists | small deterministic mathematical object with analytical and independent-library checks | prior Hansen notes leak a completed answer or the pilot is too trivial | restrict input to source plus newly authored recipe; disclose prior targeted citation reading; compare against independent dense/KKT and statsmodels implementations | selected development pilot |
| Quarterly lambda 1600 | HP source and captured technical note | published quarterly convention | convention mistaken for universal optimum | treat as paper target, not default policy; sensitivity is explanatory | source-bound target |
| No new public retrieval for initial pilot | source PDF is already durable locally | permits immediate offline proof | source lacks endpoint or data detail | P4 source sufficiency gate; bounded search only if a precise missing fact matters | baseline |
| Aguiar closure is evidence-contingent | existing Milestone 14 limits | historical artifacts may not be recoverable | administrative pressure invents evidence | each gap needs a primary-source artifact or true-blocker search record | hard boundary |

## Skeptical Plan Audit

The plan rejects the following false solutions:

- relabeling registered reviewed-package replay as paper/corpus automation;
- treating a schema or adapter protocol as scientific capability;
- accepting empty receipts at foundation, execution, validation, or report
  stages;
- encoding HP-specific logic in the controller rather than in the pilot recipe;
- using output proximity as an engineering pass condition;
- declaring Aguiar gaps closed because public search found nothing;
- making the controller execute arbitrary shell strings without an explicit
  local command contract, timeout, CPU policy, and declared outputs;
- closing Milestone 15 while any mission-blocking gap is open or partial.

The plan passes preflight because the final claim is tied to actual unseen
paper behavior, the baseline is the strongest current manual workflow, proxy
metrics are explanatory only, restart effects are explicit, and scientific
unknowns have honest blocker paths.

## Phase Index

| Phase | Objective | Subplan | Required result |
| --- | --- | --- | --- |
| P0 | Freeze truthful baseline and architecture decision | `subplans/P0_baseline_and_architecture.md` | `results/P0_result.md` |
| P1 | Fix test isolation and raw-witness scope | `subplans/P1_reproducibility_baseline.md` | `results/P1_result.md` |
| P2 | Implement recipe contract and real adapters | `subplans/P2_scientific_recipe_and_adapters.md` | `results/P2_result.md` |
| P3 | Implement CLI/service/restart integration | `subplans/P3_cli_service_restart.md` | `results/P3_result.md` |
| P4 | Build and preflight HP unseen-paper corpus | `subplans/P4_hp_unseen_paper_preflight.md` | `results/P4_result.md` |
| P5 | Execute HP end-to-end proof and repair | `subplans/P5_hp_vertical_slice_execution.md` | `results/P5_result.md` |
| P6 | Investigate Aguiar scientific gaps | `subplans/P6_aguiar_scientific_closure.md` | `results/P6_result.md` |
| P7 | Final release, gap audit, and mission close | `subplans/P7_final_release_and_close.md` | `results/P7_result.md` |

## Repair Loop

For every phase:

```text
precheck
-> smallest discriminating check
-> implement or execute
-> compare with primary criterion and vetoes
-> focused repair if the evidence contract is unchanged
-> rerun focused checks
-> write one consolidated phase result
-> advance only when entry conditions for the next phase are explicit
```

A repairable implementation, test, schema, path, or report defect is not a
reason to stop. Stop only for another-lane overlap, unavailable required source
after bounded search, credentials/private/paywalled data, install, GPU, broad
or long compute, publication, destructive action, commit/push, or a material
change to the scientific question/comparator.

## Authority

Routine local edits, tests, compilation, deterministic diagnostics, bounded
public scholarly search, and short CPU work follow the standing academic
profile. This program does not authorize installs, GPU use, private access,
paid external services beyond the configured read-only reviewer, publication,
commit/push, destructive action, or scientific/default/product promotion.

P5 may execute only locally authored deterministic HP-filter code with a
bounded CPU timeout. P6 may perform bounded public source search and local
deterministic analysis; any historical third-party model execution, empirical
data acquisition, or broader runtime crosses a fresh decision boundary.

## Completion

`FINAL_PRODUCT_COMPLETE_WITH_SCIENTIFIC_LIMITS` requires:

- all nine controller gaps closed with dated artifacts;
- default lane tests green without caller environment setup;
- a clean-checkout package contains every artifact needed for its claims;
- paper/corpus/output CLI, real adapters, and restart tests pass;
- the HP pilot closes from fresh input through reader report and code package;
- final report distinguishes exact, partial, best reconstruction, and true
  blocker outcomes;
- each Aguiar gap is closed or has a source-grounded true-blocker plus the best
  remaining scientific reconstruction;
- mission control and the gap ledger state the final limits exactly.

If the controller passes but some Aguiar source-contingent gaps remain truly
blocked, the valid final status is
`FINAL_CONTROLLER_COMPLETE_AGUIAR_SCIENCE_PARTIAL_WITH_TRUE_BLOCKERS`.
