# Trial-2 Chapter Package Candidate: Dynare Diagnostic Candidate Portfolio

Date: 2026-05-17
Dossier target: diagnostic `.mod` candidate portfolio
Target class: `chapter_package_candidate`
Objective class: `research_salvage` and `tool_design`
Iteration: Phase 10a Trial-2 substantive iteration 7 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package does not claim that a Dynare implementation is ready. It asks:

> What diagnostic `.mod` candidates exist, what did they test, and how should they guide the next
> forensic model-tree-search iteration?

The answer is:

1. The case study contains 17 branch reports and 14 diagnostic `.mod` files.
2. These files encode distinct hypothesis families, not a single corrected model.
3. No branch has passed the steady-state, determinacy, OBC runtime, data contract, or likelihood
   gates required for implementation readiness.
4. The portfolio is still valuable: it ranks branch worlds and defines next discriminating tests.

## Economic Background

In a difficult DSGE reconstruction, a `.mod` file can be either an implementation or a test
instrument. Here it is a test instrument. The BGS branches were created to isolate disagreements:
bank-held versus aggregate new-banker assets, C.75 sign conventions, C.76 timing, surrounding
financial closure, real-side frontier choices, household/YAML parity, and OBC semantics.

This is exactly how a forensic researcher should work: create small branch candidates, test what
can be tested, keep assumptions visible, and avoid pretending that syntactic survival is economic
truth.

## Source Witnesses

See `source_witness_packet.md`. The key facts are:

- 17 branch reports exist;
- 14 diagnostic `.mod` files exist;
- scorecards exist for iterations 1, 2, 3, 5, 6, 7, and 9;
- no scorecard admits implementation readiness.

## Proposition 1: The Portfolio Is Real And Auditable

### Statement

The case study contains a durable diagnostic branch portfolio with branch reports and `.mod` files.

### Evidence

Filesystem inspection found 17 branch reports and 14 diagnostic `.mod` files under
`docs/FullRealLifeCaseStudy/05_candidate_mods/branches/`.

### Status

`proved_by_filesystem_inventory`.

## Proposition 2: A Diagnostic `.mod` File Is Not Implementation Readiness

### Statement

No diagnostic `.mod` file in the portfolio should be treated as an implementation-ready BGS model.

### Proof

Implementation readiness requires at least:

- source parse and equation/variable count checks;
- reliable timing incidence;
- an admitted steady state;
- solution/determinacy diagnostics;
- OBC runtime semantics where relevant;
- data and measurement contract;
- likelihood/state-space readiness when used for estimation.

The current portfolio has branch reports, source files, static timing/source checks, and some
zero-placeholder residual smokes. It lacks admitted steady-state, determinacy, OBC runtime,
production data, and likelihood gates. Therefore implementation readiness is not established.

### Status

`proved_by_gate_absence`.

## Proposition 3: The Branches Encode Hypotheses

### Statement

The portfolio is best interpreted as a set of branch worlds for model-tree search.

### Evidence

The scorecards separate:

- bank-held versus aggregate C.77 worlds;
- YAML-minus versus paper-plus C.75 sign worlds;
- surrounding closure slice;
- real-side frontier expansions;
- household/YAML parity branch;
- OBC max/product/placeholder semantic fixtures.

### Status

`proved_by_scorecards`.

## Candidate Ranking

| Rank | Candidate | Use | Promotion limit |
| ---: | --- | --- | --- |
| 1 | `bgs-branch-iter07-b` | broadest source-backed YAML-parity diagnostic branch | not solved; unsupported residuals and no runtime gates |
| 2 | `bgs-branch-iter05-a` | financial/QE closure slice | real side reduced/exogenous |
| 3 | `bgs-branch-iter03-a` | dominant banking sign/world branch | no global closure/data/OBC gates |
| 4 | `bgs-branch-iter09-obc-*` | OBC semantic fixtures | no runtime OBC validation |
| 5 | `bgs-branch-iter06-c` | real-side frontier | primitive coefficient derivations incomplete |

## Implementation Implications

The next DynareMCP tool should expose a branch-promotion ladder. A branch should carry separate
badges for parse, count, timing, residual smoke, steady state, determinacy, OBC runtime, data
contract, and likelihood readiness. This prevents proxy diagnostics from silently becoming
promotion criteria.

## Forbidden Claims

This package forbids:

- "A diagnostic `.mod` file is an implementation-ready BGS model."
- "Zero-placeholder residual success is a steady state."
- "Source timing smoke is Dynare runtime validation."
- "The broadest branch is the corrected model."
- "The portfolio proves TFP or likelihood readiness."

## Chapter-Package Decision Before Critic Review

The Dynare candidate portfolio is a candidate for local admission as a diagnostic/tool-design
chapter package. It is not a candidate for implementation-ready model admission. Because this is
iteration 7 of 10, acceptance should continue Phase 10a rather than move to Phase 10.

