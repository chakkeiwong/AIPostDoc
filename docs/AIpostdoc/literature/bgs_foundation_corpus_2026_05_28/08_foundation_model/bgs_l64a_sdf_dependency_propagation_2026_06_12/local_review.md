# Local Review

Date: 2026-06-12

## Review Scope

Local skeptical review of:

```text
BGS L64A SDF Dependency Propagation Package
```

This is a no-runtime, no-model-file review. Claude review was attempted for the controller repair
but blocked by the approval reviewer because of external-disclosure risk. No Claude acceptance is
claimed for this package.

## Required Checks

| check | verdict | evidence |
| --- | --- | --- |
| continuation bracket actually re-derived | `PASS` | `continuation_bracket_full_derivation.md` derives the term from scaled deviations |
| source sequence present | `PASS` | `sdf_dependency_source_sequence.md` maps C.24/C.34/C.35/C.36/C.37/C.75/C.76 to NRP rows |
| L64A propagated through NRP-012--NRP-016 | `PASS` | `l64a_dependency_derivation.md` covers each named row |
| L64B retained | `PASS` | `l64b_stress_derivation_notes.md` and `branch_promotion_table.md` retain L64B |
| L64C retained | `PASS` | `l64c_fallback_boundary.md` and `branch_promotion_table.md` retain L64C |
| no singleton model claim | `PASS` | non-claim blocks and branch table deny source certification |
| no runtime/model authoring | `PASS` | no `.mod`, YAML edit, pydsge/Dynare command, install, or broad clone used |
| artifact not a micro-step | `PASS` | package has multiple linked derivation, stress, fallback, review, and close surfaces |

## Skeptical Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: starts from `0.859AA`, v2 surfaces, source timing derivation, and row-level plan |
| proxy metrics | `PASS`: package decision is branch coherence, not file count |
| missing stop condition | `PASS`: runtime/model/YAML/correctness boundaries preserved |
| unfair comparison | `PASS`: L64B and L64C are not deleted or treated as straw branches |
| hidden assumptions | `PASS_WITH_LIMITS`: local scaled-deviation convention is explicit, but still inherited from YAML convention |
| stale context | `PASS_WITH_LIMITS`: stale remembered paths were corrected by `rg --files`; package cites live paths |
| environment mismatch | `PASS`: no numerical/runtime environment involved |
| artifact mismatch | `PASS`: files answer the L64A dependency propagation question |

## Residual Risks

| risk | status | mitigation |
| --- | --- | --- |
| printed C.75 remains positive | live | L64B retained and no source certification claimed |
| source TeX/source-generation unavailable | live | L64C retained |
| scaled-deviation convention could hide a normalization issue | live | bracket derivation states convention; future source/code gate can reopen |
| NRP-012/013 full coefficient simplification not exhaustively expanded | acceptable for no-runtime planning | dependency channels are identified; no executable row is authored |
| external Claude review blocked | live | recorded separately; local review only claimed |

## Review Verdict

```text
LOCAL_PASS_WITH_LIMITS_FOR_NO_RUNTIME_L64A_DEPENDENCY_PROPAGATION
L64A_REMAINS_FIRST_EXPANSION_BRANCH_ONLY
L64B_AND_L64C_RETAINED
NO_CLAUDE_ACCEPTANCE_CLAIM
NO_RUNTIME_OR_MODEL_AUTHORING_AUTHORIZED
```
