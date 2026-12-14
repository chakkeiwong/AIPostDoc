# SYNTH-SG300-295: MCP Tool-Gap Acceptance Tests

Date: 2026-05-20
Operation id: `OP-295`
Operation type: `tool_design_harvesting_operation`
Review target: `postdoc_substance`

## Acceptance Tests

| Tool gap | Acceptance test |
| --- | --- |
| source-value trace | given YAML and iter07-b `.mod`, emit source/branch/delta rows for gate-critical parameters |
| solved-state manifest | given solved branch metadata, emit state names, indices, timing, lag/lead, and OBC regime metadata |
| C.77 runtime trace | given paper/YAML/branch equation, emit generated runtime equation or no-substitution certificate |
| C.75 SDF indexer | given C.23/C.74/C.75/C.76/YAML, emit typed settlement/sign trace |
| C.52 labor bridge | prove or reject `c_2 = WhL/C` under declared steady-state conventions |
| real-side primitive proof | emit coefficient maps or missing-primitive certificates for C.58/C.67/C.68 |
| OBC runtime inspector | classify constraint semantics and reject placeholder/product-zero runtime claims |

## Tool-Design Delta

These tests translate research blockers into executable future engineering work.
