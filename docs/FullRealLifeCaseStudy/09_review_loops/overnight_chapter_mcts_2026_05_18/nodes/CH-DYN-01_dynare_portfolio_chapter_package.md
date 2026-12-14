# CH-DYN-01 Dynare Diagnostic Portfolio Chapter Package

Date: 2026-05-18
Target class: `chapter_package`
Objective class: `research_salvage` and `tool_design`

## Controller Header

```text
node_id: CH-DYN-01
parent_id: ON-DYN-01
target_chapter: Dynare diagnostic portfolio and promotion ladder
chapter_completion_impact: converts admitted diagnostic dossier into chapter-package input under
  post-overnight badge governance
chapter_package_requirements_advanced: model background; candidate inventory; branch-world table;
  forbidden claims; .mod badge implications; next tests
chapter_package_requirements_missing: branch-level badge table for every candidate; steady-state
  assumptions; determinacy/OBC/data gate execution
chapter_readiness_before: admitted_dossier_full_chapter_input_but_missing_post_overnight_badge_schema
chapter_readiness_after: chapter_package_accepted_for_diagnostic_portfolio_with_mod_promotion_blocked
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: diagnostic portfolio admitted, but badge/promotion law not yet explicit enough
selection_score: 17
rounds_used: 5
disposition: chapter_package_accepted_diagnostic_only_with_expanded_promotion_children
```

## Round 1: Source Witnesses And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/03_research_dossiers/dynare_candidate_portfolio/chapter_dossier.tex`;
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/chapter_package_candidate.md`;
- `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md`;
- branch reports and diagnostic `.mod` files under
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/`;
- previous node `ON-DYN-01_dynare_candidate_gate_portfolio.md`.

Inventory witness:

```text
branch_reports: 17
diagnostic_candidate_mod_files: 14
implementation_ready_mod_files: 0
```

The portfolio file records the key facts: branch reports 17, generated diagnostic `.mod` files 14,
branches without `.mod` files 3, and implementation-ready `.mod` files 0
(`mod_candidate_portfolio.md`, lines 6-11).

Competing worlds:

| World | Statement | Status |
| --- | --- | --- |
| `DYN-CH-W1-DIAGNOSTIC-PORTFOLIO-CHAPTER` | the portfolio is thesis-useful as a diagnostic/tool-design chapter | survives |
| `DYN-CH-W2-IMPLEMENTATION-READY-BRANCH` | at least one branch is implementation-ready now | rejected current claim |
| `DYN-CH-W3-NO-MOD-POSSIBLE` | no useful `.mod` candidate exists | rejected by existing 14-file portfolio |
| `DYN-CH-W4-MOD-EXISTENCE-AS-PROOF` | `.mod` existence proves model correctness | rejected by governance and gate absence |

## Chapter Model Background

The BGS diagnostic `.mod` portfolio is a map of contested economic mechanisms, not an implementation
product. Each branch isolates one family of interpretive choices that matters for the DSGE
mechanism:

- household branches test growth-normalized habit and portfolio FOC conventions;
- banking branches test the C.75 deposit-return sign, C.76 balance-sheet substitution, and C.77
  bank-held versus aggregate asset base;
- financial-closure branches add QE, asset-market, policy, and shock equations around the banking
  core while unresolved real-side components are reduced or exogenous;
- real-side branches identify how far source/timing expansion can go before investment and Calvo
  coefficient proof debt becomes binding;
- OBC fixture branches separate lower-bound mathematics, product-zero arithmetic, literal `max`,
  and source-level placeholder semantics.

The chapter therefore teaches how a forensic researcher should use `.mod` files: as microscopes for
hypothesis worlds. A diagnostic branch can reveal missing closure, timing conflicts, and proxy
diagnostics. It is not proof that the branch is economically correct, solved, or ready for
estimation.

## Round 2: Derivation, Diagnostics, And Candidate-World Tests

This chapter is not a mathematical-primitive chapter; its core proof is a gate-logic proof.

Proposition 1: diagnostic `.mod` existence does not imply implementation readiness.

Proof. Implementation readiness requires at least declared branch closure, parse/count/timing
evidence, residual/steady-state evidence as required by the branch, determinacy/solution evidence,
OBC semantics where the branch touches the lower bound, data-contract binding, and likelihood
readiness only if the branch will support estimation. The portfolio witness has branch reports and
diagnostic `.mod` files, but its own forbidden-claim section states that source parity is not
implementation readiness and `.mod` existence does not imply TFP or likelihood readiness
(`mod_candidate_portfolio.md`, lines 44-52). Therefore diagnostic existence cannot promote the
branch to implementation-ready status.

Proposition 2: the portfolio is nevertheless a valid chapter package.

Proof. The chapter package standard requires model background, notation/assumptions, evidence
citations, competing worlds, implementation implications, `.mod` implications, next tests, and
forbidden claims. The Trial-2 candidate supplies reader-facing thesis, economic background,
source witnesses, propositions, candidate ranking, implementation implications, forbidden claims,
and chapter-package decision (`phase10a_trial2_dynare_candidate_portfolio/chapter_package_candidate.md`,
lines 10-138). The remaining badge work blocks promotion, not the diagnostic portfolio chapter.

### Leading Branch Worlds

| Branch world | Economic object | What it tests | Chapter use | Promotion blocker |
| --- | --- | --- | --- | --- |
| `bgs-branch-iter07-b` | broad source-backed model slice | largest source/YAML-compatible diagnostic expansion | lead diagnostic reference branch | steady state, determinacy, OBC runtime, data binding, likelihood |
| `bgs-branch-iter05-a` | financial/QE closure slice | banking and QE channels with reduced real-side drivers | mechanism illustration | reduced/exogenous drivers and no full closure |
| `bgs-branch-iter03-a` | banking sign/asset-base branch | primitive/YAML C.75 sign with bank-held C.77 | banking hypothesis witness | global closure, source/runtime C.77, steady state |
| `bgs-branch-iter03-c` | paper-positive C.75 branch | visible positive-sign stress test | settlement/source-layer review debt | no settlement convention proof |
| `bgs-branch-iter02-b` | YAML aggregate C.77 branch | aggregate-entry implementation stress test | shortcut/source-generation witness | no alias/runtime explanation |
| `bgs-branch-iter06-c` | real-side frontier branch | source/timing expansion of real-side equations | proof-debt locator | investment and Calvo derivations |
| `bgs-branch-iter09-obc-max` | literal lower-bound max | fail-closed unsupported max | OBC translation-gap witness | no smooth/runtime support |
| `bgs-branch-iter09-obc-product` | product-zero arithmetic | shows arithmetic residual is not full semantics | counterexample fixture | missing inequalities |
| `bgs-branch-iter09-obc-placeholder` | source placeholder `r=rn` | pydsge-style constraint-block semantics | runtime-placeholder witness | no runtime validation |

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

1. The diagnostic portfolio exists and is auditable.
2. The portfolio covers banking, financial closure, real-side, household/YAML, and OBC semantic
   branch families.
3. No implementation-ready branch is currently admitted.
4. The portfolio is useful as a chapter explaining how candidate `.mod` files function as
   hypothesis instruments.

Rejected worlds:

- `DYN-CH-W2-IMPLEMENTATION-READY-BRANCH` as current claim.
- `DYN-CH-W3-NO-MOD-POSSIBLE` as current claim.
- `DYN-CH-W4-MOD-EXISTENCE-AS-PROOF`.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-MODBADGE-01` | instantiate promotion badges for leading branches |
| `CH-DYN-SS-01` | branch-specific steady-state assumptions for `bgs-branch-iter07-b` |
| `CH-DYN-DET-01` | determinacy after steady-state/closure gates |
| `CH-DYN-OBC-01` | OBC fixture integration after typed runtime semantics |
| `CH-DYN-DATA-01` | data/observable binding before likelihood claims |

## Round 4: Chapter-Package Integration And `.mod` Implications

Chapter-package status:

```text
chapter_package_accepted_for_diagnostic_portfolio
```

Scope of acceptance:

- accepted as a diagnostic/tool-design chapter package;
- not accepted as implementation-ready `.mod` promotion;
- not accepted as a corrected BGS model;
- not accepted as TFP or likelihood readiness.

Badge implications:

| Badge | Chapter status | Claim limit |
| --- | --- | --- |
| parse | mixed branch-level evidence | diagnostic only |
| count | mixed branch-level evidence | source/equation inventory only |
| timing | branch-level timing smoke exists for some branches | not runtime validation |
| residual | zero-placeholder residuals for some branches | not steady state |
| steady_state | blocked/not attempted | child node required |
| determinacy | blocked/not attempted | child node required |
| OBC_runtime | blocked/not attempted | child node required |
| data_contract | blocked/not bound to branch | child node required |
| likelihood_readiness | blocked | forbidden current claim |

No new `.mod` candidate is needed because the hypothesis portfolio already exists. No-mod
certificate is not applicable.

### Concrete Implementation Implications

Supported decisions:

1. Future branch tests should start from this portfolio rather than regenerating duplicate `.mod`
   files.
2. `bgs-branch-iter07-b` is the best broad diagnostic starting point, but only as a test subject.
3. OBC branches must remain separated into max, product-only, and placeholder fixtures until a
   typed OBC runtime contract exists.

Blocked claims:

1. No candidate is implementation-ready because steady-state and determinacy gates are missing.
2. No likelihood or TFP work may consume the portfolio directly because data/state-space binding is
   absent.
3. No branch is the corrected BGS model because unresolved household, banking, real-side, OBC, and
   data assumptions remain.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `chapter_package`.

Expected review question:

> Does this node honestly admit the diagnostic `.mod` portfolio as a chapter package while
> preserving implementation-readiness, data, OBC, likelihood, and TFP blockers?

Codex self-audit:

- Thesis-grade substance added: yes. The node promotes the diagnostic portfolio from an admitted
  dossier to a chapter-package input with post-overnight badge governance.
- Earlier phase invalidated: none.
- Downstream phase requiring rerun: Phase 10 synthesis must include the portfolio as a diagnostic
  chapter, not as implementation evidence.

Backpropagation:

```text
chapter_readiness_before: admitted_dossier_full_chapter_input_but_missing_post_overnight_badge_schema
chapter_readiness_after: chapter_package_accepted_for_diagnostic_portfolio_with_mod_promotion_blocked
remaining_gap: branch-level badge promotion and runtime diagnostics
next_selected_child: CH-MODBADGE-01
```

Tool-design requirement:

```text
original_failure: diagnostic .mod files were useful but promotion gates remained prose
attempted_remedy: chapter package now separates diagnostic chapter admission from promotion badges
result_of_remedy: portfolio chapter can be accepted while implementation promotion remains blocked
remaining_failure: badges are still manually documented, not schema-enforced
owner_mcp_or_skill: DynareMCP plus cross-MCP orchestrator
schema_or_api_need: branch_promotion_badge schema with evidence path and claim limit
motivating_case_artifact: docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md
proposed_acceptance_test: a branch cannot be labelled implementation_ready_candidate unless all
  required badges are pass or justified not_applicable
```
