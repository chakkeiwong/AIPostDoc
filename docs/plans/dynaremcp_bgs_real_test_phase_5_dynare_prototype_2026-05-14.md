# BGS Real Test Phase 5 Subplan: Dynare Diagnostic Branch Testing

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: DynareMCP
Status: governed planning artifact; no execution yet

Review role: `execution_plan`.

This subplan is an `execution_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It must carry or inherit full controller, transition, stop-certificate, diagnostic `.mod`
portfolio, and artifact-class governance for Phase 5 diagnostic branch testing.

## Goal

Test declared candidate model branches using Dynare diagnostics where permitted, with all
assumptions, deviations, failures, and blockers recorded. Dynare is a diagnostic harness for
forensic tree search, not proof that paper or pydsge code is right.

The prototype exists only to answer the research-salvage question: is there a coherent mechanism
worth continued evaluation? It is not a local goal to make Dynare run at any cost.

Revised tree-search framing:

- Phase 5 may run before a final reconstructed model exists if Phase 4 has produced explicit
  `diagnostic_branch` cards.
- A Phase 5 `.mod` file must be named and recorded as `diagnostic_candidate_mod`, not final
  implementation.
- The purpose is to collect evidence, prune branches, and loop back to Phase 4, not to force one
  model to work.

Candidate-portfolio framing:

- Do not describe the Dynare status as "no `.mod` is possible" when diagnostic or candidate branch
  files exist.
- Maintain a portfolio of `.mod` candidates. Each candidate is a test instrument for a declared
  model world, not a final implementation unless it passes the separate implementation-readiness
  gate.
- For each candidate `.mod`, document:
  - branch/world represented;
  - included equations;
  - excluded equations and boundary layers;
  - economic pros;
  - economic cons;
  - source/witness support;
  - diagnostics already run;
  - diagnostics still needed;
  - branch score;
  - forbidden claims.
- A final Phase 5 report must say how many branch reports exist, how many actual `.mod` files exist,
  which candidates survive, which are pruned, and which tests should be run next.

MCTS-style `.mod` candidate governance:

- Phase 5 is the diagnostic `.mod` portfolio phase for selected implementation-relevant research
  nodes. A `.mod` file is a hypothesis artifact for one declared world, not a correctness claim.
- Every selected Phase 5 branch node must run exactly three rounds unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate is written: branch evidence and
  hypotheses; source/timing/closure diagnostics; branch report, ranking, and critic review.
- No branch node may be admitted, blocked, pruned, expanded, or requeued before round 3 unless the
  early-stop certificate proves `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Allowed transitions are `frontier -> selected -> round_1_complete -> round_2_complete ->
  round_3_complete -> admitted_local | expanded | pruned | blocked_after_research_attempts |
  requeued_with_updated_score`, with early terminal transitions only to `true_veto`,
  `requires_human_decision`, or `scope_invalid`.
- Safe admissible child branch nodes force `expanded` or `requeued_with_updated_score`, not
  terminal blocking. Dynare failures that expose testable child worlds must create child nodes
  rather than end the search.
- Node selection must use the canonical ordinal UCB-style score in
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`. Phase 5 branch nodes must
  record `raw_value`, `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and
  one-sentence justification for each scorecard field. In Phase 5, `mod_candidate_unlock` and
  `.mod` badge delta must be explicit, while `local_completion_risk` must veto branches that only
  create attractive but unpromotable `.mod` artifacts.
- Phase 5 must enforce exploration pressure across diagnostic candidate worlds. The controller
  should not spend the run only on the currently broadest candidate if underexplored branches can
  prune worlds, advance badge evidence, or expose no-mod certificates. No model family may exceed
  the canonical concentration cap without a written concentration certificate.
- At node disposition, each selected branch must create and rank a diagnostic `.mod` candidate or
  write a no-mod certificate. The controller artifact must cite the `.mod` path, branch report, or
  no-mod certificate.
- Rank every candidate by completeness, soundness, diagnostic performance, uncertainty, and
  overclaim risk. Allowed statuses are `diagnostic_hypothesis_artifact`,
  `weak_diagnostic_candidate`, `reduced_candidate`, `source_parity_candidate`,
  `prototype_candidate`, `implementation_ready_candidate`, and `blocked_no_honest_candidate`.
- A successful parse, timing check, residual smoke test, or local solve can improve diagnostic
  performance only. It does not promote the branch to corrected model, thesis-grade report, TFP
  readiness, or production implementation without separate gates.
- Phase 5 stop/review artifacts must include a frontier-wide table enumerating every queued branch
  node and provisional child with node id, parent id, depth, status, rounds used, disposition proof,
  citation lines, and `.mod` candidate/no-mod requirement.
- Artifact classes remain distinct: documented candidate model, diagnostic `.mod`,
  implementation-ready `.mod`, partial thesis, and thesis-grade report require separate review
  targets and gates.
- Phase 5 diagnostic evidence may update or create a `documented_candidate_model` commitment
  record only when the branch remains a coherent hypothesis world after diagnostics. The record
  must include branch scope, assumptions, equation inventory, witness map, contradiction audit,
  rival-world comparison, diagnostic result summary, `.mod`/no-mod disposition, next-test ladder,
  and falsification/pruning rule. Passing `documented_candidate_model` does not imply any `.mod`
  badge beyond the evidence explicitly recorded.

Post-overnight `.mod` promotion and chapter-implication law:

- Phase 5 must tie each diagnostic `.mod` candidate to the selected research node disposition and
  the chapter package it could advance. Each branch report and portfolio row must include:
  ```text
  target_chapter:
  chapter_completion_impact:
  chapter_package_requirements_advanced:
  chapter_package_requirements_missing:
  mod_candidate_promotion_target:
  ```
- A diagnostic `.mod` candidate may be created before final correctness when the hypothesis world
  is sufficiently specified. It remains a diagnostic artifact until the promotion badges below are
  evaluated.
- Promotion to `implementation_ready_candidate` requires explicit badge rows:
  ```text
  parse:
  count:
  timing:
  residual:
  steady_state:
  determinacy:
  OBC_runtime:
  data_contract:
  likelihood_readiness:
  ```
  Each badge must be `pass`, `fail`, `blocked`, `not_applicable`, or `not_attempted`, with evidence
  path, claim limit, and next child node when not passed.
- Failed, blocked, or not-attempted badges must create Phase 4/5/6/7 child work packages when safe
  child work exists. They cannot be left as unpromoted portfolio prose.
- `mod_candidate_promotion_ACCEPT` certifies only the promotion target under review. It does not
  certify `chapter_package_ACCEPT`, `final_thesis_artifact_ACCEPT`, paper correctness, TFP
  readiness, or production implementation.
- A no-mod certificate is valid only when no honest diagnostic candidate world is sufficiently
  specified. It must list missing equations, closures, assumptions, normalizations,
  data/measurement objects, and the child nodes needed to make a diagnostic `.mod` candidate
  possible.

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One Phase 5 branch remains a coherent, bounded, ranked, testable, falsifiable hypothesis world worth documenting after diagnostic evidence. | Corrected BGS model, diagnostic `.mod` success, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One explicit branch/hypothesis world has a syntactic/testable Dynare representation under stated assumptions and available diagnostics. | Corrected BGS model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | The branch passes separate implementation gates for closure, timing, assumptions, normalizations, required diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | Coherent scholarly synthesis exists with explicit blocked sections and candidate Dynare portfolio evidence. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | All chapter package gates and final critic gates pass. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

## Governance

Allowed:

- create prototype files under `/tmp/dynaremcp_bgs_real_test/05_dynare_model`,
- run DynareMCP source/timing/equation diagnostics,
- run Dynare only on the pilot prototype,
- reduce the model only when the branch explicitly records exclusions and closure assumptions,
- test multiple candidate branches in parallel when the user explicitly asks for parallel agents and
  each agent owns a disjoint branch or branch cluster.

Requires later human review before representative-model or final implementation claims:

- accepting a reduced prototype as representative rather than diagnostic,
- copying a prototype back into the DynareMCP repo.

Does not require prior human approval:

- adding explicitly labeled diagnostic closure assumptions to a branch card when they are needed
  only to test/prune a candidate world;
- creating assumption nodes for alternative wedges, normalizations, or calibration placeholders;
- running source/timing/equation-count/residual-smoke diagnostics on diagnostic branches;
- looping back to Phase 4 when Dynare diagnostics expose missing primitives or closures.

Requires separate approval:

- expanding the branch budget beyond the planned bounded search;
- running external replication code, pydsge, package installs, large jobs, MCMC/HMC/posterior jobs,
  or copying artifacts into a repo.

Forbidden:

- mutating external replication source in place,
- forcing a solution by silently changing economics,
- claiming full model success when only a subset runs.
- treating a successful Dynare parse/solve as proof that paper or code is correct.
- repeatedly patching the `.mod` file without feeding each failure back into the problem cards and
  reconstruction ledger.
- naming a diagnostic branch file as if it were the reconstructed final model.
- merging branch-specific assumptions into the main model note without audit.

## Inputs

- Phase 4 annotated model specification.
- Issue ledger.
- Problem cards.
- Branch ledger and branch iteration plan, if tree-search mode is active.
- Human-review checklist decisions.
- Explicit Phase 4 model-block status showing a closed surviving world, reduced closed world, or
  diagnostic branch cards are ready for testing.

## Execution Instructions

0. Confirm that Phase 4 has either:
   - a closed surviving world;
   - a reduced closed world; or
   - one or more `diagnostic_branch` cards.
   If none exists, write `05_dynare_model/blocked_dynare_status.md` and stop.
1. For each active branch, create a branch directory:
   - `05_dynare_model/branches/<branch_id>/`.
2. If the branch is diagnostic, create:
   - `05_dynare_model/branches/<branch_id>/diagnostic_candidate_mod.mod`.
   Do not create `reconstructed_bgs_world.mod` unless a dominant closed world has been selected.
3. Add declarations, parameters, shocks, model equations, and steady-state/calibration placeholders
   only as declared by the branch card.
4. Run DynareMCP:
   - `analyze_model_source`,
   - `extract_symbol_table`,
   - `list_equations`,
   - `inspect_timing`,
   - residual diagnostics,
   - `run_model` only when source checks are meaningful.
5. For each branch, record:
   - parse/symbol status;
   - equation count;
   - timing diagnostics;
   - residual diagnostics;
   - steady-state/determinacy status if allowed;
   - promotion badge status for parse, count, timing, residual, steady-state, determinacy, OBC
     runtime, data contract, and likelihood readiness;
   - target chapter and chapter-package requirements advanced or missing;
   - assumptions used;
   - failures and next loop-back action.
   - pros and cons of using the branch as the next candidate `.mod` for testing.
   - whether the branch satisfies, fails, or needs revision against the
     `documented_candidate_model` gate.
6. Feed diagnostics back into:
   - issue ledger,
   - problem cards,
   - branch ledger,
   - implementation delta log,
   - annotated note.
7. Score each branch:
   - algebraic consistency;
   - witness consistency;
   - closure without invention;
   - diagnostic success;
   - minimal assumptions;
   - economic plausibility;
   - TFP/data portability.
8. Mark branches as `branch_survived`, `branch_failed`, `branch_pruned`,
   `documented_candidate_model`, `dominant_surviving_world`, or `loop_back_to_phase4`.
8a. Maintain or update `05_dynare_model/mod_candidate_portfolio.md` with the full candidate
    portfolio, including all generated `.mod` files and branch reports without `.mod` generation.
9. If a Dynare failure occurs, apply the forensic problem-resolution loop:
   - classify the failure,
   - identify the mathematical artifact or closure condition involved,
   - if a primitive derivation is missing, create or update a derivation task card and attempt the
     local derivation/test frontier before stopping,
   - formulate competing explanations,
   - run only allowed diagnostics,
   - update the salvage decision rather than silently editing until the model runs.
10. If a branch is blocked by a missing primitive derivation but the derivation can be attempted
    from existing evidence, loop back within Phase 4/5 automatically and do the derivation work:
    - derive the relevant FOC, law of motion, balance sheet, complementarity system, measurement
      equation, or state-space object;
    - test candidate worlds with algebra, timing, dimensions, closure, and witness consistency;
    - update the branch card and problem card;
    - retry only diagnostics that the revised branch justifies.
11. If all branches fail, loop back to Phase 4 and revise problem cards/branch choices. Default limit:
   4-5 iterations and 3-5 branches per iteration unless the user approves more.

## Checks

- DynareMCP output has model/equation/timing provenance.
- Residual/run failures map to issue IDs.
- Generated artifacts remain in pilot workspace.
- No unexplained equations or parameters are introduced.
- Every diagnostic `.mod` links to a branch card and problem cards.
- The candidate portfolio distinguishes "diagnostic candidate", "reduced candidate",
  "source-parity candidate", "OBC fixture", and "implementation-ready" statuses.
- The report never collapses "not implementation-ready" into "no `.mod` exists."
- Branch results update the branch ledger and problem cards.
- Parallel branch agents, if used, write to disjoint branch directories.

## Outputs

- `05_dynare_model/reconstructed_bgs_world.mod` only after a dominant closed world is selected
- `05_dynare_model/branches/<branch_id>/diagnostic_candidate_mod.mod`
- `05_dynare_model/mod_candidate_portfolio.md`
- `05_dynare_model/blocked_dynare_status.md` if prototype construction is not justified
- `05_dynare_model/branch_test_results.json`
- `05_dynare_model/branch_scorecard.md`
- `03_dynaremcp/model_ir_v2.json`
- `03_dynaremcp/dynare_analysis.json`
- `03_dynaremcp/dynare_run_result.json`
- `04_model_note/implementation_delta_log.md`

## Success Criteria

- Each diagnostic branch parses or fails with documented blockers.
- Symbol, equation, and timing diagnostics are available.
- Implementation choices are traceable to the branch card, note, or human decisions.
- Dynare failures are mapped to rejected/modified worlds, not patched silently.
- The prototype result supports a decision package: discard, salvage reduced mechanism, continue
  reconstruction, or request specific human/evidence input.
- Search state is explicit: survived, pruned, dominant, or loop-back.

## Veto Conditions

- Do not stop merely because Phase 4 does not approve a final closed world. Continue if Phase 4
  provides diagnostic branch cards or if a bounded branch set can be formulated from recorded
  problem cards without overclaiming.
- Do not stop merely because success requires economic changes. Stop only if the changes would be
  undocumented or would be used as final economics. For diagnostics, convert them into explicit
  assumption nodes and branch choices.
- Stop if model reduction or branch closure assumptions are required but not recorded.
- Do not stop merely because a primitive derivation is missing; first attempt the automatic local
  derivation/test loop when the required witnesses are already available.
- Do not stop merely because Dynare errors expose missing core equations. First apply the forensic
  loop: derive the missing primitive where possible, form candidate closure worlds, test/prune them,
  and update problem cards. Stop only when the allowed derivation/test frontier is exhausted.
- Stop if the search would exceed the branch/iteration budget without pruning.
- Stop if an agent starts optimizing one branch as the final model instead of reporting evidence.

## Handoff To Phase 6

Proceed only when model observables and measurement equations are clear enough to draft a data
contract, even if full solve remains blocked. If branch diagnostics reveal unresolved assumptions,
loop back to Phase 4 before treating any branch as dominant.
