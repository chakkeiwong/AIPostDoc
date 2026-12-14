# Trial-2 Chapter Package Candidate: AI-Postdoc Tool-Design Closeout

Date: 2026-05-17
Dossier target: AI-postdoc controller and tool-design requirements
Target class: `chapter_package_candidate`
Objective class: `tool_design`
Iteration: Phase 10a Trial-2 substantive iteration 10 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package closes the Phase 10a Trial-2 iteration budget. It asks:

> What must be built so future agents behave like entrepreneurial forensic postdocs rather than
> auditors who stop after naming the next action?

The answer is:

1. Prompt instructions and governance notes are necessary but insufficient.
2. A research-tree controller with frontier nodes, iteration budget, and stop certificates is
   required.
3. Every `blocked` item must become a candidate-world family unless a true veto fires.
4. Claude review must inspect actual files under the correct target class.
5. The three MCPs need first-class operations for witnesses, derivations, branch diagnostics,
   synthesis, and chapter-package audits.

## Source Witnesses

See `source_witness_packet.md`. The key witnesses are:

- postdoc behavior template;
- forensic model tree search notes;
- process failure ledger;
- remedy/outcome ledger;
- blocked-versus-hypothesis clarification;
- Trial-2 accepted package closeouts.

## Proposition 1: Prompt-Only Continuation Is Insufficient

### Statement

Prompt text alone did not guarantee automatic continuation under a remaining iteration budget.

### Proof

The user authorized a ten-iteration Phase 10a loop. The agent identified a safe next move but
stopped after saying "next best move" instead of executing it. Therefore the loop-control mechanism
was not enforced by prompt text alone.

### Status

`proved_by_failure_record`.

## Proposition 2: A Stop Certificate Is Required

### Statement

An AI-postdoc controller should forbid final responses unless a valid stop certificate exists.

### Proof

In a bounded research loop, the relevant state is:

```text
frontier nodes, allowed actions, blocked actions, iterations used, iteration budget.
```

If frontier nodes remain, allowed actions exist, and budget remains, stopping is a control error.
A stop certificate makes the exception auditable: budget exhausted, frontier empty, permission or
safety veto, private/large evidence veto, unsupported-final-claim veto, or explicit user pause.

### Status

`proved_by_process_logic`.

## Proposition 3: Chapter Packages Are The Correct Intermediate Artifact

### Statement

The correct intermediate unit is a chapter package, not a log bundle and not a premature final PDF.

### Proof

Trial 1 produced a traceable but non-thesis-grade report. Trial 2 produced accepted narrow packages
only after each package had source witnesses, notation/status dictionaries, hypothesis worlds,
proof obligations, forbidden claims, and file-level Claude review. This demonstrates that the
chapter-package gate better aligns with the user's desired monograph standard.

### Status

`proved_by_trial_comparison`.

## Required Tool Operations

| Operation | Purpose |
| --- | --- |
| `run_research_tree_controller_tick` | choose and execute the next frontier node while budget remains |
| `write_stop_certificate` | prove why stopping is valid |
| `build_current_state_matrix` | replace stale acceptance matrices with current round-close status |
| `detect_stale_acceptance_matrix` | prevent old blocked/admitted states from controlling current decisions |
| `build_upstream_discharge_map` | turn blockers into research tasks tied to witnesses |
| `create_equation_witness_packet` | make PDF/page/code evidence auditable |
| `derive_standard_dsge_block` | produce primitive derivations and proof obligations |
| `create_diagnostic_dynare_branch` | create branch `.mod` instruments with explicit assumptions |
| `audit_chapter_package` | review actual files under the correct target class |
| `write_frontier_monograph_outline` | assemble only accepted packages and live blockers into a reader-facing outline |

## Final Phase 10a Trial-2 Decision

The iteration budget is now exhausted:

```text
iterations_used: 10
iteration_budget: 10
stop_certificate: budget_exhausted
```

This is a valid Phase 10a stop. It does not authorize Phase 10 final thesis assembly. The next
program decision should be one of:

- run a chapter-depth audit to decide whether a frontier monograph can be assembled from accepted
  packages;
- continue a new Phase 10a budget focused on full household/banking/real-side derivations;
- implement the AI-postdoc controller/tooling requirements.

## Forbidden Claims

This package forbids:

- "The final BGS thesis is ready."
- "The corrected model is admitted."
- "Prompting alone solves AI-postdoc behavior."
- "Claude acceptance under a narrow target is thesis-grade acceptance."
- "Budget exhausted means research complete."

## Chapter-Package Decision Before Critic Review

The tool-design closeout is a candidate for local admission as the final Phase 10a Trial-2 package.
If Claude accepts, Phase 10a can stop with `budget_exhausted`, while Phase 10 final assembly remains
blocked pending a separate chapter-depth audit.

