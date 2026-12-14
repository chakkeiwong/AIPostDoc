# MS01 Source Registry Micro-Step Contract

Micro-step ID: MS01

Product-level objective served: start the BGS benchmark path with a source registry grounded in
inspected technical locations, while preserving BGS as a benchmark fixture rather than the master
objective.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_source_registry.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry.md` | accepted substrate | inherited source rows and exact technical locations |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/canonical_source_registry_review.md` | `ACCEPT_AS_SUBSTRATE` | prior row-level review |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory.md` | accepted substrate with prose blocker | cross-check that source rows support later equation IDs |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/substrate_readiness_verdict.md` | substrate summary | confirms source registry is accepted but foundation prose remains blocked |
| `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf` | local source fixture | durable local BGS paper witness |

## Output Contract

Output artifact: `bgs_source_registry.md`

Intended reader/user: future AI-PostDoc agents and reviewers executing the BGS benchmark lane.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A benchmark-local source registry that inherits accepted source IDs, exact technical locations,
source roles, caveats, and non-claims from the v2 substrate, ready for MS02 code registry and MS03
foundation-choice work.
```

What this step does not certify:

- foundation prose readiness;
- BGS equation correctness;
- pydsge or Dynare execution;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | A registry with paper titles but no technical locations would not support later equation work. | yes |
| review acceptance under wrong target | A foundation-package review cannot certify this benchmark micro-step unless it checks the benchmark contract. | yes |
| audit metadata substituted for exposition | MS01 is audit substrate only and cannot authorize reader-facing prose. | yes |
| local BGS repair substituted for reusable AI-PostDoc capability | The registry labels BGS as project variation/benchmark fixture only. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review
```

Pass criteria:

- all source rows have stable `benchmark_source_id` and inherited `source_id`;
- all source rows cite exact technical locations;
- BGS is labeled project variation/benchmark fixture, not canonical baseline;
- source registry review caveats and non-claims are preserved;
- output points to the next safe micro-step only, not Snapshot 08.

Fail criteria:

- broad source-family summaries substitute for inspected technical locations;
- BGS is promoted to primary foundation;
- `/tmp` inspection caveats are hidden;
- source registry is used to authorize foundation prose or Snapshot 08;
- product capability is claimed.

Regression fixtures required: not required for MS01.

MCP/tool usage expected: local file inspection; no pydsge, no external clone/install, no long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS01 review; patch if valid rejection identifies missing rows or caveats.

Proceed to next step?

```text
no
```
