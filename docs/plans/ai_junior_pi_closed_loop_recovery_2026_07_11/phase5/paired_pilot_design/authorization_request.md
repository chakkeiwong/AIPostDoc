# Phase 5 Authorization Boundary

Date: 2026-07-13

Status: `NO_MODEL_ACTION_REQUESTED_F1_PREREQUISITE_FIRST`

## Current Decision

Do not authorize held-out task construction or paired-condition execution from
this file. The skeptical audit found a prerequisite defect: the accepted
physical controller is PR-01-specific, but the proposed suite requires `BR`,
`PP`, `RP`, and `MX` behavior. Constructing tasks before public-seed controller
and harness feasibility would consume those tasks during development.

The next safe action is local `F1` engineering and review on already public seed
fixtures. It may inspect and modify only local controller/harness code, tests,
plans, and disposable public-seed run roots. It may not spawn task constructors
or condition workers and may not contact a model/provider.

## Exact Missing Bindings For A Later F2 Request

After `F1` acceptance, a generated task-construction request must bind:

- accepted `F1` result and independent review hashes;
- controller, thin-wrapper, common harness, scorer, and condition-policy hashes;
- exact constructor role count and `fork_turns="none"` attestations;
- exact public source/input inventory and byte hashes;
- exact source-exclusion and leakage-audit contracts;
- exact constructor prompt and output schema hashes;
- exact evaluator public key or independently enforced custody surface;
- exact maximum model actions, follow-ups, input/output bytes, and wall time;
- retry, malformed-response, partial-output, and stop-after rules;
- disclosure statement for every byte leaving the root context;
- non-claims and permanent demotion rules.

Placeholder hashes or a generic approval such as “create the held-out suite”
are insufficient.

## Separate F6 Boundary

Even exact `F2` authority will authorize candidate-task construction only. It
will not authorize a single comparison-condition response. After task
commitment and the `F4` audit, `F6` requires another exact request binding all
task, anchor-commitment, randomization, condition, model-evidence, budget,
scorer, and adjudication artifacts.

## Non-Claims

This file is not authorization, not a request for current approval, not task
construction, not model execution, not a held-out packet, and not G4.
