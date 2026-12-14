# Tool-Design Requirement Ledger: UCB150

Date: 2026-05-19

| Requirement | Original failure | Attempted remedy | Result | Remaining failure | Owner | Schema/API need | Motivating artifact | Proposed acceptance test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| valid tick ledger | UCB100 counted summaries as ticks | created full 150-row ledger | artifact paths and deltas exist | not machine-enforced by MCP | cross-MCP orchestrator | `valid_tick_ledger` | `valid_tick_ledger_full.tsv` | reject any row with all research deltas empty |
| artifact path validator | fake accounting can cite nonexistent work | generated packet-backed rows | paths exist in repo | section-anchor validation still manual | cross-MCP orchestrator | artifact path + anchor checker | `nodes/*/artifact_packet.md` | reject missing path or missing tick id |
| mod badge schema | `.mod` existence confused with readiness | badge update table | no implementation-ready candidate promoted | badge statuses not runtime-enforced | DynareMCP | `mod_badge_schema` | `mod_candidate_portfolio_update.md` | reject readiness if any required badge blocked |
| typed OBC contract | OBC placeholder/product/max conflated | typed contract and fixture ranking | runtime badge blocked precisely | no runtime inspector | DynareMCP + MathDevMCP | `typed_obc_contract` | `CH_OBC_RUNTIME_01` | reject product-zero claim without inequalities |
| assumption rewrite | MathDevMCP could not use simple equality assumptions | recorded live diagnostics | tool gap made explicit | assumption substitution unsupported | MathDevMCP | `assumption_rewrite_contract` | `live_diagnostics.md` | prove product-zero under `r=xbar` and `r=rn` |
| data contract schema | CSV/YAML columns ambiguous | included/auxiliary table | 11 included observables identified | covariance/state order missing | DynareMCP + ResearchAssistant | `data_contract_schema` | `CH_DATA_CONTRACT_01` | reject likelihood readiness without order/covariance |
| chapter gate validator | logs promoted to chapters | chapter readiness matrix and packets | chapters classified honestly | no automated thesis-grade validator | ResearchAssistant + orchestrator | `chapter_package_gate` | `chapter_readiness_matrix.md` | reject chapter without primitives/proofs/citations/worlds |
| thin synthesis detector | broad shallow runs looked complete | artifact-producing tick law applied | UCB150 has 150 packet rows | quality still needs critic review | cross-MCP orchestrator | `thin_synthesis_detector` | `valid_tick_ledger_full.tsv` | demote low artifact-delta runs |

