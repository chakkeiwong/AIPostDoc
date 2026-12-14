# Research Salvage Objective And Anti-Drift Notes

Date: 2026-05-15
Pilot root: `/tmp/dynaremcp_bgs_real_test`

## Context

The user clarified the true professional setting for this work:

- In macro-finance and related research, many potentially interesting papers arrive with bad
  exposition, questionable derivations, incomplete appendices, fragile or non-running code, and
  undocumented data choices.
- The expert task is often not to replicate the original artifact. The task is to decide whether
  there is one useful idea worth salvaging, then reconstruct the clean minimum model needed to
  evaluate that idea.
- The BGS pilot should therefore be treated as a real-life experiment in tool design, not as a
  BGS-specific paper/code repair project.

## Research-Salvage Objective

The objective for the three-MCP system should be:

> Given unreliable research artifacts, determine whether there is a coherent and useful economic
> idea inside; reconstruct the minimum mathematically defensible model; formulate tests that
> distinguish competing interpretations; build a small diagnostic prototype only if a coherent world
> survives; and produce a decision package for whether to discard, salvage, or continue.

The decision package should answer:

- Is there a useful idea here?
- What is the clean version of the idea?
- Which parts of the paper/code are unreliable?
- What mathematical object replaces or clarifies the broken artifact?
- What tests support or reject each candidate world?
- Is a minimal Dynare/TFP prototype justified?
- Is more expert time justified?

## Forensic Problem Resolution

Whenever the agent encounters a problem, it should not merely stop, patch locally, or ask what the
author intended. It should work the issue like a forensic detective:

1. Record the anomaly and provenance.
2. Classify the layer: paper, parser, notation, derivation, timing, normalization, data, code,
   Dynare, TFP, or orchestration.
3. Form competing worlds: literal paper, derivation-from-primitives, code/YAML, standard literature,
   implementation shortcut, parser/tool artifact, paper-error candidate, code-bug candidate.
4. Derive the relevant mathematical artifact from primitives where possible.
5. Formulate tests: algebra, dimensions, timing, steady state, log-linearization, closure,
   literature comparison, data contract, Dynare diagnostics, or TFP shape/likelihood checks.
6. Run only tests allowed by the current phase scope.
7. Reject only the tested world/mapping.
8. Promote surviving worlds only with explicit evidence.
9. Record what evidence or tool capability is missing.
10. Add a learning note when the friction reveals a reusable tool-design need.

## Anti-Drift Rule

Codex and other agents tend to optimize locally. This pilot needs a persistent guardrail:

- Do not turn the work into fixing BGS.
- Do not turn the work into debugging pydsge.
- Do not force a Dynare prototype before the reconstructed world is closed.
- Do not make a clean-looking note by hiding unresolved problems.
- Do not treat a successful parser/code/Dynare outcome as truth.
- Do not ask for human input before exhausting allowed forensic steps.

Every phase should start and end by answering:

- What did this phase teach us about whether a useful idea can be reconstructed?
- What did this phase teach us about ResearchAssistant, MathDevMCP, DynareMCP, orchestration,
  prompts, schemas, skills, or future MCPs?
- What is the next forensic action, not merely the next local implementation action?

## Tool-Design Consequences

The three current MCPs are useful but insufficient. The work points toward additional capabilities:

- shared witness ledger,
- shared problem-card schema,
- world/hypothesis ledger,
- derivation-from-primitives templates,
- automatic test planner,
- data semantics tool,
- prototype-readiness gate,
- anti-drift orchestration layer,
- guidebook/prompt skill pack for real-life paper/code salvage.

The most important future tool may be an orchestration MCP or skill that keeps the whole workflow
aligned with the research-salvage objective.

## Plan Changes Made

The master program and subplans were updated to include:

- research-salvage objective,
- anti-drift principle,
- forensic problem-resolution loop,
- problem-card schema,
- phase-level requirements to update problem cards,
- Phase 9 requirements for an anti-drift report and guidebook fragment.

These changes are intended to make future overnight or resumed agents remember the bigger picture.

## Safe-Action Queue Update

Date: 2026-05-16T01:51:04+08:00

The anti-drift rule needs one more default: do not convert compatible next actions into a user
decision. If the agent can safely do A, B, and C, it should queue A, B, and C. Asking the user to
choose is appropriate only when the actions are mutually exclusive, require new permission, require
unsafe execution, or would produce unsupported claims.

This matters for entrepreneurial forensic research because real-life salvage work is not a linear
pipeline. A good post-doc explores several safe frontiers, keeps evidence separate from
interpretation, and reports back with a ranked decision package.
