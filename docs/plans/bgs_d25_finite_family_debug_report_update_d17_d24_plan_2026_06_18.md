# BGS D25 Finite-Family Debug Report Update D17-D24 Plan

Date: 2026-06-18

Master-program row: `0.859DM`

## Objective

Write a PI-readable finite-family debug report update consolidating D17-D24.
D25 should convert the runtime ladder evidence into a readable candidate board:
what is planning-leading, what remains a comparator, what runtime evidence has
shown, and what still blocks a final BGS model/debug report.

## Scientific / Engineering Question

After D17-D24, what is the current finite-candidate state, and what exact next
task is justified before any final BGS model claim?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d25_finite_family_debug_report_update_d17_d24_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
run/synthesize_d25_candidate_status.py
run/candidate_status_board.tsv
finite_family_debug_report_d17_d24.md
remaining_blockers_and_next_tasks.md
d25_local_check_record.md
d25_close_record.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What is the current finite-family BGS candidate state after D17-D24? |
| exact baseline/comparator | Planning-leading `cand_l64a_l68a_eq8a` versus the seven retained finite candidates and L64-C source boundary. |
| primary criterion | A readable report and candidate-status board citing D17-D24 artifacts, preserving branch hierarchy and non-claims. |
| veto diagnostics | new runtime, source/YAML edit, candidate pruning, branch-truth wording, final-model wording, policy/QE/CBL validation wording, or report that omits remaining blockers. |
| explanatory diagnostics | D17/D19 monetary L64 hotspot, D18 L64 timing explanation, D20 EQ8 investment observability, D21 mechanism sensitivity, D22 branch board, D23/D24 policy-binding coverage. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE/CBL transmission validation, no pydsge validation, no empirical/measurement validation, no BGS correctness. |
| preserving artifact | this plan plus D25 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| no new runtime in D25 | D24 next boundary | D25 is synthesis after coverage run | hides runtime gap | report must name remaining runtime/source gaps | reviewed boundary |
| planning-leading candidate stays `cand_l64a_l68a_eq8a` | source hierarchy plus D22 | runtime evidence did not overturn source-favored status | overpromotes source hierarchy | report says planning-leading, not true/final | reviewed default |
| all eight candidates retained | D17-D24 no-pruning results | diagnostics are not branch-truth tests | report implies pruning | status board must include all eight rows | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: report distinguishes source-favored planning lead from runtime hotspots. |
| proxy metric risk | CONTROLLED: runtime tables classify diagnostics only; no truth/pruning claims. |
| missing stop condition | CONTROLLED: stop if candidate board does not include all eight finite candidates or required D17-D24 references. |
| unfair comparison risk | CONTROLLED: report labels shock-specific evidence and does not merge all metrics into a truth score. |
| hidden assumption risk | RECORDED: planning-leading status depends on source hierarchy, not runtime dominance. |
| stale context risk | LOW: D17-D24 chain is same-day current state. |
| artifact-answer mismatch | PASS: report directly answers the senior-PI candidate-state question. |

Execution may proceed after this audit.

## Forbidden Actions

```text
NO_NEW_RUNTIME_IN_D25
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
