# Phase 10a Trial-2 Tool-Design Closeout Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence | Limit |
| --- | --- | --- | --- | --- |
| `TOOL-P1` | Prompt-only governance is insufficient. | `proved_by_failure_record` | mid-loop "next best move" stop | future prompt may help but cannot be sole mechanism |
| `TOOL-P2` | A search controller with stop certificates is required. | `proved_by_process_logic` | failure ledger and successful Trial-2 continuation | implementation still future work |
| `TOOL-P3` | Chapter packages need hard structure before monograph assembly. | `proved_by_trial1_failure` | failed log-bundle report and accepted Trial-2 packages | final thesis still not assembled |
| `TOOL-P4` | Claude review must target actual files and the correct target class. | `proved_by_review_history` | wrong-target acceptance failure and later file-level accepts | Claude is reviewer, not sole truth |
| `TOOL-P5` | The three MCPs need additional operations for AI-postdoc work. | `proved_by_repeated_manual_work` | witness packets, proof ledgers, branch portfolios, synthesis maps | tool implementation not done |

## Proof Sketch For `TOOL-P1`

The user had given an explicit maximum computation iteration of ten and asked the agent to continue
until that budget or a true veto. The agent nevertheless stopped after identifying the next best
move. Therefore prompt text alone did not reliably enforce the research loop.

## Proof Sketch For `TOOL-P2`

If an agent has open frontier nodes, allowed actions, and remaining budget, a final response is
premature unless a stop certificate is valid. A controller state with frontier, budget, and stop
certificate makes this condition explicit and auditable. The continuation after the user's
correction demonstrates the desired behavior: iterations 5 through 10 were executed rather than
returned as recommendations.

## Tool Requirements

Minimum next tool requirements:

- `run_research_tree_controller_tick`;
- `write_stop_certificate`;
- `build_current_state_matrix`;
- `detect_stale_acceptance_matrix`;
- `build_upstream_discharge_map`;
- `create_equation_witness_packet`;
- `derive_standard_dsge_block`;
- `create_diagnostic_dynare_branch`;
- `audit_chapter_package`;
- `write_frontier_monograph_outline`.

