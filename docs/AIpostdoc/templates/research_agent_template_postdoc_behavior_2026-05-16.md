# Research Agent Template: Post-Doc Behavior Gap

Date: 2026-05-16
Pilot root: `/tmp/dynaremcp_bgs_real_test`
Context: BGS three-MCP real-life pilot, Phase 10a redesign

## Diagnosis

The first Phase 10a implementation improved governance but still behaved too much like an auditor.
It created a dossier gate, marked many dossiers blocked, and then stopped before doing enough
research. That is not close enough to the desired post-doc behavior.

Trial-1 failure lessons are consolidated in
`docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`.
The remedy/results record is consolidated in
`docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`.
Future agents should read that ledger before attempting another BGS-like or conference-paper
salvage run. The central lesson is that an accepted blocked dossier is not a thesis-grade research
artifact; it is only an auditable docket and should normally trigger more research and chapter
writing.

The desired agent is not merely a validator. It should act like an entrepreneurial forensic
researcher:

- notice a gap;
- build the best partial object available;
- form multiple hypotheses;
- derive candidate mathematical artifacts;
- collect public evidence when allowed;
- test hypotheses against paper, code, YAML, data, and literature witnesses;
- admit local propositions even when the parent chapter remains blocked;
- write down every assumption, failed world, surviving world, and tool lesson.

## Concrete Failure Mode Observed

The Phase 10a gate said:

- model atlas blocked;
- notation/timing blocked;
- household derivations blocked;
- real-side derivations blocked;
- banking derivations partially blocked;
- data/likelihood blocked.

But many of these should have triggered research behavior first:

- Candidate `.mod` files and branch scorecards are enough to create a branch-conditioned model
  atlas. The atlas may not certify the model, but it can and should exist.
- Notation and timing ambiguities should become tree nodes, not stop signs.
- Household, real-side, Calvo, banker, and measurement derivations are standard enough to attempt
  using MathDevMCP plus cited textbook/literature templates.
- Public evidence collection should run in post-doc mode when allowed, then be reported for review.

## Research-Agent Template Needed

We should create a reusable research-agent template or skill. It should instruct an agent to:

1. Restate the research-salvage objective and anti-drift boundary.
2. Convert every blocker into a research task.
3. Build the best partial artifact from existing evidence before asking for help.
4. Treat ambiguity as a hypothesis tree.
5. Use tools actively:
   - ResearchAssistant for source, citation, page crop, and literature packets;
   - MathDevMCP for primitive derivations, log-linearization, signs, residuals, and proofs;
   - DynareMCP for equation inventory, timing, branch `.mod` diagnostics, and implementation gates.
6. Attempt standard derivations before declaring `blocked_pending_derivation`.
7. Admit local propositions while keeping parent dossiers blocked when appropriate.
8. Maintain a decision ledger:
   - proved;
   - cited;
   - diagnostic;
   - conjecture;
   - review debt;
   - blocked after attempted research.
9. Write human-readable research notes, not just logs.
10. Stop only on true vetoes: unsafe execution, missing permissions, private evidence, destructive
    repo actions, unsupported overclaim risk, or genuine expert judgment after all safe research
    actions are exhausted.

## Proposed Template Sections

Each research-agent run should include:

- objective and anti-drift statement;
- current evidence inventory;
- branch-conditioned atlas or partial object;
- hypothesis/tree nodes;
- derivation plan;
- evidence-collection plan;
- tests and rejection criteria;
- proposition packets;
- local subclaim admission decisions;
- parent-dossier admission decision;
- tool-design lessons;
- next research queue.

## MCP/Skill Design Implications

This likely justifies a dedicated skill or MCP layer:

```text
ForensicResearchAgentSkill
```

or

```text
ResearchPostdocMCP
```

Core functions should include:

- `build_branch_conditioned_atlas`;
- `expand_ambiguity_to_hypothesis_tree`;
- `derive_standard_dsge_block`;
- `score_candidate_world_against_witnesses`;
- `write_proposition_packet`;
- `audit_local_subclaim_vs_parent_claim`;
- `convert_blocker_to_research_queue`;
- `detect_auditor_behavior_drift`.
- `run_research_tree_controller_tick`;
- `write_stop_certificate`.

## Concrete Tool Requirement Blocks

The Trial-1 experimental record converts these functions into testable requirements:
`docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`.

Each future AI-postdoc tool requirement should use this schema:

```text
operation_name:
purpose:
inputs:
outputs:
failure_modes:
claim_statuses_allowed:
regression_fixture:
promotion_gate_supported:
```

Initial required operations:

### `create_equation_witness_packet`

- Inputs: PDF path, page references, equation labels, optional manual crop coordinates.
- Outputs: rendered page images, equation crops, hashes, OCR alternatives, manual transcription
  slots, confidence labels.
- Failure modes: unreadable page, ambiguous crop, OCR conflict, missing page provenance.
- Regression fixture: BGS pages 49, 50, 54, 55, 56, and 57.
- Promotion gate supported: source witness gate.

### `expand_anomaly_to_world_tree`

- Inputs: problem card, competing witnesses, known conventions, allowed assumptions.
- Outputs: competing worlds, assumptions per world, tests, expected failure modes, rejected and
  surviving worlds.
- Failure modes: hidden assumption required, no discriminating test, unsafe external dependency.
- Regression fixture: C.75/C.76/C.77 and C.80 problem cards.
- Promotion gate supported: hypothesis tree gate.

### `derive_standard_dsge_block`

- Inputs: primitive objective/constraints, timing convention, variables, source witnesses.
- Outputs: derivation packet, proposition/proof obligations, equation mapping, unresolved
  assumptions.
- Failure modes: missing primitive, inconsistent timing, unresolved normalization, unsupported
  algebra step.
- Regression fixture: household C.52-C.57 and banking C.71/C.76.
- Promotion gate supported: primitive derivation gate.

### `create_diagnostic_dynare_branch`

- Inputs: branch assumptions, included/excluded equations, closures, parameters, witness support.
- Outputs: diagnostic `.mod`, symbol table, timing diagnostics, residual diagnostics where
  admissible, branch report.
- Failure modes: under-closed model, invented calibration, unsupported nonlinear construct,
  unverifiable steady state.
- Regression fixture: BGS branch iterations 6, 7, and 9.
- Promotion gate supported: diagnostic branch gate.

### `audit_chapter_package`

- Inputs: chapter draft, claim registry, source witness packets, derivation packets, branch
  diagnostics, critic target class.
- Outputs: accept/reject under thesis rubric, missing proof obligations, missing exposition,
  forbidden promotions.
- Failure modes: evidence docket mistaken for chapter, blocked dossier accepted under wrong target,
  unproved claim not demoted.
- Regression fixture: current blocked Phase 10 LaTeX dossier.
- Promotion gate supported: chapter package gate.

### `update_failure_remedy_outcome`

- Inputs: failure, phase, remedy, execution evidence, outcomes, tool implication.
- Outputs: live row with governance/research/tool-design outcomes and required next gate.
- Failure modes: missing execution evidence, no evaluation method, no Trial-2 change, prose-only
  lesson.
- Regression fixture: Trial-1 22-entry remedy ledger.
- Promotion gate supported: per-phase closure gate.

### `run_research_tree_controller_tick`

- Inputs: current frontier, iteration budget, permissions, active phase objective, witness ledgers,
  problem cards, branch scorecards, and previous reviewer vetoes.
- Outputs: selected node, expanded candidate worlds, tests attempted, tests blocked, updated scores,
  updated frontier, and next controller decision.
- Failure modes: frontier missing, budget missing, unsafe action requested, selected action not tied
  to the objective, repeated local-completion action with no research substance.
- Regression fixture: the Phase 10a mid-loop stop where "next best move: banking C.71/C.76" was
  reported instead of executed.
- Promotion gate supported: automatic-continuation gate.

### `write_stop_certificate`

- Inputs: frontier after a controller tick, iteration budget, executed actions, stop/veto rules,
  and user instructions.
- Outputs: formal decision: `continue`, `budget_exhausted`, `frontier_empty`,
  `permission_or_safety_veto`, `unsupported_final_claim_veto`, or `user_pause`.
- Failure modes: final response without certificate, certificate omits open safe nodes, certificate
  confuses "next best move" with a stop reason.
- Regression fixture: BGS Phase 10a Trial-2 recovery after the network crash.
- Promotion gate supported: phase-close gate.

## Updated Behavioral Law

Blocked is not a first response. Blocked is a conclusion after research effort.

If an agent sees a standard derivation, available candidate `.mod` files, available public evidence,
or a tractable hypothesis tree, it should work the problem. The principal investigator should see a
research memo with assumptions, proofs, tests, surviving worlds, rejected worlds, and next actions,
not a short list of blocked labels.

Additional Trial-2 law:

```text
Do not confuse governance acceptance with research success. If the target is thesis grade, a
reviewer acceptance scoped to "blocked dossier only" is a failed thesis gate, not a completed final
report.
```

## Controller Law For Research Continuation

Prompt text alone did not reliably change worker behavior. The agent still stopped after naming a
next useful research move. Future AI-postdoc runs therefore need an explicit controller object:

```text
frontier:
  - node_id:
    question:
    candidate_worlds:
    information_value:
    dependency_value:
    cost_risk:
    allowed_actions:
    blocked_actions:
    status:
iteration_budget:
iterations_used:
stop_certificate:
```

The controller, not the local worker, owns continuation. A local worker may recommend a node, but
it may not stop merely because it has identified one. If the budget remains and the frontier has an
allowed node, the next action is:

```text
execute_controller_tick
```

not:

```text
summarize_next_best_move_to_user
```

This is the closest practical analogue to Monte Carlo tree search for this setting. The controller
selects promising research nodes, expands hypothesis worlds, runs safe tests, updates scores, and
continues until a formal stop certificate exists.
