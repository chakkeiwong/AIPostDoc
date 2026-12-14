# Prototype Chapter: Diagnostic Dynare Portfolio And Branch Promotion Firewall

Date: 2026-05-22

Target chapter: Chapter 11

Status: `phase4_evidence_implementation_prototype_candidate_pending_claude_review`

## Objective Tie

An AI-PostDoc working on a real macro-finance model must often build
diagnostic implementation artifacts before it has enough evidence for a
corrected model. The BGS case produced exactly this situation: branch reports,
scorecards, source/YAML comparisons, residual smoke checks, broad equation
parity branches, OBC fixtures, and steady-vector gate packets. These artifacts
were useful. They were also dangerous because each one could be promoted too
far.

This chapter's objective is to design the diagnostic `.mod` candidate
portfolio and branch promotion firewall. The portfolio preserves exploratory
implementation branches as research instruments. The firewall prevents parse
success, residual smoke, branch breadth, source parity, or a plausible steady
vector from becoming implementation readiness.

## Case Evidence

ART-014 records the core portfolio fact: 17 branch reports, 14 diagnostic
`.mod` files, and zero implementation-ready candidates. ART-023 records a
partial branch-conditioned model atlas with broadest branch `iter07-b` and an
explicit no-implementation-ready boundary. ART-061 and ART-072 record that the
broadest source-backed YAML-parity branch reached 75 equations/variables and
passed source/timing/residual smoke, but remained unsolved and non-ready.
ART-027 states that promotion requires primitive derivations, closure,
steady-state/determinacy, OBC metadata, and data/state-space gates. ART-198
records that OBC placeholder, product-zero, and literal-max branches are
complementary diagnostics, none runtime-ready. ART-200 records why parse,
count, timing, and zero-placeholder residuals cannot promote a
source-calibrated `.mod` candidate.

The case evidence is unusually strong because it includes both positive and
negative evidence. The branches were not useless. They allowed the team to
rank worlds, inspect equation neighborhoods, identify closure gaps, and build
testable hypotheses. But every strong diagnostic came with a target boundary.
The design problem is therefore not "ban implementation experiments." It is
"make implementation experiments useful without letting them become false
readiness claims."

## Failure Anatomy

The old behavior failed through promotion by proxy. A branch could parse, so
it looked more real. A residual smoke test could be small, so it looked more
validated. A broad branch could match 75 equations and variables, so it looked
more complete. A steady vector could fill placeholders, so it looked like a
candidate calibration. None of these facts is meaningless. The failure occurs
when the agent stops asking: complete for what target?

The broad branch is the cleanest example. A 75/75 source-backed branch carries
substantial information. It can show that the equation inventory is not merely
a toy subset. It can expose timing conventions and source/YAML gaps. It can
support a diagnostic model-atlas chapter. But it excludes OBC runtime,
production data, likelihood readiness, TFP readiness, calibration validation,
and full primitive derivations. If the agent says "broad branch exists, so the
model is implementation-ready," it has committed review-target transfer in
implementation form.

The OBC fixtures show the same issue at a smaller scale. Product-zero
complementarity can pass while the wrong branch is assigned unless inequality
and regime metadata are tested. Literal max semantics can represent the paper
rule but fail closed under a diagnostic branch. Placeholder semantics can help
isolate a branch but cannot support runtime claims. The branch portfolio must
keep all of these facts without collapsing them into a single success/failure
label.

## Design Mechanism

The diagnostic portfolio stores every branch as a typed instrument:

```text
branch_id:
branch_family:
research_question:
included_mechanisms:
declared_reductions:
source_witnesses:
yaml_witnesses:
local_propositions_used:
diagnostic_tests_run:
passed_diagnostics:
failed_diagnostics:
promotion_blockers:
allowed_uses:
forbidden_promotions:
next_safe_tests:
review_status:
```

The branch promotion firewall then defines badges. A badge is not a trophy; it
is a scoped permission. Useful badges include:

```text
source_witnessed
yaml_mapped
parser_valid
timing_plausible
residual_smoke_diagnostic
closure_declared
reduction_explicit
obc_semantics_local
obc_runtime_blocked
data_contract_local
likelihood_blocked
steady_vector_diagnostic_only
implementation_ready_forbidden
```

Promotion requires the badge set appropriate to the target. A branch can be
admitted for diagnostic comparison with `source_witnessed`, `parser_valid`,
and `residual_smoke_diagnostic`. It cannot be admitted for implementation
readiness while `obc_runtime_blocked`, `likelihood_blocked`, or
`implementation_ready_forbidden` remains.

The firewall must also record negative badges. A negative badge is not a
failure to hide; it is a design asset. `reduction_explicit` tells a reader
that the branch intentionally omits a mechanism. `review_debt` tells a future
agent that a branch survives only as a regression witness. `wrong_branch_risk`
marks OBC product-zero semantics that need inequality checks. These badges
keep the portfolio useful without encouraging premature convergence.

## Worked Scenario

The agent receives a branch report for `iter07-b`: a broad source-backed
YAML-parity branch. The report says it reaches 75 equations and variables,
passes source/timing/residual smoke, and excludes OBC runtime, data,
likelihood, TFP, and calibration validation.

The old agent might write:

```text
The broad branch passes source and residual checks, so it is our best
implementation candidate.
```

The firewall forces a different record:

```text
branch_id: iter07-b
allowed_use: broad diagnostic atlas input
badges: source_witnessed, yaml_mapped, timing_plausible,
  residual_smoke_diagnostic, implementation_ready_forbidden
promotion_blockers: OBC runtime absent, production data absent, likelihood
  readiness absent, TFP readiness absent, calibration validation absent,
  primitive derivation debt remains
next_safe_tests: OBC typed inspector, state/observation contract, primitive
  derivation ledger, steady-vector promotion gate
forbidden_promotion: implementation readiness
```

The body chapter can now use the branch honestly. It can say the branch is a
valuable atlas input and a diagnostic frontier. It cannot say the branch is a
corrected BGS model.

## Counter-Scenario And Rejected Alternative

The rejected alternative is winner-take-all branch selection. A winner-take-all
portfolio chooses the branch with the best visible score and routes all future
work through it. This is attractive because it simplifies the story. It is
also wrong for the BGS case. A branch may dominate on source parity but fail on
runtime semantics. Another branch may be weaker scientifically but useful as a
regression test for a disputed equation. A reduced branch may be invalid for
the full objective but excellent for isolating one mechanism.

The second rejected alternative is deleting failed branches. Failed branches
often carry the most important design lesson. The reduced high-confidence
subset, for example, teaches the objective-output contract why local
tractability can remove the actual QE/banking mechanism. The product-zero OBC
branch teaches why complementarity product is insufficient without regime
metadata. These branches should be kept as negative witnesses, not promoted
and not erased.

## Tradeoff Analysis

The portfolio and firewall require more metadata than a conventional branch
directory. This is an intentional cost. Without metadata, a future agent sees
only that a file exists and some checks passed. With metadata, the agent sees
why the branch exists, what it can support, what it excludes, and what would
be needed for promotion.

The main risk is bureaucracy: branch metadata can become another checklist.
The design avoids that by tying every badge to a claim boundary and a next
safe test. A badge that does not change allowed use, forbidden promotion, or
next frontier is not useful. The portfolio is not a trophy shelf; it is a
research instrument map.

## Enforcement Hook

The branch promotion firewall must be checked in Phase 6 through the
claim-boundary audit and diagnostic-portfolio fulfillment audit. Any chapter
that uses a branch must state the branch's allowed use and forbidden
promotions. Any sentence implying implementation readiness must name the
missing readiness badges or be removed.

The OBC examples add replay tests. A product-zero branch that lacks inequality
metadata must fail runtime-readiness review. A broad branch that lacks state
order, production data, likelihood filter, OBC runtime, and calibration
validation must fail implementation-readiness promotion. A steady-vector
candidate based on placeholders must remain diagnostic until source
calibration and residual semantics are proven.

## Reader-Facing Synthesis

The right product behavior is not "never build `.mod` files until everything
is proven." That would destroy useful diagnostic work. The right behavior is
to build diagnostic branches as typed research instruments and prevent them
from escaping their target class. The branch portfolio preserves alternative
worlds, negative results, reductions, and partial successes. The promotion
firewall tells the agent which claims those artifacts can support.

This distinction is central to AI-PostDoc maturity. A junior PI does not throw
away an imperfect prototype; they label what it teaches and what it does not.
They also do not hand a diagnostic prototype to a reader as a finished model.
The portfolio and firewall encode that judgment.

## Local Claim Boundary

This prototype chapter does not claim that any BGS `.mod` file is corrected,
implementation-ready, production-ready, likelihood-ready, or thesis-ready. It
does not claim that the AI-PostDoc application has implemented the portfolio
or firewall. It demonstrates the body style and mechanism depth expected for
Chapter 11.
