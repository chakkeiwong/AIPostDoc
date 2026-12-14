# Tool-Design Requirement Ledger: Overnight UCB100

Date: 2026-05-19

| Requirement | original_failure | attempted_remedy | result_of_remedy | remaining_failure | owner_mcp_or_skill | schema_or_api_need | motivating_case_artifact | proposed_acceptance_test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Frontier scorecard schema | high-value branches were underspecified and could over-drill | canonical ordinal/UCB scorecard applied to 20 selected nodes | anti-drilling audit passed and scorecards are reviewable | prompt-level only, not machine-enforced | cross-MCP orchestrator | `frontier_scorecard` | `controller_log.md` | reject selected node missing score fields/justifications |
| `.mod` promotion badge schema | diagnostic `.mod` existence could be mistaken for readiness | UCB100 badge update demoted all candidates | no implementation-ready candidate overclaim | manual badge table | DynareMCP | `mod_candidate_badges` | `mod_candidate_portfolio_update.md` | reject promotion if required badge failed/blocked/not attempted |
| Typed OBC contract | max/product/placeholder/runtime worlds were conflated | typed contract fields specified | product-only rejected; runtime separated | no runtime validator | DynareMCP + MathDevMCP | `typed_obc_contract` | `selected_node_reports.md#CH-OBC-01a` | reject OBC semantics if inequalities missing |
| Data contract schema | final CSV, YAML subset, raw parity, covariance, likelihood readiness were mixed | extra-column, covariance, and order contracts drafted | data chapter stronger but production blocked | no raw replay or solved state mapping | future DataMCP + DynareMCP | `data_contract` | `chapter_readiness_matrix.md` | likelihood readiness blocked until all layers pass |
| DSGE primitive template library | household/real/banking derivations became broad blockers | primitive packets split into targeted nodes | local propositions improved | coefficient-level templates still manual | MathDevMCP | `primitive_derivation_template` | `selected_node_reports.md` | emit proof packet or missing-assumption certificate |
| Assumption substitution/inequality reasoning | MathDevMCP did not apply `r=xbar` substitution in OBC check | reran simpler algebra and recorded limitation | tool gap identified | assumption rewriting still weak | MathDevMCP | `assumption_rewrite_contract` | MathDevMCP check records in run report | substitution assumptions must simplify equalities before unknown |

