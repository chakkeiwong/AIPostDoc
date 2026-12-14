# DYN-DEEP-03 Packet: Materialized-Branch No-Mod Certificate

Date: 2026-05-19
Primary node: `DYN-DEEP-01`
Child node: `CH-DYN-PARAFUNC-MATERIALIZED-BRANCH-01`
Target chapter: Dynare diagnostic candidate portfolio
Target class: `mod_candidate_promotion`

## Operation Summary

This operation asks whether the run should create a new source-calibrated diagnostic `.mod`
candidate after OP-013 showed that `iter07-b` is placeholder-calibrated. The answer is no for this
safe research run: a materialized branch is now justified as a child node, but creating it would be
misleading without an admitted steady vector, closure assumptions, and badge plan.

This is a no-mod certificate, not a refusal to do research. It records the exact missing objects
needed before a new `.mod` candidate would add information rather than another placeholder.

## Source Witnesses

- Full parameter mismatch ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md`.
- Dynare portfolio hypothesis tree:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/hypothesis_world_tree.md`.
- Dynare portfolio proof ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_dynare_candidate_portfolio/proof_obligation_ledger.md`.
- Blocked Dynare status:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/blocked_dynare_status.md`.

## No-Mod Certificate

No new `.mod` candidate is created in this operation.

Reason:

```text
source-calibrated parameter values are now partially materialized,
but no admitted steady vector, closure-assumption ledger, OBC runtime contract,
data/measurement contract, or determinacy plan is available.
```

Creating a new `.mod` file now would mostly replace placeholder numbers with YAML-implied numbers
while leaving the same promotion blockers. That would risk creating a false impression of progress.

## Required Objects Before Creating The Materialized Branch

| Required object | Current status | Why it matters |
| --- | --- | --- |
| full YAML `parafunc` dependency graph | partial ledger exists | branch generation needs every formula dependency, not selected values |
| source-calibrated parameter assignment file | absent | needed to avoid placeholder branch |
| steady vector hypothesis | absent | needed before residual/steady badge |
| closure-assumption ledger | partial | branch must state which unresolved worlds it encodes |
| OBC contract | typed semantics exist, runtime blocked | branch must not flatten `r=rn` into unconstrained rule |
| data/measurement contract | partial | needed for likelihood/data badges, not for static branch parse |
| badge plan | partial | branch must declare which badges it attempts and which remain blocked |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `DYN-W3-YAML-PARAFUNC-MATERIALIZED-BRANCH` | expanded as next branch candidate. |
| `DYN-W3A-CREATE-NOW-WITHOUT-STEADY-VECTOR` | rejected as local-completion risk. |
| `DYN-W3B-CREATE-AFTER-DEPENDENCY-GRAPH` | survives as recommended next implementation-world operation. |
| `DYN-W10-IMPLEMENTATION-READY` | remains blocked. |

## Tool-Design Requirement

Owner MCP: `DynareMCP`.

Capability needed: `diagnostic_mod_candidate_planner`.

Acceptance test:

Given a branch request, the tool should produce either:

```text
mod_candidate_plan
```

with explicit hypothesis world, parameter source, steady vector status, badge plan, and claim
limits, or:

```text
no_mod_certificate
```

with missing assumptions/equations/closures and child nodes. It should reject a branch if the only
new content is unreviewed numeric substitution into a placeholder model.

## Chapter Readiness Delta

Dynare readiness improves from:

```text
source_parity_diagnostic_with_full_parameter_mismatch_ledger_and_materialized_branch_child
```

to:

```text
source_parity_diagnostic_with_materialized_branch_no_mod_certificate
```

The `.mod` portfolio is stronger because it has an explicit next-branch gate instead of a vague
"create a source-calibrated branch later" note.
