# TOOL-DEEP-01 Packet: MCP Acceptance-Test Synthesis

Date: 2026-05-19
Primary node: `TOOL-DESIGN-DEEP-01`
Target class: `tool_design_harvesting_operation`

## Operation Summary

This operation consolidates tool requirements harvested by the deep research operations into an
acceptance-test backlog. It is not source-code implementation. It is a tool-design research output:
each requirement is tied to a BGS failure and a concrete test.

## Acceptance-Test Backlog

| Tool capability | Motivating failure | Acceptance test |
| --- | --- | --- |
| rational expression side-condition prover | habit and investment rational identities could not be certified with denominator assumptions | certify habit-fraction and investment-grouping identities with denominator side-condition ledger |
| equality-assumption rewriter | source formula assumptions were not applied in SDF, portfolio, and parameter-alias checks | prove `OM*xhat+OM*rd=0` under `xhat=-rd` and portfolio residuals under the stated FOC equality |
| YAML parafunc materializer | `iter07-b` placeholder parameters masqueraded as possible source calibration | produce full formula/value/assignment/relative-error table and fail source-calibration badge |
| diagnostic `.mod` candidate planner | new branch creation can become local-completion theater | emit either a candidate plan with badge goals or a no-mod certificate with missing prerequisites |
| measurement contract builder | shock covariance was at risk of being treated as measurement covariance | reject likelihood readiness without observation matrix, measurement-error policy, and state order |
| script-to-measurement extractor | final CSV columns lacked reader-facing transformation semantics | extract variable, source lines, transformation class, units, YAML status, and raw-parity status |
| raw-source parity harness | final CSV observation could be overpromoted to raw reproduction | reject raw parity when raw files/vintages/runtime manifest are absent |
| typed OBC runtime inspector | `r=rn`, product-zero, and max fixtures were easy to conflate | identify constrained variable, shadow rate, bound, downstream gap users, regimes, inequalities |
| complementarity counterexample checker | product-zero residual success can pass wrong branches | generate branch roots and reject promotion without inequality set |
| chapter gate validator | local proof packets can be mistaken for full chapters | require model background, notation, assumptions, derivations, propositions, citations, competing/rejected worlds, implementation implications |

## Process Lesson

The tool-design value of this BGS run is not only "we need more tools." It is that every tool need
now has:

```text
motivating failure,
artifact path,
owner MCP,
schema/API need,
acceptance test.
```

This is the right handoff format for turning postdoc research failures into engineering work.

## Readiness Delta

Tool-design readiness improves from:

```text
executable_tool_requirement_frontier
```

to:

```text
acceptance_test_backlog_ready_for_MCP_subplans
```

No source-code implementation is claimed.
