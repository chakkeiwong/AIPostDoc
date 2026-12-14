# TOOL-DEEP-04 Packet: Priority And Dependency Ladder

Date: 2026-05-19
Operation id: `OP-102`
Primary node: `TOOL-DESIGN-DEEP-01`
Selected node: `CH-TOOL-PRIORITY-DEPENDENCY-LADDER-01`
Target chapter: Tool-design lessons
Target class: `postdoc_substance`

## Operation Summary

This operation ranks tool requirements by chapter unlock, `.mod` promotion unlock, likelihood
overclaim control, and implementation cost. It is a planning artifact for future MCP work, not an
implementation claim.

## Priority Ladder

| Priority | Requirement | Why first | Unlocks |
| ---: | --- | --- | --- |
| 1 | `TOOL-DYNARE-VALUE-TRACE-EMITTER-01` | source-calibrated `.mod` work cannot proceed honestly without emitted value traces | Dynare portfolio, steady-vector candidate, source calibration badges |
| 2 | `TOOL-STEADY-VECTOR-EMITTER-01` | residual, determinacy, and steady badges require an admitted vector | Dynare promotion, no-mod/candidate decision |
| 3 | `TOOL-OBS-MATRIX-CONTRACT-01` plus `TOOL-HELPER-EXPANSION-RESOLVER-01` | data likelihood claims require solved-state row mapping | data chapter, likelihood readiness gate |
| 4 | `TOOL-TYPED-OBC-INSPECTOR-01` plus OBC gap/counterexample tools | OBC runtime claims are central to QE mechanism and `.mod` promotion | OBC chapter, OBC badge |
| 5 | `TOOL-EQUATION-ASSUMPTION-REWRITE-03` | primitive derivations repeatedly require controlled assumption rewrites | household/real/banking proof packets |
| 6 | `TOOL-DATA-PROVENANCE-PARITY-01` | production data claims require raw/vintage trace | data production readiness |
| 7 | `TOOL-MATHDEV-SYMBOL-SANITIZER-01` | prevents backend-name artifacts from polluting proof status | proof robustness |

## Dependency Logic

```text
source value trace -> steady vector -> residual/determinacy badges
observation matrix + helper expansion -> covariance promotion -> likelihood readiness
typed OBC inspector -> OBC runtime badge -> QE policy branch promotion
equation rewrite/symbol sanitation -> proof packet reliability -> chapter acceptance
raw parity -> production data claim -> likelihood reference target
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| all tool requirements are equally urgent | `rejected` |
| source trace/steady vector are top `.mod` unlocks | `admitted` |
| observation/helper and OBC tools are independent promotion families | `admitted` |
| priority ladder is implementation evidence | `rejected` |

## Chapter Readiness Delta

Tool-design readiness improves to:

```text
tool_priority_dependency_ladder_materialized
```

The report can now recommend a concrete implementation order instead of saying "build more tools."
