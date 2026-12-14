# Chapter Readiness Matrix After UCB150

Date: 2026-05-19
Run label: `overnight_ucb150_2026_05_19`

| Chapter | Before UCB150 | After UCB150 | Substance added | Remaining blockers | Next frontier |
| --- | --- | --- | --- | --- | --- |
| Dynare diagnostic portfolio | diagnostic portfolio with blocked promotion badges | `source_parity_diagnostic_with_blocked_promotion_badges` | 25-row badge artifact packet; parse/count/timing separated from residual/steady-state/determinacy/OBC/data/likelihood badges | no steady-state vector, no determinacy, no OBC runtime, no data-contract badge, no likelihood readiness | `CH-DYN-SS-01a-PARAMFUNC-PARITY`, `CH-DYN-SS-01b-STEADY-VECTOR`, `CH-DYN-DET-01` |
| Banking | partial local propositions | `partial_chapter_package_stronger_but_not_final` | 25-row banking packet; C.75 sign ranking; C.76 factor residual; C.77 generic alias rejected; timing table and child proof nodes | C.71 coefficient proof, full C.76 old-banker derivation, C.77 source/runtime explanation | `CH-BANK-C71-PROOF-01`, `CH-BANK-C76-OLD-BANKER-01`, `CH-BANK-C77-SOURCE-RUNTIME-01` |
| Household | C.57 local algebra and primitive family | `structured_chapter_frontier` | 25-row household packet; RANK/H2M/aggregate worlds; SDF dependency; C.57 typo claim demoted; notation split | optimizer Euler coefficients, type-specific labor/wage derivation, C.57 source audit | `CH-HH-EULER-01`, `CH-HH-SDF-01`, `CH-HH-LABOR-01`, `CH-HH-C57-SOURCE-01` |
| Real side | broad investment/Calvo/capital proof debt | `structured_coefficient_frontier_with_child_proof_nodes` | 25-row real-side packet; proof families split; investment, capital, price Calvo, wage Calvo, normalization child nodes | coefficient-level proofs, Kimball/markup mapping, full real-side chapter proof | `CH-REAL-INVESTMENT-FOC-01`, `CH-REAL-CALVO-PRICE-01`, `CH-REAL-CALVO-WAGE-01`, `CH-REAL-NORMALIZATION-01` |
| OBC/lower bound | math semantics accepted, runtime blocked | `typed_contract_admitted_runtime_blocked` | 25-row OBC packet; constrained variable, shadow policy, lower bound, regimes, candidate fixture ranking, QE-gap link | no pydsge runtime, no local OBC inspector, no inequality-enforcing Dynare badge | `CH-OBC-INSPECTOR-01`, `CH-OBC-REGIME-01`, `CH-OBC-QE-GAP-01` |
| Measurement/data | observed final CSV with partial contract | `partial_chapter_package_accepted_with_explicit_contract_children` | 25-row data packet; semicolon delimiter, 187 rows, 17 CSV fields, 11 YAML observables, included/auxiliary classification | covariance materialization, solved-state ordering, raw-source parity | `CH-DATA-COV-IMPLEMENT-01`, `CH-DATA-STATE-ORDER-01`, `CH-DATA-AUX-COLUMNS-01` |

Supplemental process/tool-design output, not counted as BGS substantive research ticks:

| Area | Status | Substance added | Remaining blockers | Next frontier |
| --- | --- | --- | --- | --- |
| Tool design | `admitted_tool_requirement_package` | 25-row tool packet; valid tick schema, validators, badge schemas, OBC contract, assumption rewrite, chapter gate, thin-synthesis detector | no MCP implementation in this research run | `TOOL-VALID-TICK-SCHEMA-01`, `TOOL-MOD-BADGE-SCHEMA-01`, `TOOL-CHAPTER-GATE-01` |

## Label Decision

The strongest honest label after UCB150 is still:

```text
partial_thesis_candidate
```

The run is stronger than UCB100 because it creates a valid 150-row BGS substantive artifact ledger
plus a separate tool-design packet. The ledger is evidence of chapter-frontier progress, not a
thesis-grade certificate by itself. It is not `thesis_grade_candidate` because no full chapter package has all
primitive derivations, proof obligations, implementation implications, and critic acceptance needed
for the thesis-grade label.
