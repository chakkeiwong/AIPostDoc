# Valid Tick Ledger: UCB150

Date: 2026-05-19
Run label: `overnight_ucb150_2026_05_19`
Declared budget: 150 BGS substantive artifact-producing ticks

## Canonical Counted Ledger

The counted ledger is:

- `docs/FullRealLifeCaseStudy/09_review_loops/overnight_ucb150_2026_05_19/valid_tick_ledger_full.tsv`;
- `docs/FullRealLifeCaseStudy/09_review_loops/overnight_ucb150_2026_05_19/valid_tick_ledger_full.md`.

Those files contain one row per counted tick. This summary file is not a substitute for the full
ledger.

## Counted Primary Nodes

| Tick range | Node | Packet |
| --- | --- | --- |
| 001-025 | `CH-DYN-SS-01` | `nodes/CH_DYN_SS_01/artifact_packet.md#DYN-T01` through `#DYN-T25` |
| 026-050 | `CH-BANK-FULL-01` | `nodes/CH_BANK_FULL_01/artifact_packet.md#BANK-T01` through `#BANK-T25` |
| 051-075 | `CH-HH-FULL-01` | `nodes/CH_HH_FULL_01/artifact_packet.md#HH-T01` through `#HH-T25` |
| 076-100 | `CH-REAL-COEFF-01` | `nodes/CH_REAL_COEFF_01/artifact_packet.md#REAL-T01` through `#REAL-T25` |
| 101-125 | `CH-OBC-RUNTIME-01` | `nodes/CH_OBC_RUNTIME_01/artifact_packet.md#OBC-T01` through `#OBC-T25` |
| 126-150 | `CH-DATA-CONTRACT-01` | `nodes/CH_DATA_CONTRACT_01/artifact_packet.md#DATA-T01` through `#DATA-T25` |

## Supplemental Non-Counted Tool Packet

`nodes/CH_TOOL_ORCH_01/artifact_packet.md` is a valid tool-design output, but it is not counted
toward the 150 BGS substantive ticks. This distinction was required by Claude Round 1 and accepted
by Claude Round 2.

## Validity Statement

The run may claim 150 valid BGS substantive ticks only because the full ledger has 150 explicit
rows, six counted BGS nodes, 25 packet-backed rows per counted node, and at least one nonempty
research-delta field in every counted row.

