# TOOL-DEEP-05 Packet: Acceptance-Test Matrix V2

Date: 2026-05-19
Operation id: `OP-103`
Primary node: `TOOL-DESIGN-DEEP-01`
Selected node: `CH-TOOL-ACCEPTANCE-TEST-MATRIX-V2-01`
Target chapter: Tool-design lessons
Target class: `postdoc_substance`

## Operation Summary

This operation consolidates the updated requirements into an acceptance-test matrix with owner,
input artifacts, expected output, and veto condition. It improves the earlier acceptance-test
synthesis by using the deeper Stopguard150 artifacts.

## Acceptance-Test Matrix

| Requirement | Owner | Input artifacts | Expected output | Veto condition |
| --- | --- | --- | --- | --- |
| source value trace emitter | `DynareMCP` | BGS YAML, iter07-b `.mod`, required symbols | source/branch value trace rows with dependency chains | any downstream object lacks source dependency |
| steady-vector emitter | `DynareMCP` | source trace, variable role classes, regime assumptions | steady-vector candidate with role/status rows | any variable has hidden zero convention |
| observation matrix contract builder | `DynareMCP`/state-space MCP | YAML observables, solved-state manifest | observation rows with constants, state/helper loadings | any observable cannot map to solved-state columns |
| helper expansion resolver | `DynareMCP`/state-space MCP | YAML helper definitions, solved-state manifest | current/lag/lead helper dependency rows | unresolved lead/lag helper promoted silently |
| typed OBC inspector | `DynareMCP`/`MathDevMCP` | YAML OBC source, OBC fixtures | constrained variable, shadow rate, inequalities, gap users | `OBC_runtime=pass` without runtime/typed regime evidence |
| complementarity counterexample checker | `MathDevMCP`/`DynareMCP` | product-zero equation, inequality set | wrong-branch certificates | product-zero residual pass promoted without inequalities |
| covariance promotion gate | state-space MCP | covariance candidate, state-order badges, raw parity status | covariance badge table | likelihood readiness while state/raw/reference badges block |
| raw-source parity checker | `ResearchAssistant`/data MCP | MATLAB script, raw manifest, final CSV | transform trace and parity status | any raw source lacks hash/vintage/transform trace |
| equation-assumption rewriter | `MathDevMCP` | equation assumptions, solve target, side conditions | rewrite proof trace or exact missing context | backend failure misclassified as math failure |
| symbol sanitizer | `MathDevMCP` | display symbols and proof obligation | alpha-renamed proof trace with display restoration | reserved symbol causes backend exception |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| acceptance tests can be described only prose-wise | `rejected` |
| each major tool need has owner/input/output/veto fields | `admitted` |
| acceptance matrix proves implementation exists | `rejected` |

## Chapter Readiness Delta

Tool-design readiness improves to:

```text
acceptance_test_matrix_v2_with_owner_inputs_outputs_vetoes
```

This is the right handoff object for future MCP implementation work.
