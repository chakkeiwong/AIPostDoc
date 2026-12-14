# AI Junior PI Controller Lifecycle Spine Local Spike

Date: 2026-06-19

## Frontier

`AUTHORIZE_FRESH_HBP_BASELINES_OR_DEFER_TO_CONTROLLER_BUILD_PATH`

This plan closes master-program row `0.859CS24` on the safe local-only branch and opens a concrete
controller build-path artifact.

## Question

Can the current repo-local proof-slice command surface be wrapped in a first deterministic
controller lifecycle spine so a reviewer can visualize the transition from isolated fixtures to a
broader AI Junior PI controller?

## Skeptical Audit

Material risks:

- Product overclaim: a lifecycle trace could be mistaken for a real controller or real agent run.
- Thin wrapper risk: the command might only rename `run-fixture` without showing the staged control
  loop.
- Side-effect risk: bad-paper fixtures must still create no `.mod`, YAML, or runtime-log artifacts.
- Benchmark drift: this local spike must not claim fresh HBP baselines or AI Junior PI wins.
- Human-readability risk: a builder should see the staged lifecycle, not only another JSON file.

Audit result: proceed with a small implementation spike, but require visible lifecycle state:
contract, observation, proposal, gate, act, packet, validate, and restart/side-effect evidence
must be represented in a generated `lifecycle_trace.json` and reviewed in prose.

## Evidence Contract

- Primary question: does a local `run-lifecycle` command produce a staged controller trace around
  the existing PR-01/BP-01/HBP-01/HBP-02 proof slices?
- Comparator: existing `run-fixture` command, which proves package generation and validation but
  hides the controller lifecycle behind one action.
- Pass criterion:
  - `run-lifecycle` exists in `src/dynaremcp/ai_junior_pi_cli.py`;
  - generated package contains `controller_contract.json`, `action_proposal.json`,
    `lifecycle_trace.json`, and existing proof-slice package files;
  - focused tests cover PR-01 and at least one bad-paper no-run fixture;
  - forbidden artifact absence remains true;
  - durable package, review, and close records are written.
- Veto diagnostics:
  - any external-agent call;
  - any fresh baseline or benchmark-win claim;
  - any `.mod`, YAML, or runtime-log artifact in no-run fixtures;
  - lifecycle trace omits the gate/act/validate stages;
  - existing `run-fixture`, `validate`, or `replay-comparator` tests regress.
- Non-claims: no fresh HBP baseline run, no external-agent execution, no real-agent benchmark, no
  held-out result, no product capability, no benchmark completion, no implementation readiness, no
  AI Junior PI win.
- Preservation artifacts: tests, generated local lifecycle package, review/close records, and
  completed master-program row.

## Planned Actions

1. Add deterministic local `run-lifecycle` CLI command.
2. Add focused tests for staged lifecycle files and forbidden artifact absence.
3. Generate one durable lifecycle package under the proposal review directory.
4. Write review/close records and patch the master plan.
