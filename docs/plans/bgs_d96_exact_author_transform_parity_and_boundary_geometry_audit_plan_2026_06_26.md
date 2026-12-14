# BGS D96 Exact Author-Transform Parity And Boundary Geometry Audit Plan

Date: 2026-06-26

## Phase Objective

D96 follows D95:

```text
D95_SOURCE_MODEL_GEOMETRY_AUDIT_REPAIR_NODE_NOMINATED
```

D95 split the remaining D94 posterior-geometry block into four source-backed
hypotheses. D96 focuses on the two most immediate pre-runtime questions:

1. whether the exact author `bptrans` / `use_prior_transform` implementation is
   present somewhere in installed historical packages or local artifacts; and
2. whether the near-one persistence/root blockers are better understood as a
   transformed-boundary geometry problem before any more sampler time.

D96 is deterministic and read-only. It does not run a sampler.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the next runtime blocked by missing exact author-transform parity, or by source/model boundary geometry that should be repaired before more MCMC? |
| baseline/comparator | D95 offender map and D94 HDF chain summaries. |
| primary pass criterion | D96 runner inspects installed py38 pydsge/emcwrap APIs, local author script, local HDF/artifact metadata, and transformed-coordinate distances for `rho_p`, `rho_lk`, and `rootb1`; writes parity and boundary audit tables plus a next-frontier recommendation. |
| diagnostics that can veto | missing D95/D94/D76 inputs, inability to import the historical py38 packages, unreadable HDF, unresolved parameter names, or a recommendation not grounded in the audit tables. |
| explanatory diagnostics | method presence for `bptrans`, `prep_estim`, `prior_sampler`, transform source snippets, HDF metadata, boundary-distance summaries, and source/YAML anchors. |
| not concluded | no posterior convergence, no posterior validity, no exact author replication unless native implementation is actually found and exercised, no final BGS truth, no source edit. |
| preserving artifacts | D96 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d96_exact_author_transform_parity_and_boundary_geometry_audit_2026_06_26/` plus this plan and master-program row. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D96 starts from D95/D94 evidence. |
| proxy promoted | PASS: boundary distances and API presence nominate next work only. |
| blind runtime | PASS: no sampler or posterior runtime is run. |
| hidden package assumption | PASS: py38 package import and method presence are explicit diagnostics. |
| artifact-answer mismatch | PASS: D96 answers parity/boundary next-frontier, not final model correctness. |

Audit verdict:

```text
D96_PLAN_AUDITED_PARITY_AND_BOUNDARY_GEOMETRY_ONLY
```

## Execution Ladder

1. Inspect py38 pydsge/emcwrap package locations and method availability.
2. Inspect `DSGE` model object after D91-style setup for native transform fields.
3. Search package source and local artifacts for `bptrans`, `use_prior_transform`, and saved sampler metadata.
4. Read D94 HDF and compute transformed/raw boundary summaries for `rho_p`, `rho_lk`, `rootb1`.
5. Write parity status, boundary geometry, artifact search, and recommendation tables.
6. Patch close record and master program.

## Allowed

- Package-local deterministic inspection scripts and outputs.
- Read-only inspection of installed py38 packages and local artifacts.

## Forbidden

- Source YAML/data/model edits.
- Installed package edits.
- New sampler runtime or posterior/MCMC.
- Shock extraction, counterfactuals, economic analysis.
- Final BGS truth or final code/doc gate claims.

## Close Conditions

```text
D96_EXACT_AUTHOR_TRANSFORM_FOUND_AND_NEXT_RUNTIME_NOMINATED
D96_EXACT_AUTHOR_TRANSFORM_ABSENT_BOUNDARY_REPAIR_NOMINATED
D96_PARITY_BOUNDARY_AUDIT_BLOCKED_WITH_EXACT_REASON
```
