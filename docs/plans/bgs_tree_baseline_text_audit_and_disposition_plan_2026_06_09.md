# BGS Tree Baseline-Text Audit And Disposition Plan

Date: 2026-06-09

Status:

```text
PLAN_ACCEPTED_FOR_CODEX_PRIMARY_PASS_WITH_CLAUDE_REVIEW
```

## Objective

Audit the provisional BGS hypothesis-node registry against baseline text and assign a disposition to
each seed. The goal is not to add more rows to the tree. The goal is to decide which seeds are real
unresolved hypothesis nodes and which should be demoted, split, merged, or removed before any child
node is expanded.

## Evidence Contract

| field | value |
| --- | --- |
| question | Which provisional BGS node seeds survive as real hypothesis nodes after inspection of BGS source text, predecessor baseline artifacts, and YAML/code witnesses? |
| baseline/comparator | SW2007/Pfeifer macro backbone plus GK2011/GK2013 bank/QE graft; BGS paper is target source; local BGS YAML is an audit witness only |
| primary criterion | one disposition per current node seed, with source/predecessor/YAML evidence and a downstream action |
| veto diagnostics | treating broad baseline blocks as ambiguity nodes; treating method/runtime boundaries as model hypotheses; expanding line 64 before full tree disposition; creating `.mod`, editing YAML, running pydsge/Dynare, or claiming BGS correctness |
| explanatory diagnostics | line-64 PDF-layout pass, line-68 static diagnostic, liquidity `cbl` source-static note, direct-holdings mini-derivation, SW `.mod` study copy, GK bank/QE graft package |
| not concluded | no singleton BGS model, no corrected BGS equation, no executable `.mod`, no runtime validation, no empirical replication, no thesis/final-PDF progress |
| artifact preserving result | `bgs_tree_baseline_text_audit_and_disposition_2026_06_09.md` plus patched registry/crosswalk/ledger/README/execution record |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | repaired: the pass starts from SW/GK/BGS source anchors, not old node names or YAML convenience |
| proxy metric | repaired: node count is not success; demotion/removal is a valid outcome |
| missing stop condition | explicit: stop only after all current seeds receive a disposition and the next authorized node is named or blocked |
| unfair comparison | repaired: author/YAML witness, paper text, and predecessor literature are typed by role before ranking |
| hidden assumptions | explicit: each disposition must state whether the seed is a real ambiguity, solved baseline block, method boundary, measurement boundary, or deferred extension |
| stale context | repaired: the previous `NODE_BASELINE_TEXT_GROUNDING_PASS` is superseded by disposition-first audit because the user identified that the seeds themselves may be wrong |
| artifact mismatch | repaired: output changes registry status and downstream action; it is not a new candidate model or PDF |

Audit verdict:

```text
PASS_TO_EXECUTE_TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS
```

## Allowed Dispositions

```text
KEEP_AS_HYPOTHESIS_NODE
EXPAND_AS_NEXT_NODE
MERGE_WITH_PARENT
SPLIT_INTO_SMALLER_NODES
DEMOTE_TO_BASELINE_BLOCK
DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD
DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG
REMOVE_AS_NOT_REAL_AMBIGUITY
DEFER_AS_EXTENSION_NODE
```

## Execution Steps

1. Create the disposition audit artifact with one row per current node seed.
2. Patch `bgs_hypothesis_node_registry_2026_06_09.md` so live statuses reflect dispositions.
3. Patch `bgs_annotation_to_node_crosswalk_2026_06_09.md` so annotation rows no longer imply broad
   demoted blocks are active hypothesis nodes.
4. Patch `bgs_typo_ambiguity_branch_ledger_2026_06_09.md` so ambiguity issues and boundary guards
   are separated.
5. Patch `README.md` and the execution record so the next frontier is disposition-driven.
6. Run targeted textual checks and the existing AI-Postdoc workbench slice tests.
7. Ask Claude for a read-only hostile review of the disposition package; reconcile valid objections.

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_SINGLETON_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS
NO_PRODUCT_CAPABILITY_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
