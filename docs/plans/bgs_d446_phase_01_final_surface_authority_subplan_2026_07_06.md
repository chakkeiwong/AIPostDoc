# D446 Phase 01 Subplan: Final Surface Authority

## Phase Objective

Resolve the final full-BGS surface authority gap as far as current evidence
allows: select a defensible final surface with source/code rationale and matched
implementation evidence, or write a true blocker certificate explaining why the
restricted active-lambda paper-shadow surface remains the strongest defensible
surface.

## Entry Conditions

- Phase 00 has passed.
- D446 matrix and ledger exist.
- Closed D445 lanes remain closed unless new source-backed evidence appears.

## Required Artifacts

- `d446_phase01_five_object_cbl_contract.md`
- `d446_phase01_surface_hypothesis_nodes.md`
- `d446_phase01_source_code_surface_inventory.tsv`
- `d446_phase01_surface_authority_decision.md`
- Bounded runtime logs only if source/code inspection justifies runtime.

All artifacts live under:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d446_remaining_gap_closure_2026_07_06/phase01_final_surface_authority/`.

## Required Checks/Tests/Reviews

- Inspect BGS paper/appendix, YAML/model files, pydsge code, Dynare translation,
  and relevant predecessor code for the five CBL objects.
- Create explicit hypothesis nodes for active-CBL/full-54, active-lambda
  paper-shadow, no-CBL robustness, and joint lambda_CBL/NU_CBL
  reparameterization.
- Run bounded setup/loglike or Dynare replay only after a source/code rationale
  exists.
- Claude read-only review for the final surface decision or blocker; Codex
  fallback if Claude is unavailable or disclosure-blocked.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a final full-BGS surface be selected and defended, or is restricted active-lambda the strongest defensible surface under current evidence? |
| Baseline/comparator | D445 restricted active-lambda surface, D246 predecessor, limited B16 predecessor, source BGS appendix/YAML/code, and pydsge-Dynare bridge evidence. |
| Primary pass criterion | Either a selected surface has source/code rationale and bounded matched implementation evidence, or a true blocker certificate names the exact unresolved source/model objects and falsifiers. |
| Veto diagnostics | Selecting a surface without the five-object CBL contract; validating a surface with evidence from another surface; source YAML/data/model edits; treating no-CBL robustness as paper-faithful without argument. |
| Explanatory diagnostics | Likelihood residuals, setup return codes, equation/code mappings, hypothesis-node rankings. |
| Not concluded | Posterior convergence, synthetic validation, final report submission, exact OBC validation, or paper-error proof. |
| Artifact | Surface authority decision or blocker certificate. |

## Forbidden Claims/Actions

- No source YAML/data/model edits.
- No branch deletion or destructive git operations.
- No unbounded MCMC or posterior runtime.
- No final full-BGS truth claim unless all later gates pass.

## Exact Next-Phase Handoff Conditions

Phase 02 may start when Phase 01 names the selected surface for posterior work,
or when it states that no selected final surface is available and posterior work
must be scoped to the restricted surface or deferred as a true blocker.

## Stop Conditions

Stop only if a senior-PI decision is required to choose between explicit model
changes with different scientific meanings, or if five review/repair rounds do
not converge on the surface authority certificate.
