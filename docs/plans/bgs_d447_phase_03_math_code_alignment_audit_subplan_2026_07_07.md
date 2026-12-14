# BGS D447 Phase 03 Subplan: Math-Code Alignment Audit

Date: 2026-07-07

Status: `DRAFT_UNDER_REVIEW`

## Phase Objective

Audit the most important equation-code connections in the final report:
pydsge-Dynare likelihood bridge, parameter/observable mappings, OBC mask
diagnostics, and synthetic/ridge evidence.

## Entry Conditions Inherited From Previous Phase

- Phase 2 repair queue exists.
- Phase 2 identifies which claims depend on executable or package-local evidence.

## Required Artifacts

- `docs/AIpostdoc/finalBGS/d447_math_code_alignment_audit.md`
- Updated `docs/AIpostdoc/finalBGS/d447_repair_queue.tsv`
- `docs/plans/bgs_d447_phase_03_math_code_alignment_audit_result_2026_07_07.md`

## Required Checks, Tests, Reviews

- Use `search_latex`/`latex_label_lookup` to extract equations tied to code.
- Use `audit_math_to_code` and `code_implements_equation` on bounded code
  snippets or scripts, not the whole repository.
- Verify that any structural match remains diagnostic and is not called proof.
- Check that the report explains pydsge-Dynare bridges as same-object only where
  the earlier evidence supports that phrase.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Do the report's executable-evidence claims match the code/equation structure well enough for committee-readable explanation? |
| Baseline/comparator | D446 math prose and selected package-local code/evidence scripts. |
| Primary criterion | Each code-backed high-stakes claim has a diagnostic alignment status and a TeX repair/downgrade if needed. |
| Veto diagnostics | Whole-repo token overlap is treated as code proof; code snippets are unrelated to the cited equation; same-object claims exceed evidence; source code is edited. |
| Explanatory diagnostics | Structural term matches, missing terms, alias conflicts, code-path coverage. |
| Not concluded | Code correctness, upstream package correctness, exact replication, or posterior convergence. |

## Forbidden Claims And Actions

- Do not edit source YAML/data/model/code.
- Do not run unbounded posterior/MCMC.
- Do not use structural code match as scientific proof.

## Exact Next-Phase Handoff Conditions

Advance to Phase 4 if:

- math-code audit artifact exists;
- code-backed report claims are marked as support, partial support, diagnostic
  only, conjecture, or nonclaim;
- repair queue has concrete TeX edits.

## Stop Conditions

- No relevant code/evidence path can be identified for a high-stakes code-backed
  claim.
- Alignment audit requires runtime execution outside current authorization.
- Repair would need a new scientific direction decision.
