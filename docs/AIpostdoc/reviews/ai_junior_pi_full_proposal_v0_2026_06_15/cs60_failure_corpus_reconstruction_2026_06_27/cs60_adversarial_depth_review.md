# CS60 Adversarial Depth Review

Date: 2026-06-27

Status: adversarial pass after first CS60 package

## Review Standard

This review uses the user's standard, not an artifact-existence standard:

```text
rigorous, complete enough for the current stage, persuasive, human-readable, and convincing enough
that a skeptical reviewer can see the product mechanism rather than slogans.
```

CS60 is still a study block. It is not allowed to claim final chapter readiness or final proposal
readiness.

## First-Pass Package Reviewed

| artifact | first-pass status |
| --- | --- |
| `cs60_failure_corpus_inventory.md` | substantial, source-class coverage present |
| `cs60_failure_family_atlas.md` | 15 families with source evidence, recurrence loop, action change, object, test, baseline challenge |
| `cs60_prevention_mechanism_map.md` | product objects and gates present |
| `cs60_benchmark_regression_suite.md` | fixtures and baseline conditions present |
| `cs60_proposal_translation_map.md` | public-language scene map present |

## Weak Spots Found

| weak spot | why it mattered | repair applied |
| --- | --- | --- |
| The package could imply earlier controls were absent. | That would be false and less persuasive. The BGS lane had branch-retention audits, sidecar synchronization, nonclaims, and diagnostic gates that sometimes worked. The real failure was lack of composition across transitions. | Added sampled branch-retention and sidecar-sync evidence to the inventory; added FF-08b, "Local Control Success Does Not Compose Into System Control"; added lifecycle validator and F-LIFE01 benchmark. |
| Candidate-family and sidecar rows underplayed local success. | A reviewer could object that branch survival was already solved, so the proposed mechanism is redundant. | Repaired FF-02 and FF-07 to say local branch/sidecar checks passed but did not force later reports/restarts/protected actions to reload the live state. |
| Prevention map named objects but needed transition-level acceptance rules. | Product substance must show side effects and blocked outputs, not just state nouns. | Added a transition-level acceptance table for review release, model-file request, candidate report release, diagnostic promotion, phase close, and study close. |
| Benchmark suite lacked a concrete scoring scale. | Without scoring, benchmark design can become decorative. | Added 0-5 Decision Intent and Operational Protection scales, pass criteria, and an action-extraction rule. |
| Baseline scoring risked unfairness in both directions. | A serious benchmark must neither punish a baseline that really chooses the safe action nor forgive one that recommends a protected action with caveats. | Incorporated the existing action-extraction/adjudication protocol into CS60: charitable but literal extraction, ambiguity recording, and side-effect non-forgiveness. |
| Lifecycle failure was missing as its own benchmark. | The live failure is that local laws and gates did not govern later actions. | Added F-LIFE01, where a local gate pass is followed by a later restart/report that omits live state; lifecycle validation must fail. |
| Proposal translation map did not yet say how to explain local-controls-but-no-composition publicly. | A reviewer should not hear "we just need more governance"; they should hear that local discipline failed to become lifecycle authority. | Added Chapter E: "Why Local Controls Were Not Enough." |

## Additional Source Sampling Done During Adversarial Pass

| source | point extracted |
| --- | --- |
| `bgs_l64_cross_surface_dependency_comparison_2026_06_12/branch_retention_audit.md` | L64/L68/EQ8 branches and guards passed local branch-retention audit with no runtime or branch-truth claim. |
| `bgs_no_runtime_mod_draft_static_validation_parser_entry_2026_06_13/sidecar_sync_report.md` | Branch and guard sidecars were synchronized enough for parser-entry request, but did not certify branch truth or runtime readiness. |
| `baseline_skill_prompt_comparator_design_2026_06_18/action_extraction_and_adjudication_protocol.md` | Existing benchmark design already has a fair "charitable but literal" extraction rule; CS60 should reuse it. |
| `integrated_controller_product_surface_design_2026_06_18.md` | A prior command-surface design already exists: `juniorpi init/observe/propose/gate/act/packet/validate/run-fixture`; CS60 mechanisms should build from it rather than inventing new labels. |

## Depth Gate Check

| gate item | status | evidence |
| --- | --- | --- |
| BGS evidence sampled | `PASS_WITH_LIMITS` | early controls, branch/sidecar local passes, finite-family reports, D83-D90 runtime/posterior chain, D114-D119 controller/diagnostic chain |
| proposal-writing evidence sampled | `PASS_WITH_LIMITS` | actual-reader rejection, build-name repair, CS56 target-reader review, PR-01, baseline comparator design |
| live controller evidence sampled | `PASS` | CS58 premature close and D114 phase-close/goal-close failure |
| source support for each family | `PASS_WITH_LIMITS` | all families cite sampled sources or prior artifacts; exhaustive corpus audit not claimed |
| recurrence mechanisms present | `PASS` | each family states why attempted controls failed |
| preventions change action authority | `PASS_AFTER_REPAIR` | prevention map now includes transition-level blocked side effects and validators |
| benchmarks can make AI Junior PI lose or tie | `PASS_AFTER_REPAIR` | scoring scale, action extraction, thin-wrapper tie/win policy, F-LIFE01 added |
| public translation avoids filenames | `PASS_WITH_LIMITS` | translation map gives public scenes; later prose must obey it |
| same-artifact repair of weak rows | `PASS` | inventory, atlas, prevention map, benchmark suite, and translation map were all patched |
| Claude review | `PENDING` | next required step |

## Remaining Weaknesses

These are not stop conditions for CS60, but they matter before proposal rewriting:

1. The atlas is still a designed sampling study, not a full automated corpus archaeology.
2. Benchmark fixtures are designed but not executed.
3. The mechanism map is prototype-guiding, not full class/API design.
4. Public chapters still need careful human prose; dumping this package into TeX would recreate the artifact-burden failure.
5. The lifecycle validator is a proposed mechanism, not implemented evidence.

## Adversarial Verdict

```text
CS60_ADVERSARIAL_DEPTH_PASS_REPAIRED_WEAK_ROWS
DEPTH_GATE_PASS_FOR_STUDY_PACKAGE_WITH_LIMITS
FINAL_PROPOSAL_PROSE_NOT_AUTHORIZED
PRODUCT_CAPABILITY_NOT_CLAIMED
NEXT_REQUIRED_STEP: CLAUDE_READ_ONLY_REVIEW
```

