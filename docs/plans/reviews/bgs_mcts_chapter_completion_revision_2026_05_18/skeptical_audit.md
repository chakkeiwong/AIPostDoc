# Skeptical Audit: Overnight MCTS Governance Failure Mode

Date: 2026-05-18
Target class: `plan_governance`
Scope: governance-only audit after `overnight_mcts_2026_05_18`

## Audit Question

Did the accepted overnight MCTS execution prove that the BGS AI-postdoc process is now sufficient
for thesis-grade research output?

Answer: no. It proved a narrower and useful fact: the node-level MCTS execution can obey
role-scoped governance. It did not prove chapter-package completion, thesis-grade research
substance, `.mod` promotion readiness, or tool-design closure.

## Evidence Read

- `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/overnight_report.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/stop_certificate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/frontier_snapshot_after_run.md`
- `docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1_overnight_mcts_addendum.md`
- `docs/plans/reviews/bgs_overnight_mcts_2026_05_18/claude_role_scoped_review.md`

## Finding 1: Role-Scoped Success Did Not Equal Thesis-Grade Success

Claude accepted the overnight execution because each selected node ran three rounds, kept claims
honest, and created child nodes. That is a valid `node_execution` acceptance. It is not a
`chapter_package`, `mod_candidate_promotion`, or `final_thesis_artifact` acceptance.

Failure mode:

```text
node_execution_ACCEPT -> mistakenly felt like global research progress
```

Required governance repair:

```text
Target-class acceptance cannot cross levels.
```

## Finding 2: Node Completion Substituted For Chapter Completion

The run produced six good node dossiers. It did not force any chapter package to pass the full
chapter package gate: model background, notation table, assumptions, derivations,
proposition/proof packet, witness citations, competing worlds, rejected worlds, implementation
implications, `.mod` implications, critic history, and next tests.

Failure mode:

```text
all selected nodes disposed -> valid stop certificate
but chapter remains incomplete
```

Required governance repair:

```text
The MCTS objective function must optimize chapter-package readiness, not node disposition count.
```

## Finding 3: Child-Node Expansion Lacked Depth Pressure

The overnight run correctly created child nodes such as `ON-DYN-01a-STEADY-STATE-GATE`,
`ON-BANK-01a-SETTLEMENT-CONVENTION`, and `ON-REAL-01a-INVESTMENT-FOC`. But the controller stopped
after the declared six-node budget instead of recursively selecting high-value children toward
chapter acceptance.

That stop was valid for the declared overnight run, but the broader governance still needs to make
safe high-value child nodes inherit a local budget and continue until one of:

- chapter package acceptance;
- maximum declared depth;
- true veto;
- no safe admissible child remains.

## Finding 4: Diagnostic `.mod` Portfolio Was Not Tied Tightly Enough To Promotion Gates

The Dynare node admitted a diagnostic portfolio: 17 branch reports and 14 `.mod` files, with zero
implementation-ready candidates. This is useful. But the next-step gates remain child nodes rather
than mandatory promotion work packages:

- steady state;
- determinacy;
- OBC runtime;
- data contract;
- likelihood readiness.

Required governance repair:

```text
Every implementation-relevant chapter node must create either:
  1. diagnostic `.mod` candidate implications;
  2. promotion-gate work packages with badge status;
  3. or a no-mod certificate.
```

## Finding 5: Tool Gaps Were Recorded But Not Converted Into Executable Requirements

The overnight report lists tool gaps:

- MathDevMCP substitution maps;
- typed complementarity schema;
- DynareMCP branch-promotion badges;
- DataMCP/data-contract skill;
- orchestrator no-new-mod decision.

These are still mostly prose backlog items. For an AI-postdoc tool-design pilot, every failure
should become a requirement with:

- owner MCP or skill;
- schema/API need;
- motivating failure;
- proposed acceptance test;
- linked case-study fixture.

## Finding 6: Phase 10 Still Risks Mechanical Assembly From Node Artifacts

The addendum was honest and useful, but it is not a thesis chapter. The next plan must ensure Phase
10 never treats node dossiers, frontier snapshots, or accepted role-scoped execution as sufficient
main-text material unless they are rewritten into chapter packages with scholarly exposition.

## Skeptical Conclusion

The overnight MCTS revision fixed the previous "stop after next best move" failure. It did not yet
fix the "good node dossiers but no accepted chapter" failure.

The next governance revision must add a **chapter completion controller**:

```text
MCTS node results -> chapter readiness backpropagation -> recursive child-node budget ->
chapter_package_candidate -> chapter_package review -> accepted chapter or precise blocked chapter.
```

No future execution should be considered successful merely because selected nodes were disposed
honestly. The success object is chapter-package progress.
