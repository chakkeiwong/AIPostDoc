# BGS Annotation-To-Node Crosswalk

Date: 2026-06-09

Purpose:

```text
link whole-paper annotation rows to hypothesis nodes so ambiguity expansion is finite and auditable
```

## Historical Correction After Baseline-Text Audit

This crosswalk links annotation rows to provisional node seeds. It does not certify that the nodes
are correct or ready for expansion. The node registry has been downgraded to:

```text
PROVISIONAL_NODE_SEEDS_PENDING_BASELINE_TEXT_GROUNDING
```

The next action is:

```text
NODE_BASELINE_TEXT_GROUNDING_PASS
```

At that moment, the former line-64 selection was suspended until each live node had baseline text:
BGS source excerpt/equation, predecessor equation/text, code/YAML witness where relevant, and an
explanation of why the ambiguity follows from those texts. The stronger disposition audit below now
supersedes that instruction.

## Disposition Audit Update

The baseline-text grounding pass has been superseded by:

```text
TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS_REPAIRED_AFTER_CLAUDE_REJECT_R1
NO_CLAUDE_ACCEPT_CLAIM
```

Audit artifact:

```text
bgs_tree_baseline_text_audit_and_disposition_2026_06_09.md
```

Crosswalk interpretation after disposition:

```text
annotation rows may link to active hypothesis nodes, baseline substrate, method/no-run guards,
measurement/executable-convention flags, or deferred extensions
```

Only these remain active model-ambiguity nodes:

```text
BGS-NODE-L64-C75-SIGN
BGS-NODE-L68-C77-ASSET-BASE
BGS-NODE-EQ8-CAPITAL-LAW
```

Demoted links should not be treated as expansion targets.

## Crosswalk

| annotation_id | source block | primary node links | ambiguity status | expansion consequence |
| --- | --- | --- | --- | --- |
| `ANN-BGS-001` | model composition | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-OBC-ZLB` | layer separation | prevents BGS YAML or method code becoming conceptual baseline |
| `ANN-BGS-002` | headline claim / empirical scope | `BGS-NODE-EMPIRICAL-METHOD-LAYER` | paper claim only | no empirical or posterior claim |
| `ANN-BGS-003` | household utility/budget/direct holdings | `BGS-NODE-HH-DIRECT-HOLDINGS`; `BGS-NODE-HOUSEHOLD-HABIT-MRS` | source-led static pass with bridge needs | no current blocker except notation/bridge if candidate row depends on it |
| `ANN-BGS-004` | household Euler/no-arbitrage | `BGS-NODE-HOUSEHOLD-HABIT-MRS`; `BGS-NODE-L64-C75-SIGN` | derivation evidence but not source override | supports line-64 derivation branch without resolving it |
| `ANN-BGS-005` | production/capital/utilization | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-EQ8-CAPITAL-LAW` | predecessor-grounded | carries SW capital-law warning |
| `ANN-BGS-006` | price/wage primitives | `BGS-NODE-SW-MACRO-BLOCK` | predecessor-grounded | no child node unless coefficient derivation becomes binding |
| `ANN-BGS-007` | bank balance sheet/value/old net worth | `BGS-NODE-L64-C75-SIGN`; `BGS-NODE-CBL-SCALING` | timing/liquidity evidence | line-64 and `cbl` nodes use C.24/C.22 anchors |
| `ANN-BGS-008` | new/aggregate net worth | `BGS-NODE-L68-C77-ASSET-BASE` | paper/code mismatch | source-favored branch plus YAML comparator |
| `ANN-BGS-009` | IC/FOCs/liquidity support | `BGS-NODE-CBL-SCALING` | source-static pass with executable flag | no current source-static blocker |
| `ANN-BGS-010` | SDF/shadow values | `BGS-NODE-L64-C75-SIGN` | active sign conflict | live next source-grounded branch after disposition audit |
| `ANN-BGS-011` | Taylor/ZLB | `BGS-NODE-OBC-ZLB` | method boundary | no runtime |
| `ANN-BGS-012` | liquidity/QE processes | `BGS-NODE-CBL-SCALING`; `BGS-NODE-QE-SCALING-OBSERVABLES` | source-static measurement flag | no empirical/parser scaling claim |
| `ANN-BGS-013` | fiscal/resource/market clearing | `BGS-NODE-HH-DIRECT-HOLDINGS`; `BGS-NODE-QE-SCALING-OBSERVABLES` | source-static plannable | keeps holder-specific stocks distinct |
| `ANN-BGS-014` | C.52-C.57 household linearized | `BGS-NODE-HOUSEHOLD-HABIT-MRS`; `BGS-NODE-HH-DIRECT-HOLDINGS` | notation risk | low-priority derivation node |
| `ANN-BGS-015` | C.58-C.66 macro linearized | `BGS-NODE-EQ8-CAPITAL-LAW`; `BGS-NODE-SW-MACRO-BLOCK` | SW source/code branch | keep branch flag |
| `ANN-BGS-016` | C.67-C.68 Phillips curves | `BGS-NODE-SW-MACRO-BLOCK` | source-compressed predecessor row | no child expansion now |
| `ANN-BGS-017` | C.69-C.71 bank FOCs | `BGS-NODE-CBL-SCALING` | source-static `cbl` flag | no runtime |
| `ANN-BGS-018` | C.72-C.75 shadow values/SDF | `BGS-NODE-L64-C75-SIGN` | active sign conflict | live next source-grounded branch after disposition audit |
| `ANN-BGS-019` | C.76-C.77 bank net worth | `BGS-NODE-L68-C77-ASSET-BASE`; `BGS-NODE-CBL-SCALING` | line68 and cbl flags | branch preservation |
| `ANN-BGS-020` | C.78-C.85 fiscal/policy/QE | `BGS-NODE-OBC-ZLB`; `BGS-NODE-QE-SCALING-OBSERVABLES` | method and measurement flags | no runtime or empirical claim |
| `ANN-BGS-021` | C.86-C.96 shocks | `BGS-NODE-EMPIRICAL-METHOD-LAYER`; `BGS-NODE-QE-SCALING-OBSERVABLES` | static shock map only | no posterior/shock-decomposition claim |
| `ANN-BGS-022` | delegated additional equations/YAML | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-EMPIRICAL-METHOD-LAYER` | code witness not source oracle | node-specific code inspection only |
| `ANN-BGS-023` | Appendix I endogenous QE | `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I`; `BGS-NODE-OBC-ZLB` | extension deferred | not current benchmark spine |
| `ANN-BGS-024` | method/data/estimation | `BGS-NODE-EMPIRICAL-METHOD-LAYER` | hard no-run boundary | forbidden restart from pydsge/runtime |

## Node Coverage Summary

| node_or_role_id | annotation rows | disposition-aware coverage verdict |
| --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `ANN-BGS-004`, `ANN-BGS-007`, `ANN-BGS-010`, `ANN-BGS-018` | `EXPAND_AS_NEXT_NODE`: enough source/predecessor/YAML evidence for bounded branch package |
| `BGS-NODE-L68-C77-ASSET-BASE` | `ANN-BGS-008`, `ANN-BGS-019` | `KEEP_AS_HYPOTHESIS_NODE`: localized source/YAML asset-base branch |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `ANN-BGS-005`, `ANN-BGS-015` | `KEEP_AS_HYPOTHESIS_NODE`: dormant SW/Pfeifer source/code branch |
| `BASELINE_SW_MACRO_SUBSTRATE` | `ANN-BGS-001`, `ANN-BGS-005`, `ANN-BGS-006`, `ANN-BGS-015`, `ANN-BGS-016`, `ANN-BGS-022` | `DEMOTE_TO_BASELINE_BLOCK`: predecessor substrate, not expansion target |
| `BASELINE_DIRECT_HOLDINGS_AND_MARKET_CLEARING_BLOCK` | `ANN-BGS-003`, `ANN-BGS-013`, `ANN-BGS-014` | `DEMOTE_TO_BASELINE_BLOCK`: source-static solved block and line-68 support |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | `ANN-BGS-007`, `ANN-BGS-009`, `ANN-BGS-012`, `ANN-BGS-017`, `ANN-BGS-019` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG`: source-static pass, runtime/parser scaling deferred |
| `OBC_ZLB_NO_RUN_GUARD` | `ANN-BGS-001`, `ANN-BGS-011`, `ANN-BGS-020`, `ANN-BGS-023` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD`: method boundary, not model branch |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | `ANN-BGS-012`, `ANN-BGS-013`, `ANN-BGS-020`, `ANN-BGS-021` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG`: measurement/data convention deferred |
| `EMPIRICAL_METHOD_NO_RUN_GUARD` | `ANN-BGS-002`, `ANN-BGS-021`, `ANN-BGS-022`, `ANN-BGS-024` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD`: hard no-run boundary covered |
| `DEFERRED_ENDOGENOUS_QE_EXTENSION_NODE` | `ANN-BGS-023` | `DEFER_AS_EXTENSION_NODE`: outside current benchmark spine |

## Selected Next Frontier After Disposition

```text
NEXT_ACTION: EXPAND_BGS_NODE_L64_C75_SIGN_SOURCE_GROUNDED_BRANCH_PACKAGE
DISPOSITION_GATE: TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS_REPAIRED_AFTER_CLAUDE_REJECT_R1
```

Line 64 is now authorized as the next no-run source-grounded branch package because the whole tree
has been disposition-audited. This does not authorize `.mod`, YAML edit, pydsge, Dynare, empirical,
or thesis/final-PDF work.

## Non-Claims

```text
NO_ANNOTATION_COMPLETION_AS_MODEL_COMPLETION
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
