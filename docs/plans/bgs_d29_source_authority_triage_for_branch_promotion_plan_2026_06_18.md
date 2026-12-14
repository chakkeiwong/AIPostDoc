# BGS D29 Source Authority Triage For Branch Promotion Plan

Date: 2026-06-18

Master-program row: `0.859DQ`

## Objective

Inspect local source/code/witness/derivation artifacts for L64, L64-C, L68, and
EQ8 and decide whether any retained comparator can be demoted for final
implementation, or whether finality remains blocked by unresolved source
ambiguity.

## Scientific / Engineering Question

Can local source authority promote any planning-leading branch beyond
planning-leading status without overclaiming branch truth?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d29_source_authority_triage_for_branch_promotion_2026_06_18/
```

Required artifacts:

```text
source_authority_input_manifest.md
branch_source_authority_ledger.tsv
l64_l64c_demotion_test.md
l68_source_vs_yaml_intent_test.md
eq8_predecessor_bgs_factor_test.md
d29_decision_record.md
d29_local_check_record.md
d29_close_record.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can local source authority demote any retained branch comparator or L64-C blocker? |
| exact baseline/comparator | D28 triage matrix and D27 finite candidate family. |
| primary criterion | A branch-by-branch source authority ledger with `PROMOTE`, `RETAIN`, or `EXTERNAL_BLOCKED` verdicts, exact evidence references, and demotion tests. |
| veto diagnostics | branch truth without source evidence, candidate pruning, new runtime, source `.mod` edit, YAML edit, final-model claim, treating official YAML as oracle, or missing L64-C demotion test. |
| explanatory diagnostics | line-64 dependency package, L64-C boundary, line-68 witness package, EQ8/BGS YAML witness map, D20/D21/D23 branch consequences. |
| not concluded | no final BGS model, no policy/QE/CBL validation, no empirical replication, no pydsge validation, no BGS correctness. |
| preserving artifact | this plan plus D29 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| no new runtime in D29 | D28 selected source-authority path | branch promotion is source-authority question before validation runtime | runtime results mistaken for truth | local checks require no-runtime label | reviewed boundary |
| use local artifacts first | repo has extensive witness packages | user asked to continue until blocker; local corpus is already rich | miss newer public errata | if local artifacts fail, next action may be external/public search gate | reviewed default |
| promote only with demotion evidence | anti-overclaim discipline | selecting a lead is not enough; retained comparator must be demotable | fake singleton model | ledger must state demotion test result | reviewed default |
| official YAML is witness, not oracle | prior branch witness map | BGS YAML may be official implementation witness but cannot alone overrule paper/source ambiguity | YAML bug or oracle overclaim | require source/YAML role column | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: starts from D27/D28, not raw failed candidates. |
| proxy metric risk | CONTROLLED: D17-D24 runtime consequences are explanatory, not promotion criteria. |
| missing stop condition | CONTROLLED: each branch test has retain/external-blocked outcomes. |
| unfair comparison risk | CONTROLLED: retained comparators can only be demoted by explicit evidence. |
| hidden assumption risk | RECORDED: source authority may be insufficient locally. |
| stale context risk | MODERATE: local artifacts may not include all public errata; if so D29 must close with external-search next step, not pretend finality. |
| artifact-answer mismatch | PASS: ledger directly answers branch promotion from source authority. |

Execution may proceed after this audit.

## Required Checks

Local checks must verify:

```text
branch_source_authority_ledger.tsv has rows for L64, L64-C, L68, and EQ8
l64_l64c_demotion_test.md exists and names L64-A/L64-B/L64-C
l68_source_vs_yaml_intent_test.md exists and names L68-A/L68-B
eq8_predecessor_bgs_factor_test.md exists and names EQ8-A/EQ8-B
d29_decision_record.md gives a next action
NO_FINAL_BGS_MODEL appears
NO_BRANCH_TRUTH appears
NO_CANDIDATE_FAMILY_PRUNING appears
NO_NEW_RUNTIME_IN_D29 appears
```

## Forbidden Actions

```text
NO_NEW_RUNTIME_IN_D29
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
NO_BRANCH_TRUTH_WITHOUT_SOURCE_AUTHORITY
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
