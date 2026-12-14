# BGS Whole-Paper Annotation And Hypothesis-Tree Controller

Date: 2026-06-09

Controller label:

```text
BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

## Purpose

Repair the PATH-C over-narrow next frontier. The live BGS reconstruction has a baseline spine, but
it does not yet have a whole-paper annotated BGS companion. A line-64-specific author-code/erratum
search is useful only as a child node inside a broader source-forensic pass.

This controller reinstalls the older BGS forensic tree discipline:

```text
baseline first
-> annotate the target paper as a whole paper
-> turn ambiguity into finite hypothesis nodes
-> expand the best current node
-> prune or keep branches by evidence
-> steer weird branches back to accepted literature and closest executable/common models
```

## Recovered Prior Controller Pattern

Prior local artifacts already established this pattern:

| prior artifact | recovered lesson |
| --- | --- |
| `docs/FullRealLifeCaseStudy/02_phase_plans/dynaremcp_bgs_forensic_reconstruction_procedure_2026-05-15.md` | no paper/code witness is ground truth; form literal-paper, derivation, YAML/code, standard-literature, implementation-shortcut, and paper-error/code-bug worlds |
| `docs/FullRealLifeCaseStudy/03_research_dossiers/alternative_world_tree/hypothesis_tree.md` | branch success is diagnostic; reject only the tested world/mapping |
| `docs/FullRealLifeCaseStudy/03_research_dossiers/banking_c71_c75_c76_c77/hypothesis_tree.md` | banking ambiguities such as C.75/C.77 should become worlds, not immediate corrections |
| `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_9.md` | runtime/OBC branches can be useful diagnostics while still failing closed as model claims |

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | How should a junior PI continue BGS reconstruction when the paper is ambiguous and the paper/code witnesses disagree? |
| baseline/comparator | accepted historical predecessor spine: SW2007/Pfeifer macro witness plus GK2011/GK2013 bank/QE graft, with BGS YAML as static target witness only |
| primary criterion | produce a whole-paper BGS annotation and a hypothesis-node registry that converts paper/code ambiguities into ranked, testable branches |
| veto diagnostics | start with a one-off line-64 erratum hunt; edit YAML; create `.mod`; run pydsge/Dynare; claim corrected BGS; treat a paper/YAML match as proof; ignore GK/SW/common-literature anchors |
| explanatory diagnostics | line-64 two-branch quarantine, line-68 source/code branch, liquidity `cbl` scaling flag, OBC/method boundary, old hypothesis-tree and branch-scorecard evidence |
| not concluded | no singleton BGS model, no corrected BGS equation, no executable BGS `.mod`, no empirical replication, no thesis/final-PDF progress |
| artifact preserving result | this controller plus future `bgs_whole_paper_annotated_companion_2026_06_09.md` and `bgs_hypothesis_node_registry_2026_06_09.md` |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | repaired: the next frontier starts from the accepted SW/GK predecessor spine, not BGS YAML or a local candidate branch |
| proxy metric | repaired: number of nodes, annotations, or files cannot certify model readiness |
| missing stop condition | explicit: stop only for permission/runtime/model-authoring boundaries or when no safe forensic action remains |
| unfair comparison | repaired: every ambiguity must include a standard-literature or predecessor-world comparator when one exists |
| hidden assumptions | explicit: hidden timing, sign, normalization, scaling, and method assumptions become node fields |
| stale context | repaired: PATH-A/PATH-B line-64 findings are kept, but demoted to a child node inside whole-paper annotation |
| artifact mismatch | repaired: output is annotation and hypothesis tree, not candidate authoring or runtime |

Audit verdict:

```text
PLAN_REPAIRED_AFTER_DEMOTING_PATH_C_TO_CHILD_NODE
```

## Required Output Package

Create or update:

```text
bgs_whole_paper_annotated_companion_2026_06_09.md
bgs_hypothesis_node_registry_2026_06_09.md
bgs_typo_ambiguity_branch_ledger_2026_06_09.md
bgs_annotation_to_node_crosswalk_2026_06_09.md
```

These are not thesis prose, not a model file, and not runtime evidence.

## Prior Artifact Integration Ledger

Before the companion is written, consume useful prior artifacts by role. Do not merge them into a
single undifferentiated evidence pile.

| artifact | role_class | what it can support | what it cannot support | next work item changed |
| --- | --- | --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md` | scientific reading scaffold | section/equation coverage seed for BGS whole-paper annotation | sufficient whole-paper annotation or BGS correctness | prefill annotation blocks and missing-section checklist |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/project_extension_map.md` | source-layer map | distinguish GK foundation, SW macro backbone, BGS extension, OBC/method, and empirical/no-run layers | executable validation or posterior/empirical support | annotation predecessor-anchor and layer columns |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md` | current state ledger | accepted non-claims, predecessor spine, line-64/line-68/`cbl`/OBC status | final model verdict | companion front matter and node seed statuses |
| `docs/AIpostdoc/reset_memos/junior_pi_autonomy_microstep_failure_memo_2026_06_08.md` | controller behavior evidence | bundled execution rule and invalid micro-step stop diagnosis | scientific BGS evidence | execution block shape after annotation starts |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md` | Workbench restart/audit witness | wrong restart blocker: do not resume from pydsge/runtime debugging | pydsge runtime readiness or BGS correctness | non-claims and forbidden-action block in annotation package |
| `docs/FullRealLifeCaseStudy/02_phase_plans/dynaremcp_bgs_forensic_reconstruction_procedure_2026-05-15.md` | branch machinery | competing-world schema, witness discipline, automatic safe-action queue | source truth or model result | hypothesis-node schema and expansion policy |
| `docs/FullRealLifeCaseStudy/03_research_dossiers/*/hypothesis_tree.md` | branch machinery / negative control | examples of ambiguity-to-world decomposition and pruning discipline | direct import of old world ranking as current truth | seed node fields and rejected-world warning rows |
| `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_9.md` and old branch `.mod` reports | negative control / diagnostic history | prevent OBC/runtime and candidate-branch overclaims | closest baseline, executable BGS `.mod`, or corrected model | OBC/ZLB and model-file non-claim rows |

Misuse failures:

```text
controller_artifact_promoted_to_scientific_evidence
old_candidate_branch_promoted_to_baseline_truth
negative_control_misused_as_positive_evidence
workbench_restart_boundary_ignored
whole_paper_annotation_prefilled_but_not_completed
```

Prefill boundary:

```text
Prior artifacts may prefill annotation rows, node seeds, source anchors, and non-claim warnings.
They do not complete the whole-paper annotation or certify source grounding until the companion
itself covers the paper sections, marks missing coverage, links ambiguous rows to nodes, and carries
the non-claims in the live artifact.
```

## Whole-Paper Annotation Contract

The annotated companion should cover the whole BGS paper at source-forensic level:

| annotation block | required content |
| --- | --- |
| front matter and claims | headline QE/disinflation claim, empirical scope, method claims, non-claims |
| model overview | BGS statement that the model combines SW2007 and GK-style financial accelerator/QE mechanisms |
| household block | C.1-C.6, timing, direct holdings, household SDF/Euler objects |
| firm and SW macro block | production, capital, investment, utilization, price/wage frictions, measurement block |
| bank/QE/liquidity block | C.22-C.38, C.69-C.77, liquidity `cbl`, line 64, line 68 |
| policy/OBC block | C.39-C.43, notional rate, ZLB/OBC operator, QE policy processes |
| linearized equilibrium | C.52-C.96 with equation-family roles and YAML/code witness status |
| empirical/method layer | observables, data, EnKF/MCMC/OBC method claims, no-run boundaries |
| appendices and extensions | Appendix I endogenous QE and any inspected extension material |
| ambiguity map | every typo, missing primitive, timing conflict, scaling question, and paper/code mismatch encountered |

Each annotation row should record:

```text
source location
plain-language role
baseline/predecessor anchor
YAML/code witness if relevant
status: source-certified / code-faithful / derivation-plausible / standard-literature-plausible /
        implementation-shortcut / unresolved / rejected-for-this-world
linked hypothesis_node_id when ambiguous
next safe forensic action
```

## Hypothesis Node Schema

When BGS is ambiguous, create a node instead of choosing by intuition.

Each node must record:

```text
node_id
parent_node_id
paper location and equation
triggering ambiguity
baseline/predecessor anchors
candidate worlds
source/code witnesses
assumptions and timing/normalization/scaling conventions
tests already run
tests still allowed
literature steer-back target
expansion score
status
next safe action
```

Allowed candidate worlds:

```text
literal_paper_world
derivation_from_primitives_world
yaml_code_witness_world
standard_literature_analogue_world
implementation_shortcut_or_source_generation_world
paper_error_or_code_bug_candidate_world_after_alternatives_fail
```

## Expansion And Pruning Policy

Rank nodes by:

| criterion | meaning |
| --- | --- |
| baseline closeness | how directly the node maps to GK2013, SW2007, GK2011, GI/OccBin, Boehl, or other accepted sources |
| mechanism centrality | whether the node affects the candidate BGS model spine |
| branch discriminability | whether an allowed source/algebra/timing/dimensional/code-witness check can distinguish worlds |
| downstream value | whether the result would change candidate authoring, annotation, or runtime readiness |
| cost and permission safety | prefer local no-run source/algebra checks before network, runtime, installs, or model authoring |
| weirdness penalty | branches far from common accepted literature need stronger evidence before expansion or promotion |

Expansion rule:

```text
expand the highest-value safe node; if multiple safe actions share evidence, queue them instead of
asking the PI to choose.
```

Pruning rule:

```text
reject only the tested world/mapping, not the whole paper or code, unless all reasonable worlds fail.
```

Promotion rule:

```text
a branch can become dominant only after source evidence, predecessor/literature consistency, and
allowed tests support it. Dominant does not mean corrected, executable, or empirically validated.
```

Steer-back rule:

```text
if a branch looks weird, first compare it to accepted predecessor literature and closest known
executable/common models before treating it as a BGS novelty or author error.
```

## Immediate Seed Nodes

| node_id | trigger | candidate worlds | baseline/literature steer-back | initial status |
| --- | --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | C.75 printed positive lagged `rd(-1)` conflicts with YAML/Euler negative `rd(-1)` | literal-paper positive-sign; YAML/code negative-sign; household-Euler derivation; source-generation/typo candidate | GK banker SDF timing, household Euler/SDF identity, BGS C.24/C.34/C.37 | `active_child_node_not_next_main_frontier` |
| `BGS-NODE-L68-C77-ASSET-BASE` | C.77 bank-held `kb,bb` differs from YAML total `k,b` | source bank-held; YAML aggregate-alias; implementation shortcut; paper/code mismatch | GK bank-held asset base and market clearing with household/central-bank holdings | `active_node_source_favored_comparator_retained` |
| `BGS-NODE-CBL-SCALING` | liquidity `cbl` is source-static plannable but executable scaling is unclear | GDP-scaled process; level process; parser/observable scaling; implementation convention | BGS C.27/C.41/C.76/C.81 and GK/GK2011 credit policy lineage | `source_static_pass_executable_flag` |
| `BGS-NODE-OBC-ZLB` | OBC/ZLB method semantics are static witnesses only | literal max; pydsge/OBC method; OccBin comparator; complementarity placeholder | GI2015 OccBin, Boehl-Strobel 2020, Boehl 2021 | `method_runtime_deferred` |
| `BGS-NODE-SW-MACRO-BLOCK` | SW-style macro block must remain predecessor-grounded | SW source-faithful; Pfeifer code witness; BGS macro static witness | SW2007/Pfeifer `.mod`; CEE/SW common NK macro | `predecessor_grounded_active_annotation_block` |

## Immediate Corrected Next Frontier

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

Execution order:

```text
1. Build the whole-paper annotated companion skeleton from BGS paper sections and Appendix C/I.
2. Seed the hypothesis-node registry from known ambiguities, including line 64, line 68, cbl, OBC,
   SW macro block, observables, and empirical method boundaries.
3. Link each ambiguous annotation row to a node.
4. Score nodes using the expansion policy.
5. Expand the highest-value safe node only after the annotation map exists.
```

PATH-C status after this correction:

```text
PATH_C_AUTHOR_CODE_SOURCE_ERRATUM_INSPECTION_FOR_LINE64_DEMOTED_TO_CHILD_NODE
```

It may run only as part of `BGS-NODE-L64-C75-SIGN` after the whole-paper annotation and node
registry make clear that line 64 is the current best node to expand.

## PI-Facing Workbench Restart Boundary

Pilot added: 2026-06-10

PI decision this controller preserves:

```text
Approve the next BGS reconstruction action as whole-paper annotation plus hypothesis-node
registry, with line 64 demoted to a child node, or block this controller if that restart boundary is
not visible from this artifact alone.
```

Allowed restart, if a future PI or agent resumes from this controller:

```text
NEXT_ACTION_BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

Allowed restart means only the following source-forensic writing/annotation work:

```text
create_or_update bgs_whole_paper_annotated_companion_2026_06_09.md
create_or_update bgs_hypothesis_node_registry_2026_06_09.md
create_or_update bgs_typo_ambiguity_branch_ledger_2026_06_09.md
create_or_update bgs_annotation_to_node_crosswalk_2026_06_09.md
```

Forbidden restarts from this artifact:

```text
line64_only_erratum_hunt_as_top_level_frontier
candidate_model_authoring
clean_mod_file_creation
yaml_editing
pydsge_installation
pydsge_runtime_ladder
dynare_runtime_debugging
obc_validation
likelihood_validation
posterior_validation
empirical_replication
bgs_correctness_claim
thesis_progress_claim
snapshot_finality_claim
product_capability_claim
implementation_readiness_claim
funding_panel_readiness_claim
```

Same-artifact repair rule:

```text
If this controller is later found ambiguous, repair this PI-facing restart boundary in this
controller before creating sidecars, runtime tasks, candidate models, thesis text, proposal claims,
or broader governance artifacts.
```

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
