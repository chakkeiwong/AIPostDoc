# CH-REAL-01 Real-Side Investment And Calvo Coefficient Children

Date: 2026-05-18
Target class: `node_execution`
Objective class: `research_salvage`

## Controller Header

```text
node_id: CH-REAL-01
parent_id: ON-REAL-01
target_chapter: Real-side block C.58-C.68
chapter_completion_impact: converts broad real-side proof debt into specific coefficient-level
  proposition children
chapter_package_requirements_advanced: model background; branch worlds; local identities;
  child proof queue
chapter_package_requirements_missing: investment FOC coefficient proof; Calvo price coefficient
  proof; Calvo wage coefficient proof; normalization source packet
chapter_readiness_before: partial_blocked_real_side_identities
chapter_readiness_after: partial_blocked_with_explicit_investment_calvo_child_packets
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: real-side chapter had useful identities but coefficient-level proof debt
selection_score: 13
rounds_used: 5
disposition: honest_admitted_local_with_expanded_coefficient_children
```

## Round 1: Evidence And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_real_side_c58_c68/chapter_package_candidate.md`;
- `docs/AIpostdoc/run_records/phase10a_postdoc_round_04/real_side_derivation_packet.md`;
- previous node `ON-REAL-01_real_side_investment_calvo.md`;
- diagnostic branches `bgs-branch-iter06-*` and `bgs-branch-iter07-*`.

Hypothesis worlds:

| World | Statement | Status |
| --- | --- | --- |
| `REAL-CH-W1-STANDARD-INVESTMENT-ADJUSTMENT` | investment terms follow standard DSGE adjustment-cost FOC | survives |
| `REAL-CH-W2-STANDARD-CALVO` | price/wage Phillips coefficients follow standard Calvo templates | survives |
| `REAL-CH-W3-SOURCE-ALIGNED-UNPROVED` | source/YAML/diagnostic alignment exists but coefficients remain proof debt | parent status |
| `REAL-CH-W4-DIAGNOSTIC-CLOSURE-AS-PROOF` | diagnostic branch closure proves real-side chapter | rejected |

## Round 2: Derivation And Diagnostics

Admitted local material from earlier packets:

- effective capital and production identities are locally supported;
- capital-share accounting and investment grouping have local support;
- diagnostic branches show source/timing/equation-count progress.

Open coefficient propositions:

1. Investment adjustment-cost FOC should derive the coefficients multiplying lagged investment,
   expected future investment, and Tobin's-q-like terms.
2. Calvo price Phillips coefficient should be derived from the price-reset FOC and indexation
   convention.
3. Calvo wage Phillips coefficient should be derived from wage reset, labor supply, and indexation
   conventions.

This node does not invent those coefficients. It turns them into child proof packets.

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

1. Real-side chapter has enough source/diagnostic evidence for a partial mechanism exposition.
2. Coefficient-level proof debt is now separated into investment, Calvo price, and Calvo wage
   children.
3. Diagnostic branches cannot substitute for those derivations.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-REAL-01a-INVESTMENT-FOC` | derive investment-adjustment coefficients from primitive problem |
| `CH-REAL-01b-CALVO-PRICE` | derive price Phillips curve coefficients and indexation mapping |
| `CH-REAL-01c-CALVO-WAGE` | derive wage Phillips curve coefficients and labor-supply mapping |
| `CH-REAL-01d-NORMALIZATION-PACKET` | map source variables, steady-state ratios, and timing |

## Round 4: Chapter Integration And `.mod` Implications

Chapter status remains:

```text
partial_blocked_with_explicit_coefficient_children
```

`.mod` implications:

- existing real-side diagnostic branches remain useful as source/timing instruments;
- no branch can be promoted to implementation-ready until coefficient derivations and steady-state
  gates pass;
- no new `.mod` is created because the next work is derivation, not branch syntax.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `node_execution`.

Backpropagation:

```text
chapter_readiness_before: partial_blocked_real_side_identities
chapter_readiness_after: partial_blocked_with_explicit_investment_calvo_child_packets
remaining_gap: coefficient proofs and normalization packet
```

Tool-design requirement:

```text
original_failure: standard DSGE coefficient derivations were treated as broad blockers
attempted_remedy: split real-side proof debt into investment, price Calvo, wage Calvo, and
  normalization child packets
result_of_remedy: real-side chapter can progress by targeted proposition packets
remaining_failure: no reusable DSGE primitive-derivation template library
owner_mcp_or_skill: MathDevMCP plus future DSGE-derivation skill
schema_or_api_need: primitive_derivation_template registry with assumptions, variables,
  coefficient targets, and proof obligations
motivating_case_artifact: phase10a_trial2_real_side_c58_c68/chapter_package_candidate.md
proposed_acceptance_test: given an investment/Calvo target equation, the tool emits a proof packet
  or exact missing-assumption certificate
```
