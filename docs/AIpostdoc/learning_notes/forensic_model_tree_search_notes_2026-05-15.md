# Forensic Model Tree Search Notes

Date: 2026-05-15
Pilot root: `/tmp/dynaremcp_bgs_real_test`

Review role: `learning_note`.

This note is a `learning_note` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It records the model-tree-search lesson and reusable tool-design requirements. It adopts the
canonical role-scoped review law, including the anti-degenerate-review rule, but it is not itself an
`execution_plan`. Reviewers should assess whether the lesson is faithful and useful; controller
completeness, status-transition tables, `.mod` portfolio governance, and stop-certificate mechanics
are `N/A-with-citation` here unless this note is explicitly promoted to an execution plan.

Reviews of this file must declare the target class `learning_note` or
`role_scoped_plan_governance`. Acceptance of this note is not acceptance of any execution plan,
thesis artifact, diagnostic `.mod`, or implementation readiness claim.

## Why The Workflow Must Change

The previous workflow was too linear:

```text
Phase 4 resolves enough -> Phase 5 builds Dynare -> later phases proceed.
```

That is too rigid for real bad-paper/bad-code research. A researcher usually does not wait until
everything is resolved before testing. Instead, the researcher constructs several plausible worlds,
tests small diagnostic prototypes, prunes impossible worlds, revises assumptions, and loops.

The right model is bounded forensic tree search.

## Tree Structure

The root question is:

```text
Is there a coherent useful economic mechanism worth salvaging?
```

Unresolved problem cards become tree nodes:

- C.80 OBC/ZLB semantics;
- C.76 banking net-worth law;
- C.56 household bond condition;
- Appendix A data semantics;
- closure and calibration choices.

Each node has candidate worlds:

- literal paper;
- derivation from primitives;
- YAML/code witness;
- standard literature;
- implementation shortcut;
- paper-error/code-bug candidate;
- parser/tool artifact.

A branch combines choices across nodes. Example:

```text
Branch A:
  shadow-rate OBC
  derived banker net-worth law
  C.56 specialized away
  formula-level measurement only

Branch B:
  literal paper max/ZLB
  literal C.76
  C.56 required
  Appendix A measurement

Branch C:
  shadow-rate OBC
  YAML banking law
  C.56 redundant
  YAML observable mapping
```

No branch is truth. A branch is a candidate forensic guess.

## Phase 4 Role

Phase 4 should formulate branches:

- select top problem cards;
- create 3-5 candidate branches;
- write assumptions, exclusions, closures, witness support, and expected diagnostics;
- define what would falsify each branch;
- prepare branches for Phase 5 diagnostic testing.

## Phase 5 Role

Phase 5 should test branches:

- generate `diagnostic_candidate_mod` files only for declared branches;
- run parse/symbol/timing/residual/steady-state diagnostics where allowed;
- score branches;
- prune failed branches;
- promote surviving branches only as surviving worlds;
- loop back to Phase 4 when diagnostics reveal missing assumptions.

A diagnostic `.mod` file is a microscope, not a product.

## Parallel Agents

When the user explicitly asks for parallel agents, branch testing is a natural parallel workload:

- each agent owns one branch or disjoint branch cluster;
- each agent writes to a separate branch directory;
- each agent reports assumptions, diagnostics, failures, and problem-card updates;
- no agent may merge its branch into the main model without audit.

This is a good use of agents because branches are independent enough to test in parallel, while the
parent orchestrator integrates scores and pruning decisions.

## New Tool Requirements

The three MCPs need support for model-tree search:

- branch-card schema;
- branch ledger;
- branch scorecard;
- problem-card to branch expansion;
- diagnostic candidate `.mod` generator;
- branch result merger;
- search budget controller;
- loop-back planner;
- anti-drift monitor.

This may justify a new MCP or skill:

```text
ForensicModelSearchMCP
```

Its job would be to coordinate witness ledgers, problem cards, branch generation, parallel branch
testing, scoring, pruning, and final decision packages.

## Key Guardrail

Tree search should make experimentation safer, not looser.

Allowed:

- generate diagnostic prototypes for declared branches;
- test and prune;
- loop back.

Forbidden:

- call a diagnostic branch the corrected model;
- hide branch assumptions;
- patch until a branch runs without updating the ledger;
- exceed branch/iteration budget without pruning;
- use branch success as proof that the paper/code is correct.

## Iteration 1 Learning

The first bounded branch iteration did not produce a diagnostic `.mod`, but it still produced useful
research-salvage evidence. This is important for tool design: a tree-search loop can improve the
frontier even when no branch is executable.

The key update was C.56. Earlier problem cards said no YAML counterpart existed. Static branch
search found a candidate counterpart in the approved YAML:

```text
~ pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

That changes the problem from "missing counterpart" to "candidate counterpart found, mapping needs
validation." A good ForensicModelSearch tool should automatically detect this kind of stale problem
card and trigger a narrow retest.

The branch outcomes were also useful:

- Branch A survived static evidence but is not executable without OBC and banking derivations.
- Branch B preserved the literal paper world but is blocked until primitive derivations are done.
- Branch C was pruned because it removed the QE/banking mechanism and therefore optimized for a
  clean artifact instead of the research question.

Tool implication: branch scoring must include research-salvage relevance, not only closure
feasibility. Otherwise agents will drift toward small runnable toys that do not answer the user's
actual question.

## Controller Failure: "Next Best Move" Is Not A Stop

Date: 2026-05-17

After the recovery run, the agent said the next best move was to continue Phase 10a on banking
C.71/C.76, but it stopped instead of executing the node. This is a distinct model-tree-search
failure. The problem was not lack of a next node; the problem was absence of an explicit search
controller that forbids stopping while safe, useful frontier nodes remain.

In tree-search language, the agent performed selection and then returned control before expansion,
simulation/test, and backpropagation. That is exactly the wrong behavior for a bounded research
loop.

Required rule:

```text
If selection identifies a safe frontier node and the iteration budget remains, execute the node.
Do not summarize it as a handoff.
```

The controller state should include:

- total iteration budget;
- iterations used;
- open frontier nodes;
- selected node;
- candidate worlds to expand;
- tests available under current permissions;
- stop certificate status.

Valid stop certificates are limited to:

- budget exhausted;
- frontier empty;
- all remaining nodes require new permissions/private evidence/external runtime/destructive action;
- all remaining nodes would force unsupported final claims;
- explicit user pause.

If none applies, the controller must continue.

## Post-Doc Mode Learning

The next continuation tested the revised rule that missing evidence and hidden assumptions should
not automatically stop the agent.

What worked:

- Bounded public evidence collection improved C.80. pydsge documentation supports reading YAML
  `constraint: r = rn` with `x_bar` as an OBC/max representation.
- Explicit assumption nodes made the hidden choices visible:
  - C.80 variable-role assumption;
  - C.56 C.55-style portfolio-adjustment mapping;
  - C.76 literal scaling, normalization scaling, and parser-layout alternatives.
- A tiny symbolic residual test repaired C.56: YAML line 35 is now a checked counterpart under the
  stated mapping.

What remains hard:

- C.76 is not solved by scoring or branch expansion. It needs a banker-balance-sheet derivation
  template and better page-layout equation reconstruction.
- A branch can become stronger without becoming executable. Branch A is stronger, but still not
  `.mod` ready because C.76 remains unresolved.

Tool implication:

The future ForensicModelSearch tool needs first-class objects for external evidence, assumption
nodes, and derivation task cards. These objects are what let the agent act like a post-doc rather
than a passive checker.

## MCTS-Style Governance Pivot: Node-Level Depth Beats Global Breadth

Date: 2026-05-18

The fifteen-node Phase 10a escalation was useful, but it showed that broad global budgets are still
too shallow. A single node such as "household C.52-C.57" or "banking C.75/C.77" is not one research
step; it is a tree of primitives, notation choices, witnesses, hypotheses, diagnostic artifacts,
and chapter gates.

The revised AI-postdoc controller should therefore behave more like a bounded best-first
Monte-Carlo-tree-search-inspired researcher:

```text
frontier_snapshot
-> select node by UCB-like score
-> run exactly 3 research-review rounds
-> admit, prune, expand, block, or requeue
-> backpropagate value and uncertainty
-> update frontier
-> continue or write a stop certificate
```

The selection score is not a claim of truth. It is a research-priority heuristic:

```text
selection_score =
  thesis_value
  + exploration_weight * uncertainty
  + dependency_unlock
  + implementation_unlock
  - cost
  - overclaim_risk
```

Each selected node must run exactly three substantive rounds unless a `true_veto`,
`requires_human_decision`, or `scope_invalid` certificate is written:

1. evidence and hypothesis construction;
2. derivation and diagnostic testing;
3. dossier/chapter packet writing plus critic review.

No selected node may be admitted, blocked, expanded, pruned, or requeued before round 3 unless the
early-stop certificate proves `true_veto`, `requires_human_decision`, or `scope_invalid`. Safe
admissible child nodes force `expanded` or `requeued_with_updated_score`, not terminal blocking.

Controller status-transition taxonomy:

| Current status | Allowed next status | Forbidden shortcut |
| --- | --- | --- |
| `frontier` | `selected` | final answer without controller selection |
| `selected` | `round_1_running` | immediate admit, block, prune, expand, or requeue |
| `round_1_running` | `round_1_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | parent disposition or final answer |
| `round_1_complete` | `round_2_running` | terminal disposition without certified early stop |
| `round_2_running` | `round_2_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | parent disposition or final answer |
| `round_2_complete` | `round_3_running` | terminal disposition without certified early stop |
| `round_3_running` | `round_3_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer without disposition |
| `round_3_complete` | `admitted_local`, `admitted_chapter_package`, `expanded`, `pruned`, `blocked_after_research_attempts`, `requeued_with_updated_score` | unclassified stop |
| `expanded` | child nodes added to `frontier` and ancestor/backpropagation updated | terminal block while safe child research exists |
| `pruned` | ancestor/backpropagation updated | pruning without evidence, algebra, diagnostic, or overclaim proof |
| `blocked_after_research_attempts` | ancestor/backpropagation updated | blocked status without three rounds or certified early stop |
| `true_veto`, `requires_human_decision`, `scope_invalid` | stop certificate or human decision docket | silent continuation or unsupported final claim |

Allowed transitions are:

```text
frontier -> selected -> round_1_complete -> round_2_complete -> round_3_complete ->
admitted_local | admitted_chapter_package | expanded | pruned |
blocked_after_research_attempts | requeued_with_updated_score
```

Early terminal transitions are allowed only to `true_veto`, `requires_human_decision`, or
`scope_invalid`. Stop certificates must enumerate every queued frontier node and provisional child
node with disposition proof and citation lines.

A valid frontier-wide stop or final-review certificate must use this row schema:

| Required row field | Meaning |
| --- | --- |
| `node_id` | Stable identifier for the queued frontier node or provisional child. |
| `parent_id` | Parent node, or `root` for root/frontier seeds. |
| `depth` | Depth in the research tree. |
| `status` | Current allowed controller status; `scope_invalid` is a certified early-stop status, not an informal label. |
| `rounds_used` | Completed research-review rounds; must be 3 unless `true_veto`, `requires_human_decision`, or `scope_invalid` is certified. |
| `disposition_proof` | Evidence-backed proof for admission, expansion, pruning, blocking, requeue, veto, human decision, or scope-invalid status. |
| `citation_lines` | Exact file/page/line/artifact citations supporting the disposition proof. |
| `.mod_required` | Whether the node touches implementation status, model closure, Dynare diagnostics, or `.mod` portfolio work. |
| `.mod_artifact_or_certificate` | Diagnostic `.mod` path, ranked portfolio row, no-mod certificate, or reason the node is not `.mod`-relevant. |

Omitting any queued frontier node or provisional child from this table is an automatic governance
reject. Generic statements such as "no next step remains" are insufficient unless the row-level
frontier proof accounts for all nodes.

## Diagnostic `.mod` Portfolio Pivot

Date: 2026-05-18

The earlier workflow sometimes behaved as if unresolved final correctness meant no `.mod` file
should be created. That is wrong for forensic macro research. A Dynare `.mod` file can be a
diagnostic hypothesis artifact. It does not need to be a final corrected model to be useful.

The revised rule is:

```text
If a selected node is implementation-relevant and sufficiently specified, create and rank a
diagnostic `.mod` candidate or write a no-mod certificate.
```

Each candidate must be tied to an explicit hypothesis world and ranked by:

- completeness;
- soundness;
- diagnostic performance;
- uncertainty;
- overclaim risk.

Possible statuses include:

- `diagnostic_hypothesis_artifact`;
- `weak_diagnostic_candidate`;
- `reduced_candidate`;
- `source_parity_candidate`;
- `prototype_candidate`;
- `implementation_ready_candidate`;
- `blocked_no_honest_candidate`.

Uncertainty lowers the rank; it does not by itself block exploration. The controller artifact should
cite the `.mod` path, no-mod certificate, or reason the selected node is not `.mod`-relevant.

Artifact classes remain separate. A documented candidate model is not a corrected model and does
not imply a diagnostic `.mod` exists; a diagnostic `.mod` candidate is not an implementation-ready
`.mod`; an implementation-ready `.mod` is not a thesis-grade report; a `partial_thesis_candidate`
is not a `thesis_grade_candidate`.

Implementation-ready `.mod` is a distinct gated class:

- It requires a selected-node disposition plus a branch implementation review, not merely a
  syntactic diagnostic candidate.
- Required evidence includes closure, symbol/equation consistency, timing consistency, explicit
  assumptions and normalizations, required branch diagnostics, and a hidden-assumption audit.
- A diagnostic candidate with unresolved closure, untested steady-state/residual behavior, or
  undocumented wedges/calibrations must remain diagnostic even when it is useful for research.
- The controller must record the diagnostic candidate path, implementation-ready evidence path, or
  no-mod certificate in the frontier table at node disposition. Promotion by final prose is
  forbidden.

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One explicit hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth committing to the candidate-model portfolio. | Corrected model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, TFP readiness, or final paper-error claim. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One explicit hypothesis world has a syntactic/testable Dynare representation under stated assumptions, included/excluded equations, and available safe diagnostics. | Corrected model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | A diagnostic candidate also passes branch-specific implementation gates for closure, timing, assumptions, normalizations, diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | Reader-facing synthesis exists with proved/cited/diagnostic claims, explicit conjectures, competing worlds, blocked claims, and next tests. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | Complete chapter package gates pass for every substantive chapter, and final thesis-grade critic review accepts the label with source citations, derivations, proposition/proof packets, claim-status labels, implementation implications, and frontier/stop-proof coverage. | Production runtime, data, likelihood, or TFP claims unless separately proven; it is not implied by a documented candidate model, partial thesis candidate, diagnostic `.mod`, implementation-ready `.mod`, blocked dossier, or Claude acceptance of a narrower label. | `thesis_grade_candidate` |

This matrix is binding for the tree-search notes themselves. A future agent may not promote a
documented candidate model to corrected-model or diagnostic `.mod` status, a diagnostic `.mod` to
implementation-ready status, a partial synthesis to thesis grade, or any artifact to
production/runtime/data/TFP readiness without the required review target and gate evidence.

For the `thesis_grade_candidate` target, complete chapter package gates mean the package required for
each substantive chapter is present and accepted: model background, notation, assumptions,
equation derivation, proposition/proof or cited theorem, evidence citations, competing hypotheses,
rejected worlds, implementation implications, and explicit unresolved-risk treatment. Partial
coverage, log-bundle quality, or a good diagnostic branch is not enough.

Self-review compliance contract:

These forensic model-tree-search notes are a learning-note governance template. Any review or closure
of this file must include a file-level compliance row with exactly these columns: file, tree
controller present, mandatory 3-round node budget, UCB/scoring present, status transitions present,
no pre-round-3 shortcut path remains, `.mod` portfolio governance present, stop
certificate/frontier proof present, artifact-class distinction present, verdict, and citation lines.
The row must cite the local sections that define MCTS controller selection, node budget, status
transitions, frontier proof, `.mod` portfolio governance, artifact classes, and thesis-grade chapter
package gates. This notes file cannot be accepted by summary-level review alone.


## C.76/C.77 Derivation Pass Learning

Date: 2026-05-15T14:12:00+08:00

The C.76 pass is a good example of why the workflow must behave like a forensic post-doc rather than a linear implementer. A major apparent contradiction, `gamma*theta` versus `theta/gamma`, disappeared after rendering the PDF page and inspecting the equation layout. The correct lesson is not that the paper is clean or the YAML is right; it is that parser artifacts must be branch-tested before they become mathematical conclusions.

The active problem shifted from C.76 to C.77. Paper C.77 uses bank-held asset deviations, while YAML line 68 uses aggregate `k` and `b`. This is exactly the kind of cross-world puzzle that should become a tree node:

- paper-bank-held world;
- YAML aggregate-alias world;
- implementation-shortcut world;
- paper/code error world only after the first three fail.

Two diagnostic `.mod` files were useful as microscopes. They did not solve the model; they exposed the symbol and timing consequences of two branch choices. That is a good pattern for a future ForensicModelSearchMCP: generate small diagnostic instruments, score them, and loop back without overclaiming.

Tool-design implications:

- ResearchAssistant should auto-render equation pages when OCR/text extraction creates algebraically consequential differences.
- MathDevMCP should have a banker-net-worth template split into old-banker law, new-banker entry, and aggregation/market-clearing closure.
- DynareMCP should offer retained source-only model IR artifacts and should align Python version support with actual code APIs.


## C.77 Market-Clearing Closure Learning

Date: 2026-05-15T14:25:00+08:00

The market-clearing pass shows why the agent should not stop when a branch needs hidden economic assumptions. The assumption can be written down and tested. Here the hidden assumption was whether aggregate asset variables `k` and `b` can stand in for bank-held variables `kb` and `bb` in the new-banker entry law.

The test is decisive for branch ranking, though not for final paper/code blame. Market clearing implies that aggregate variables include household and central-bank/QE holdings. Therefore YAML line 68 is generically different from paper C.77 unless restrictive alias conditions hold. This strengthens the paper-bank-held primitive branch and turns the YAML aggregate expression into a special-case or implementation-shortcut candidate.

Tool-design implication: the model-tree-search tool should automatically create "alias world" and "market-clearing world" tests whenever one witness replaces sectoral variables with aggregate variables.


## C.75 SDF Sign Derivation Learning

Date: 2026-05-15T20:29:29+08:00

The C.75 pass shows how the agent should handle a sign conflict without freezing or overclaiming. The paper/extracted equation appears to have a positive lagged deposit-rate term, while YAML has a negative term. Earlier algebra showed the same-sign mapping fails by `2*OM*rd`, but that alone did not say which world to prefer.

The primitive text gave the useful clue: `Lambda_t/Lambda_{t-1} * R^d_t = 1`. Under standard log deviations, that product identity implies the household-SDF component is `-r^d_t`. This supports the YAML-minus sign world while preserving the paper-plus sign as review debt.

Tool-design implications:

- MathDevMCP should automatically recognize product identities and derive log-linear sign implications.
- ResearchAssistant should automatically schedule visual equation-crop review when a derived sign conflicts with the extracted paper text.
- The model-tree-search orchestrator needs a `review_debt` branch state. This lets exploration continue while preventing final correction claims.
- DynareMCP diagnostic branches are good microscopes for sign-world comparison, but parser/timing success is only diagnostic evidence.

The broader lesson is that a real forensic workflow should demote weak worlds rather than delete them. Deletion loses learning signal; demotion keeps the research tree honest.

## Iteration 4 Closure-Gap Learning

Date: 2026-05-15T21:00:25+08:00

The banking branch passed source diagnostics, but closure analysis showed that
C.69-C.77 is not a standalone model. It expands into household portfolio shares,
asset-market/QE clearing, fiscal/bond pricing, real-side return equations,
policy/OBC semantics, shock processes, and eventually measurement contracts.

The useful correction was symbol classification: lamb_b should be treated as a
steady parafunc parameter, not an endogenous state. This kind of diagnostic drift
is exactly why branch generators need an automatic witness-fidelity audit before
scoring branches.

Tool-design implication: future tools should generate a closure block-expansion
graph before attempting a final .mod file. Successful parse/timing/residual smoke
is evidence about a microscope, not evidence that a DSGE model is closed.

## Iteration 5 Surrounding-Closure Slice Learning

Date: 2026-05-15T21:20:00+08:00

The tree-search workflow made useful progress by changing "blocked" into an
explicit driver contract. A witnessed financial/policy closure slice can be
represented as a 31-equation diagnostic branch if q, rk, Pi, y_gap, u, and g are
treated as exogenous drivers.

This is a good tool-design pattern: when full closure is too large, the agent
should create a closure slice with declared boundary variables, then test source
coherence and timing. The slice must stay labeled as diagnostic. Otherwise the
agent will drift into calling a useful microscope a prototype.

New DynareMCP gap: the bounded residual evaluator parses source/timing for AR(2)
two-lag equations but cannot evaluate x(-2) residuals. This should be fixed
before using residual smoke as a broad generated-branch gate.

## Iteration 6 Real-Side Frontier Learning

Date: 2026-05-15T23:05:00+08:00

The useful pattern is now clearer. When a branch is blocked by exogenous driver
contracts, the agent should not stop. It should ask which source-backed equations
replace those drivers, insert them in bounded slices, and record the new boundary
variables created by that insertion. This produces a closure frontier rather than
a binary blocked/unblocked status.

Iteration 6 shows why this should be an MCP/tool feature. A branch generator
should:

- identify boundary drivers;
- search source witnesses for equations determining those variables;
- propose branch slices by closure layer;
- keep new boundaries explicit;
- run source/timing/equation-count/residual diagnostics;
- update problem cards and branch ledgers automatically.

Tool gap: DynareMCP residual output uses global `partial` status when only two
known AR(2) equations fail, while the useful evidence is that all other equations
evaluate at zero. The residual schema should expose `ok_count`,
`unsupported_count`, and equation-local failures directly.

## Iteration 7 Source-Parity Learning

Date: 2026-05-16T00:05:00+08:00

Iteration 7 taught a concrete model-tree-search rule: broad branches should be
balanced by source-backed helper definitions, not by adding arbitrary boundary
equations. When the agent first added flexible household/resource equations, the
branch became overdetermined. Adding the YAML helper definitions and removing an
artificial `qf` boundary identity restored 75/75 source parity.

Tool requirement: a branch generator should compute a source-parity frontier
automatically: declared variables, included equations, missing helper equations,
extra boundary identities, and source-backed add/remove suggestions.

## Iteration 8 OBC And Data Gate Learning

Date: 2026-05-15T22:21:54+08:00

Iteration 8 shows how the agent should behave after a broad branch reaches source parity. More
equation expansion is lower value. The next frontier is semantic and empirical: can the OBC mechanism
actually be represented and tested, and can the data pipeline be made explicit enough for likelihood
work?

The OBC gate produced a useful mathematical artifact: `r=max(x_bar,rn)` as a complementarity
system. This is enough for branch reasoning but not runtime validation. The data gate produced a
source-series contract from Appendix A and YAML, but actual rows and missingness remain untested.

Tool-design lesson: the future orchestration tool needs gate selection logic. Once source parity is
reached, it should pivot automatically to semantics/runtime/data gates rather than keep growing the
branch.

## Safe-Action Queue Learning

Date: 2026-05-16T01:51:04+08:00

The post-Iteration-8 stop exposed an orchestration bug. The report said the next best move was
either an OBC runtime fixture, actual data/script semantics inspection, or tool-design harvesting.
That was phrased like a choice for the principal investigator, but it was not a real decision point:
the actions are safe, useful, and non-mutually-exclusive under the pilot rules.

New rule: a false fork is not a stop. When several next actions are compatible, the agent should
create a bounded action queue, rank it by dependency order and information value, execute each
allowed item, and update ledgers after each item. In this case the natural queue would be:

1. run or design the cheapest OBC/complementarity runtime fixture that does not require external
   code;
2. inspect actual data/script semantics only within approved local/public evidence boundaries, or
   record the exact permission boundary if row-level data needs a new approval;
3. harvest the MCP/tool-design requirements learned from both gates.

Human intervention is needed only if the queue items become mutually exclusive economic
commitments, require new permissions, require cloning/installing/external runtime/large data, or
would force a claim stronger than the evidence supports.

## Iteration 9 Queue Execution Learning

Date: 2026-05-16T01:51:04+08:00

The safe-action queue produced more information than a human-choice stop would have. The OBC gate
showed three distinct representations with different failure modes: literal max fails closed,
product-zero arithmetic is testable but incomplete without inequalities, and `r=rn` is a runtime
placeholder that fails the constrained regime as a standalone equation.

The data gate showed that a final author estimation dataset can often be inspected safely even when
raw-source reproduction remains gated. This creates a useful intermediate data-contract state:
final dataset observed, transform pipeline witnessed, transform parity unreproduced.

## Scored Frontier Learning: High Value Requires Uncertainty

Date: 2026-05-19

The post-overnight discussion clarified an important MCTS design choice for an AI postdoc. A branch
is not high value merely because it is central, easy, or already familiar. In a forensic research
tree, high value must include epistemic frontier value: underexplored areas, multiple surviving
worlds, stale but important nodes, new evidence types, and branches that can prune several
downstream hypotheses.

The controller should therefore use ordinal scoring rather than pretending to have precise
probabilities. Each selected node should record `0-3` scores for thesis value, chapter completion
impact, dependency unlock, `.mod` candidate unlock, uncertainty reduction, evidence availability,
expected cost, overclaim risk, and local completion risk. It should also record a capped exploration
bonus built from underexplored-node, world-count, stale-node, novelty, and expected-pruning-power
subscores. The final selection score should add a UCB-like term using parent visits and node visits.

This is not cosmetic. Without an uncertainty bonus, the agent tends to drill repeatedly into the
same tractable area and call that progress. Without exploitation terms, the agent can wander among
novel but low-value details. The intended behavior is balanced: exploit branches that can close
chapters or promote/demote `.mod` candidates, but reserve real budget for uncertain branches that
might change the shape of the tree.

New governance rule: no chapter/problem family should consume more than 40 percent of a serious run
without a concentration certificate; at least 25 percent of ticks should target safe underexplored
nodes with plausible chapter value; every five ticks the frontier should be recomputed and at least
one exploration pick should be made unless all such nodes are unsafe. Budget exhaustion is not
frontier exhaustion. A serious BGS overnight run should use about 100 controller ticks and end with
`budget_exhausted_frontier_open` if safe high-value nodes remain.

Tool-design implication: the future orchestrator needs a machine-readable frontier scorecard
schema. The schema should require the ordinal score fields, one-sentence justification per field,
visit counts, UCB bonus, concentration-cap accounting, exploration-pick accounting, and stop
certificate status. This turns "be entrepreneurial" into auditable controller behavior.

## Valid Ticks Must Produce Research Artifacts

Date: 2026-05-19

The UCB100 trial revealed that a large nominal budget is not enough. A controller can spend a
`100`-tick budget in a few pages if it treats "tick" as an accounting label rather than a research
act. The concrete failure pattern was:

```text
20 selected nodes * 5 summarized rounds = nominal 100 ticks
```

This is not a serious 100-tick research run. A forensic model-tree-search agent must not count a
round, a node summary, a scorecard, or a stop certificate as a research tick unless it creates or
materially updates an artifact that changes what we know.

The corresponding AI-postdoc rule is:

- a valid tick creates or materially updates a source witness packet, primitive derivation,
  proposition/proof packet, MathDevMCP result, diagnostic `.mod` artifact, no-mod certificate,
  badge result, hypothesis-world ledger, chapter section, data contract, or executable tool
  requirement;
- a valid tick must record what evidence, derivation, claim status, chapter readiness, `.mod`
  badge, hypothesis-world ranking, or tool requirement changed;
- if none of those deltas changed, the tick is invalid, even if the prose is clear and the final
  label is honest;
- a serious 100-tick run should normally choose at most five primary nodes and go deep, up to about
  20 valid artifact-producing ticks each, unless a breadth certificate justifies wider exploration;
- a broad summary over many nodes is a `thin_synthesis_batch`, not `serious_research_run`;
- if time or context runs out before the valid-tick ledger supports the claimed budget, the correct
  stop state is `budget_not_honestly_spent`.

This lesson matters because "entrepreneurial postdoc" behavior is not the same as producing many
well-labeled notes. The agent must do work that changes the research frontier: derive a candidate,
find a witness, test a branch, demote a claim, promote a diagnostic badge, split a hypothesis
world, or build a chapter section that a reader can actually learn from.

Tool-design implication: the research controller needs a `valid_tick_ledger` schema and an audit
that refuses fake budget accounting. The audit should fail a run that claims 100 ticks from
summarized node reports unless it can identify 100 artifact-producing rows with nonempty research
deltas and cited artifact paths.

## Serious Budgets Count Research Operations, Not Packet Rows

Date: 2026-05-19

The UCB150 trial revealed the next loophole. Requiring "valid ticks" with artifact paths and
nonempty deltas stopped pure controller arithmetic, but it did not stop packet-row substitution:

```text
6 node artifact packets * 25 packet rows = nominal 150 valid ticks
```

This can be an honest artifact ledger and still fail as a serious postdoc run. A six-hour research
budget should correspond to sustained operations: reading sources, comparing witnesses, deriving
equations, checking proof obligations, attempting diagnostics, writing chapter sections, reviewing
and revising claims, and harvesting tool requirements. It should not be satisfied by slicing a
compact packet into many rows.

The revised controller distinction is:

- a `tick_row` is a record inside an artifact ledger;
- a `research_operation` is the budget unit for serious runs;
- a packet may contain many tick rows, but it counts as one operation unless the rows are backed by
  distinct operation ids with separate evidence/proof/diagnostic/chapter work.

A valid research operation must say:

```text
operation_id:
selected_node:
operation_type:
research_question:
started_at_or_elapsed:
sources_or_tools_used:
work_performed:
artifact_paths:
tick_rows_supported:
claim_status_delta:
chapter_readiness_delta:
mod_badge_delta:
hypothesis_world_delta:
tool_requirement_delta:
review_target:
why_this_is_sustained_research:
```

The review target for serious overnight work must include `research_depth_and_duration` or
`postdoc_substance`. A critic should reject a run that is neatly labeled but not proportional to
the declared budget. If the run ends quickly or the operation manifest is thin, the honest labels
are:

- `atomized_packet_batch`;
- `substance_shortfall`;
- `budget_not_honestly_spent`.

This is not an instruction to waste time. Wall-clock duration alone proves nothing. The point is
that declared serious budgets must buy sustained intellectual work, and that work must leave a
trail a future researcher can inspect.

## Budget Not Honestly Spent Is Not A Valid Final Stop When Frontier Is Open

Date: 2026-05-19

The first research-operation-budget run exposed the next control-loop failure. The run produced 34
valid operations and useful artifacts, and Claude accepted the operation quality. That was progress
over fake ticks and packet-row substitution. But the declared budget was 150 operations and safe
frontier nodes remained open.

The agent wrote an honest stop certificate:

```text
budget_not_honestly_spent_with_substantive_partial_progress
```

This was truthful but operationally wrong. In a bounded tree search, truthful under-spend is not a
terminal success state. It is a controller failure unless a true stop condition exists.

The missing invariant is:

```text
if valid_operations_completed < declared_operation_budget
and safe_frontier_open
and not catastrophic_blocker
and not explicit_user_pause:
    continue_search()
```

`budget_not_honestly_spent` is allowed only as:

- a crash/recovery checkpoint;
- an internal failure state;
- a human-requested interim synthesis label;
- a supervisor-escalation state.

It is not a normal final answer.

This is the key distinction:

```text
honest label != valid stop
```

Tree-search controller implication:

- The stop certificate must be validated by controller state, not just written.
- A final response requires `controller_stop_validity = valid`.
- A stop certificate with unspent budget and open safe frontier must be marked
  `invalid_premature_under_spend`.
- Claude review must include `controller_stop_validity`, not only artifact quality or honest
  labeling.
- "Next frontier" rows are queue entries to execute, not suggestions to hand back to the user.

Regression fixture:

```yaml
declared_operation_budget: 150
valid_operations_completed: 34
safe_frontier_open: true
safe_frontier_nodes:
  - CH-BANK-C75-SOURCE-ADJUDICATION
  - CH-REAL-CALVO-COEFFICIENT-DERIVATION-01
  - CH-DATA-OBSERVATION-MATRIX-01
catastrophic_blocker: false
explicit_user_pause: false
claimed_stop_class: budget_not_honestly_spent
expected_validator_result: invalid_premature_under_spend
required_next_action: continue_search
```

This fixture should fail any future AI-postdoc controller that tries to close the run merely
because it honestly admitted the budget was not spent.

## Stop Reasonableness And Master-Program Drift Are First-Class Controller States

Date: 2026-05-19

The next design lesson is that a tree-search agent must validate the reasonableness of stopping and
the intention of its current action. It is not enough to produce a truthful label, a complete
ledger, or a Claude-accepted artifact.

Before any stop, handoff, Phase 10 synthesis, or final answer, the controller should ask:

```text
If I were not allowed to stop, what concrete safe operation would I execute next?
```

If the answer is a real operation that would add any of the following, the stop is invalid:

- chapter-package readiness;
- source evidence or derivation;
- hypothesis-world pruning or ranking;
- diagnostic `.mod` badge evidence;
- executable MCP/tool-design requirement.

The default is therefore:

```text
stopping_is_invalid_until_proven_valid
```

Every controller interval also needs a master-drift audit:

```yaml
master_goal:
current_node:
current_activity:
artifact_created_or_updated:
target_chapter:
chapter_readiness_delta:
mod_badge_delta:
hypothesis_pruning_delta:
tool_design_delta:
same_node_repetition_count:
local_completion_risk:
log_compilation_risk:
reason_this_serves_master_program:
drift_verdict:
required_controller_action:
```

Allowed controller actions are:

```text
continue_current_node
split_node
switch_to_higher_value_node
valid_stop
```

The following are not valid controller actions by themselves:

- write a nicer stop certificate;
- summarize the next best move;
- accept honest under-spend;
- polish a local dossier;
- assemble Phase 10 because a label is honest.

Claude review should include the target class:

```text
controller_stop_validity_and_master_drift
```

That review target asks whether the agent's decision to stop, continue, split, switch, or synthesize
is aligned with the master program, not merely whether the artifact is well labeled.

## Reasonable Candidate Models Are Documentation Commitments

Date: 2026-05-19

The tree-search objective is not always to find one final valid model. In a forensic research
program, the honest output may be a portfolio of reasonable candidate models: explicit hypothesis
worlds that are coherent enough to document, compare, and test further.

A reasonable candidate model is weaker than a corrected model but stronger than an interesting
hypothesis. It may still fail implementation, data, likelihood, OBC runtime, or thesis-grade gates.
It earns documentation when the branch has:

- declared scope and equation inventory;
- explicit assumptions, timing, units, normalizations, convention choices, and closures;
- no known unresolved internal contradiction in signs, timing, identities, dimensions, accounting,
  or declared closures;
- source/witness map for each core equation or block;
- competing worlds and rejected worlds with reasons;
- known blockers, uncertainty, and forbidden claims;
- diagnostic `.mod` candidate, no-mod certificate, or not-`.mod`-relevant disposition;
- next-test ladder;
- falsification or pruning rule.

The controller may commit a branch to documentation as `documented_candidate_model` when further
safe exploration is unlikely to change the branch's current label, ranking, or claim boundary, and
all remaining uncertainties have been converted into explicit child tests, tool requirements, or
human-decision dockets.

This is not a stop for the whole research program. It is a stop for one branch at its current
claim boundary. The frontier can remain open with other candidate models, deeper child tests, or
tool implementation work.

Claude review target:

```text
documented_candidate_model
```

This target accepts only the candidate-model documentation decision. It does not certify a
corrected model, diagnostic `.mod`, implementation-ready `.mod`, partial thesis candidate,
thesis-grade report, production likelihood, TFP readiness, or final paper-error claim.

## Thesis Trajectory Checkpoints Prevent Local Search Drift

Date: 2026-05-20

The Stopguard300 run exposed a new tree-search failure. A node frontier can make real progress,
yet the thesis artifact can remain weak. In MCTS language, the rollout improved local node values
but failed to backpropagate enough value into the root objective: a self-contained academic
monograph.

The controller must therefore treat the current best thesis-shaped LaTeX document as a live state,
not as an end-of-run formatting product. Every 50 valid research operations, it should produce a
`thesis_snapshot_NN`:

- update the current best thesis-shaped `.tex`;
- compile a PDF;
- record which chapters improved;
- record which claims changed support status;
- record which thesis-blocking gaps remain;
- run a critic review target `thesis_trajectory_review`;
- feed the verdict back into node scoring.

The checkpoint question is:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

The answer must affect the tree:

- branches that improve the thesis draft or close named thesis-blocking gaps gain value;
- branches that only produce local artifacts lose value unless they create exact child work needed
  for the thesis;
- two consecutive weak thesis snapshots force score-policy reconsideration, splitting, switching,
  or pruning.

This is different from a stop certificate. It is a trajectory control. Its job is to prevent the
agent from discovering too late that a successful research batch has not become a thesis.
