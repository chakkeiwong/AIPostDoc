# D28 Next Discriminating Action

Date: 2026-06-18

## Selected Next Block

```text
BGS_D29_SOURCE_AUTHORITY_TRIAGE_FOR_BRANCH_PROMOTION
```

## Objective

Decide whether local source/code/derivation/witness evidence can promote any of
the planning-leading branches for final implementation, or whether finality is
blocked by unresolved source ambiguity.

## Required D29 Artifacts

```text
source_authority_input_manifest.md
branch_source_authority_ledger.tsv
l64_l64c_demotion_test.md
l68_source_vs_yaml_intent_test.md
eq8_predecessor_bgs_factor_test.md
d29_decision_record.md
d29_close_record.md
senior_pi_readout.md
```

## D29 Evidence Contract

| field | contract |
| --- | --- |
| question | Can local source authority demote any retained branch comparator or L64-C blocker? |
| exact baseline/comparator | D28 triage matrix plus D27 finite candidate family. |
| primary criterion | branch-by-branch source authority ledger with promote/retain/external-blocked verdicts and exact evidence references. |
| veto diagnostics | branch truth without source evidence, candidate pruning, new runtime, source/YAML/model edits, final-model claim, or treating official YAML as an oracle. |
| not concluded | no final BGS model, no policy/QE/CBL validation, no empirical replication, no pydsge validation. |

## Stop Conditions

Stop and close D29 as blocked if:

```text
L64-C demotion conditions are not met;
L68 total-vs-bank-held intent cannot be adjudicated from local artifacts;
EQ8 factor cannot be adjudicated from predecessor/BGS source/code witnesses;
the next action would require external author/source evidence or a human scientific judgment.
```

## Non-Claims

```text
NO_BRANCH_TRUTH_IN_D29_UNLESS_SOURCE_AUTHORITY_SUPPORTS_IT
NO_FINAL_BGS_MODEL
NO_CANDIDATE_FAMILY_PRUNING
NO_RUNTIME_BY_DEFAULT
```
