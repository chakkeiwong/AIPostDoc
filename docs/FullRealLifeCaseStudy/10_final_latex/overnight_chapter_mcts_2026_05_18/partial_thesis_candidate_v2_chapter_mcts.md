# Partial Thesis Candidate V2: Chapter-Completion MCTS Addendum

Date: 2026-05-18
Artifact label: `partial_thesis_candidate`
Review target required: `final_thesis_artifact`

## Executive Academic Summary

This addendum is a scholarly synthesis of the overnight chapter-completion MCTS run. It is not a
thesis-grade final monograph, not a corrected BGS model, not an implementation-ready Dynare model,
and not evidence of production likelihood or TFP readiness.

The run improved the case study in one important way: it converted several previously local node
results into chapter-package inputs. The strongest accepted chapter packages are:

1. the Dynare diagnostic `.mod` portfolio chapter;
2. the OBC/lower-bound mathematical-semantics chapter;
3. the contract-only TFP/readiness chapter;
4. a partial measurement/data chapter with precise raw-parity and likelihood blockers.

The mathematical mechanism chapters for household, banking, and real side remain partial. They now
have sharper local propositions and explicit child nodes, but not full thesis-grade closure.

## Model And Evidence Context

The BGS case study concerns a DSGE model with households, firms, banks/intermediaries, QE policy,
lower-bound monetary policy semantics, data/measurement equations, and an intended likelihood or
state-space path. The forensic problem is that paper equations, YAML/code witnesses, diagnostic
branches, and data artifacts do not form a single trusted ground truth. The correct research
process is therefore to maintain competing hypothesis worlds and test them mathematically,
diagnostically, and evidentially.

The previous overnight run produced six node-level results. This run added a chapter-completion
controller on top: each selected node had to state what it changed in chapter readiness, whether a
chapter package became accepted, and which child nodes remain.

## Accepted Chapter Packages

### Dynare Diagnostic Portfolio

The diagnostic portfolio chapter is accepted in a constrained scope. It teaches that the case study
contains 17 branch reports and 14 diagnostic `.mod` files. These branches cover household/YAML
conventions, banking C.75/C.77 worlds, financial closure slices, real-side frontier choices, and
OBC fixtures.

The portfolio is not an implementation-ready model. The branch badge ledger records that no current
candidate passes the full promotion ladder. Steady-state, determinacy, OBC runtime, data-contract,
and likelihood-readiness badges remain blocked or not attempted.

Primary files:

- `CH-DYN-01_dynare_portfolio_chapter_package.md`;
- `CH-MODBADGE-01_mod_promotion_badge_ledger.md`.

### OBC/Lower-Bound Semantics

The OBC chapter is accepted for mathematical semantics. The max rule can be represented by typed
inequalities plus a product-zero condition. Product-zero alone is not equivalent to the max rule.
The YAML `r=rn` constraint should be treated as a source-level OBC placeholder world, not as an
ordinary unconstrained Taylor rule.

Runtime validation remains blocked. Literal `max` translation failure is a tool translation gap,
not a paper-error claim.

Primary file:

- `CH-OBC-01_obc_chapter_package.md`.

### TFP/Readiness Contract

The TFP/readiness chapter is accepted as contract-only. It states that production likelihood or TFP
readiness requires a solved transition object, ordered states, shocks, parameters, observables,
measurement equations, covariance/missingness policy, fixed parameter vector, and reference
likelihood target.

The current case study does not satisfy those gates. Posterior/HMC work remains out of scope.

Primary file:

- `CH-TFP-01_likelihood_tfp_contract_chapter_package.md`.

### Measurement/Data

The data chapter is accepted as partial. Final CSV facts are admitted as a stable data witness.
YAML observables are a subset of final CSV columns. Raw-source transform parity, extra-column
policy, measurement covariance, state-observable ordering, and likelihood readiness remain blocked.

Primary file:

- `CH-DATA-01_measurement_data_chapter_package.md`.

## Partial Mathematical Chapters

### Household

The household node strengthened the C.57 habit-growth analysis. MathDevMCP certified:

```text
h*gamma - h/gamma = h*(gamma**2 - 1)/gamma
```

under `gamma != 0`. This supports the local non-equivalence of `h gamma` and `h/gamma` under the
same normalized consumption variable. The current-trend habit derivation also supports `h/gamma`
as the natural lagged habit coefficient. However, a final C.57 typo claim remains blocked until
source-layer and hidden-normalization worlds are discharged.

Primary file:

- `CH-HH-01_household_c57_deepening.md`.

### Banking

The banking node sharpened the C.75 and C.77 worlds. The primitive deposit-SDF route supports a
negative deposit-return contribution under the local log-deviation convention. Paper bank-held C.77
and YAML aggregate C.77 are not generically equivalent. But the full banking chapter remains
blocked by settlement/source-layer C.75 review debt, C.77 source-runtime explanation, and full
C.71/C.76 proof requirements.

Primary file:

- `CH-BANK-01_banking_settlement_c77_child.md`.

### Real Side

The real-side node converted broad proof debt into explicit child nodes: investment FOC, Calvo
price, Calvo wage, and normalization packet. This is progress because it turns a large vague
blocker into proposition packets, but it is not chapter acceptance.

Primary file:

- `CH-REAL-01_real_side_coefficient_children.md`.

## Tool-Design Requirements

The run produced an executable tool-design requirement ledger. The most important tool needs are:

- chapter-completion frontier controller;
- DynareMCP `.mod` promotion badge schema;
- typed OBC contract shared by DynareMCP and MathDevMCP;
- DataMCP-style data contract schema;
- MathDevMCP DSGE primitive-derivation templates;
- ResearchAssistant/MathDevMCP source-notation discharge schema.

Primary file:

- `CH-TOOL-01_tool_design_requirement_ledger.md`.

## Rejected Or Blocked Claims

The following claims remain forbidden:

- final corrected BGS model;
- definitive paper typo or code bug;
- implementation-ready `.mod`;
- production Dynare readiness;
- OBC runtime validation;
- raw-source data parity;
- production likelihood/filter readiness;
- TFP readiness;
- posterior/HMC readiness.

## Next Frontier

The highest-value next child nodes are:

1. `CH-DYN-SS-01`: branch-specific steady-state assumptions for `bgs-branch-iter07-b`;
2. `CH-BANK-01a-SETTLEMENT-CONVENTION`: C.75 source/settlement convention;
3. `CH-BANK-01b-C77-SOURCE-RUNTIME`: C.77 alias/shortcut/source-generation/bug worlds;
4. `CH-REAL-01a-INVESTMENT-FOC`;
5. `CH-REAL-01b-CALVO-PRICE`;
6. `CH-HH-01a-FULL-UTILITY-BUDGET`;
7. `CH-DATA-01b-EXTRA-COLUMN-POLICY`;
8. `CH-OBC-01a-TYPED-INSPECTOR`.

## Label Decision

The correct label is:

```text
partial_thesis_candidate
```

Reason: several constrained chapter packages are now accepted, and the artifact can teach a reader
what has been established and what remains blocked. But the thesis-grade label is not justified
because several substantive model chapters remain partial and implementation/data/runtime gates
remain blocked.
