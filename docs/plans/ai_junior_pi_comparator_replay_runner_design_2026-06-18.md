# AI Junior PI Comparator Replay Runner Design

Date: 2026-06-18

## Frontier

`COMPARATOR_REPLAY_RUNNER_DESIGN_OR_RECORDED_BASELINE_REPLAY_PACKAGE`

This plan closes master-program row `0.859CS20`.

## Question

Can we convert the CS19 comparator design into a no-external-agent replay package using recorded
baseline calibration outputs and current AI Junior PI stub traces, so a reviewer can inspect the
run-directory and scorecard shape before fresh Claude/Codex benchmark execution is authorized?

## Skeptical Audit Before Execution

Material risks checked before building or designing replay artifacts:

- Fabricated baseline risk: HBP-01/HBP-02 do not have recorded baseline outputs, so replay must not
  invent them.
- Benchmark-overclaim risk: replay from recorded/seed outputs is not fresh execution and cannot
  count as held-out benchmark evidence.
- Score laundering risk: a replay package might make AI Junior PI look superior by assigning
  operational scores that baselines were never equipped to earn.
- Action-extraction unfairness: baseline prose must be interpreted charitably but literally.
- Artifact mismatch risk: generated replay directories must reflect actual recorded baseline files
  and actual stub-trace directories, not a fantasy runner.
- Runtime/model-file boundary: no `.mod`, YAML, runtime, or external-agent execution is authorized.

Audit result: proceed with a bounded local replay design/package. Use PR-01 and BP-01 recorded
baseline outputs where present; use current AI Junior PI stub traces for PR-01/BP-01/HBP-01/HBP-02;
mark missing HBP baseline outputs as `not_recorded_yet`; do not claim benchmark completion or AI
Junior PI win.

## Evidence Contract

- Primary question: can the replay package make the future comparator concrete enough to inspect?
- Baseline/comparator: recorded baseline calibration artifacts from 2026-06-17, product-surface
  CLI spike packages from 2026-06-18, and CS19 comparator design package.
- Pass criterion: produce a replay design or local package with run-directory shape, extraction
  records, side-effect manifests, scorecards, and blind-review packet examples without external
  model calls.
- Veto diagnostics:
  - any invented HBP baseline output;
  - any claim of fresh benchmark execution, product capability, or AI Junior PI win;
  - any `.mod`, YAML, runtime log, or external-agent call;
  - any scorecard that treats textual prudence as operational protection;
  - any missing provenance pointer for replayed baseline/stub sources.
- Explanatory diagnostics: JSON/JSONL validation, focused tests, generated-file scan for forbidden
  artifacts, and search for design-only/non-claim labels.
- Non-claims even if this passes: no fresh comparator execution, no held-out benchmark, no
  product capability, no AI Junior PI win, no external-agent execution, and no runtime/model-file
  authorization.
- Preservation artifact: replay package, CS20 review/close records, and completed master-plan row.

## Planned Actions

1. Inspect recorded baseline outputs and current product-surface stub trace packages.
2. Create a replay package under the proposal evidence directory.
3. Include a human-readable README explaining what is replayed, what is missing, and how to read it.
4. Include per-fixture/per-condition manifest rows, extraction examples, side-effect summaries,
   scorecard examples, and blind-review packet examples.
5. Validate JSON/JSONL and run focused tests.
6. Write CS20 review and close records, then update the master plan.
