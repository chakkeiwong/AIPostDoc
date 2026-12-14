# BGS Overnight MCTS Controller Plan

Date: 2026-05-18
Target class: `research_process_test`
Controller: role-scoped MCTS/tree-search governance

## Evidence Contract

Scientific/process question: after the accepted `partial_thesis_candidate_v1`, can the
AI-postdoc workflow continue without human interruption by selecting the highest-value frontier
nodes, running three substantive research-review rounds per node, updating the frontier, and
preserving honest output labels?

Baseline:

- `docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1.tex`
- `docs/FullRealLifeCaseStudy/10_final_latex/partial_candidate_review/phase10_stop_certificate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_15node_execution/node_execution_matrix.md`
- `docs/plans/reviews/bgs_mcts_tree_search_governance_revision/role_scoped_final_convergence_report.md`

Primary process criterion:

- Each selected node adds thesis-useful research substance: derivation, hypothesis-world ranking,
  diagnostic gate design, source/measurement contract, `.mod` promotion evidence, or precise
  no-promotion certificate.

Primary artifact criterion:

- The run produces a valid stop certificate and either an updated partial-thesis candidate plan or
  an updated candidate artifact whose label is honest under the Phase 10 output ladder.

Veto diagnostics:

- any claim of corrected BGS model, paper-error certainty, production Dynare readiness,
  implementation-ready `.mod`, likelihood/filter readiness, TFP readiness, or posterior/HMC
  readiness without gates;
- any selected node admitted, blocked, pruned, expanded, or requeued before three rounds without a
  `true_veto`, `requires_human_decision`, or `scope_invalid` certificate;
- any blocker documented without safe hypothesis/derivation/test attempts;
- any drift into pydsge debugging, source-code edits, package installs, cloning, destructive
  commands, or log compilation.

Explanatory diagnostics:

- artifact counts, static source checks, citation completeness, local algebra checks, and Claude
  reviewer comments.

What will not be concluded even if this run passes:

- no final corrected BGS model;
- no thesis-grade monograph;
- no definitive paper typo or code bug;
- no production `.mod`;
- no validated likelihood/filter/TFP implementation.

Artifact preservation:

- controller records under
  `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/`;
- plan/review records under
  `docs/plans/reviews/bgs_overnight_mcts_2026_05_18/`.

## Frontier Selection

The Phase 10 stop certificate names six next blockers. This run treats each as a research node and
uses equal weights except where noted:

```text
selection_score =
  thesis_value
  + uncertainty
  + dependency_unlock
  + implementation_unlock
  - cost
  - overclaim_risk
```

| Node | Research question | thesis_value | uncertainty | dependency_unlock | implementation_unlock | cost | overclaim_risk | score | Selection |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| ON-HH-01 | Full household primitive derivation and C.57 source-world discharge | 5 | 5 | 5 | 3 | 3 | 4 | 11 | 1 |
| ON-BANK-01 | C.75 settlement/sign and C.77 entry-law derivation | 5 | 5 | 5 | 4 | 3 | 4 | 12 | 2 |
| ON-REAL-01 | Investment and Calvo coefficient derivation packets | 4 | 4 | 4 | 3 | 3 | 3 | 9 | 3 |
| ON-OBC-01 | Typed OBC runtime fixture | 4 | 4 | 4 | 5 | 2 | 3 | 12 | 4 |
| ON-DATA-01 | Raw-source data parity and measurement covariance contract | 5 | 4 | 5 | 5 | 3 | 3 | 13 | 5 |
| ON-DYN-01 | Branch-specific steady-state/determinacy gates for leading `.mod` candidates | 5 | 4 | 5 | 5 | 3 | 4 | 12 | 6 |

Ordering note: ON-HH-01 is selected first despite a slightly lower score because household/C.57 is
the highest-value mathematical narrative blocker and is repeatedly named first in the Phase 10 stop
certificate. ON-DATA-01 and ON-DYN-01 have high implementation unlock but depend on preserving
mathematical claim fences from earlier nodes.

## Node Round Contract

Each selected node gets exactly three rounds unless a catastrophic blocker fires:

1. evidence and hypothesis construction;
2. derivation/diagnostic analysis;
3. dossier packet, disposition, and critic-ready self-audit.

Allowed dispositions after round 3:

- `admitted_local`;
- `admitted_partial_input`;
- `expanded`;
- `pruned`;
- `blocked_after_research_attempts`;
- `requeued_with_updated_score`.

## Stop Certificate Criteria

This run may stop only when:

- all six declared nodes receive a round-3 disposition;
- a catastrophic blocker from the user prompt fires;
- all remaining frontier nodes are unsafe, out of scope, private/large evidence dependent, or would
  require unsupported final claims.

The expected non-catastrophic stop is:

```text
overnight_budget_exhausted_with_six_node_disposition
```
