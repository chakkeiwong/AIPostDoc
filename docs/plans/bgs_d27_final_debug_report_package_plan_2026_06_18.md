# BGS D27 Final Debug Report Package Plan

Date: 2026-06-18

Master-program row: `0.859DO`

## Objective

Write the PI-readable final debug report package authorized by D26.

The report must preserve the D26 posture:

```text
BGS_DOCUMENTED_PLANNING_LEADING_CANDIDATE_WITH_FINITE_COMPARATOR_FAMILY
```

It must not promote any branch to truth or any candidate to final BGS model.

## Scientific / Engineering Question

What has the D17-D26 debug cycle actually established about the BGS candidate
family, and what remains blocked before a final BGS model claim?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d27_final_debug_report_package_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
final_debug_report.md
candidate_family_table.tsv
evidence_map.tsv
remaining_blockers.md
d27_local_check_record.md
d27_close_record.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What final debug report can be responsibly delivered after D17-D26? |
| exact baseline/comparator | D26 decision package, D25 finite-family report, and D17-D24 runtime/source artifacts. |
| primary criterion | `final_debug_report.md` names all eight finite candidates, identifies `cand_l64a_l68a_eq8a` only as planning-leading, keeps all comparator branches, maps D17-D24 evidence, and lists promotion requirements. |
| veto diagnostics | final-model wording, branch-truth wording, candidate pruning, missing all-eight table, missing L64-C source-boundary status, missing D17-D24 evidence map, source/YAML/model edits, new runtime without new plan, policy/QE/CBL validation wording, or pydsge/empirical readiness wording. |
| explanatory diagnostics | candidate-family table, evidence-map table, blocker list, D26 promotion requirements. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE/CBL transmission validation, no CBL policy validation, no pydsge validation, no empirical/measurement validation, no BGS correctness. |
| preserving artifact | this plan plus D27 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| no new runtime | D26 final-report skeleton | D27 is a reporting package; D17-D24 already supply the covered diagnostics | report may hide missing validation | report must list blockers and promotion requirements | reviewed boundary |
| planning-leading candidate is `cand_l64a_l68a_eq8a` | D22/D25/D26 | source hierarchy plus diagnostics support a lead posture | overclaimed as true/final | local check searches for no-final-model and no-branch-truth labels | reviewed reporting default |
| retain all seven comparators | D22/D25/D26 | runtime diagnostics did not prove branch truth or justify pruning | accidental singleton model claim | local check counts candidate names and non-pruning labels | reviewed default |
| L64-C remains source-boundary only | D18/D25/D26 | no precise executable equation contract exists for L64-C | incorrectly treated as ninth finite `.mod` candidate | local check requires source-boundary wording | reviewed blocker |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D27 uses D26/D25/D17-D24, not a fresh invented baseline. |
| proxy metric risk | CONTROLLED: runtime pass counts are diagnostic evidence only and cannot promote finality. |
| missing stop condition | CONTROLLED: stop if report cannot name all eight candidates, blockers, and non-claims together. |
| unfair comparison risk | CONTROLLED: all eight finite candidates stay in the table. |
| hidden assumption risk | RECORDED: planning-leading is a report posture, not truth. |
| stale context risk | LOW: source artifacts are same-day D17-D26 packages. |
| artifact-answer mismatch | PASS: a final debug report directly answers the current endpoint question. |

Execution may proceed after this audit.

## Required Checks

Local checks must verify:

```text
all eight candidate IDs appear in final_debug_report.md
NO_FINAL_BGS_MODEL appears in final_debug_report.md
NO_BRANCH_TRUTH appears in final_debug_report.md
NO_CANDIDATE_FAMILY_PRUNING appears in final_debug_report.md
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE appears in final_debug_report.md
candidate_family_table.tsv has eight candidate rows plus header
evidence_map.tsv has D17-D24 rows
no `.mod` or YAML file is edited by D27
```

## Forbidden Actions

```text
NO_NEW_RUNTIME_IN_D27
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
