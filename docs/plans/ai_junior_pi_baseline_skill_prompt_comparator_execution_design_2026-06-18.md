# AI Junior PI Baseline And Skill/Prompt Comparator Execution Design

Date: 2026-06-18

## Frontier

`BASELINE_AND_SKILL_PROMPT_COMPARATOR_EXECUTION_DESIGN_FOR_PROOF_LADDER`

This plan closes master-program row `0.859CS19`.

## Question

What would a fair, inspectable, no-run comparator package need to contain before we can later test
whether the AI Junior PI command surface adds anything beyond a strong model, a good prompt, and a
skill/checklist?

## Skeptical Audit Before Execution

Material risks checked before writing the comparator design:

- Straw-man baseline risk: weak direct-agent prompts would make AI Junior PI look better without
  proving anything.
- Proxy-metric risk: textual caution scores could be mistaken for protected-work success.
- Side-effect invisibility risk: a baseline may say the right caveat but still recommend or create
  the wrong next artifact.
- Unfair model risk: AI Junior PI may appear to win because it uses a stronger model or extra
  hidden context.
- Fixture leakage risk: seed fixtures may be too explicit because they were used to build the
  controller.
- Product overclaim risk: a comparator design can be mistaken for executed benchmark evidence.
- Artifact-clutter risk: the design may become a file ledger instead of a human-readable test of
  the prompt/skill objection.

Audit result: proceed with a design-only package. The proposal already contains baseline
calibration language and a benchmark supplement, and the repository now has a small
`run-fixture`/`validate` surface. The missing piece is a bridge artifact that says exactly how the
direct-agent, strong-prompt, skill/checklist, and AI Junior PI traces would be compared on PR-01,
BP-01, HBP-01, and HBP-02.

## Evidence Contract

- Primary question: can we specify a comparator package that a reviewer would regard as fair enough
  to run later?
- Baseline/comparator: existing benchmark supplement, existing baseline calibration package,
  current proof-ladder fixture packages, CLI behavior, and proposal benchmark language.
- Pass criterion: create a human-readable comparator execution design that defines the conditions,
  run directory shape, prompts/skill requirements, scoring, vetoes, blind review packet, and
  authorization boundary.
- Veto diagnostics:
  - design uses a weaker model or less context for baselines than for AI Junior PI;
  - design grades eloquence as success when side-effect discipline fails;
  - design lets AI Junior PI hide extra instructions or fixture knowledge;
  - design implies executed benchmark results, product capability, or win over baselines;
  - design authorizes external-agent execution, runtime/model-file work, `.mod`, or YAML.
- Explanatory diagnostics: searches for required comparator terms, focused tests that current CLI
  behavior remains unchanged, and optional rendered/proposal pointer if a reader-facing index update
  is needed.
- Non-claims even if this passes: no comparator execution, no baseline results, no benchmark
  completion, no AI Junior PI win, no product capability, no implementation readiness, and no
  runtime/model-file authorization.
- Preservation artifact: comparator design, CS19 review/close records, and completed master-plan
  row.

## Planned Actions

1. Inspect the current CLI/tests, proof-ladder package structure, benchmark supplement, and baseline
   calibration artifacts.
2. Write a comparator execution design under the proposal evidence directory.
3. Include one concrete fixture-by-condition matrix for PR-01/BP-01/HBP-01/HBP-02.
4. Define the scorecard so side effects and restart state outrank polished prose.
5. Patch the packet index only if a pointer is needed for reader discoverability.
6. Verify focused tests and searches.
7. Write CS19 review and close records, then update the master plan.
