# MS03 Primary Foundation Choice Micro-Step Contract

Micro-step ID: MS03

Product-level objective served: choose one teachable, source-grounded primary foundation for the
BGS benchmark path before any equation inventory, prose, or Snapshot 08 work proceeds.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_primary_foundation_choice.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `bgs_source_registry.md` | MS01 accepted | benchmark source IDs and technical locations |
| `bgs_code_registry.md` | MS02 accepted | code witness IDs and no-run caveats |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/selected_primary_foundation.md` | accepted substrate | inherited primary-foundation choice |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/primary_foundation_selection_review.md` | `ACCEPT_AS_SUBSTRATE` | prior primary-choice review |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/foundation_candidate_registry.md` | candidate substrate | candidate/extension roles |

## Output Contract

Output artifact: `bgs_primary_foundation_choice.md`

Intended reader/user: future AI-PostDoc agents and reviewers executing BGS benchmark equation,
notation, derivation, and exposition micro-steps.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A benchmark-local primary-foundation decision with exactly one primary foundation ID, mapped to
accepted source and code rows, with Sims-Wu, Smets-Wouters, and BGS explicitly classified as
extensions/project variation rather than composite primary foundations.
```

What this step does not certify:

- equation inventory acceptance;
- foundation prose readiness;
- BGS banking/QE correctness;
- local executable baseline;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | A choice without exactly one primary foundation leaves later prose composite and unfalsifiable. | yes |
| review acceptance under wrong target | A prior v2 review is substrate evidence, not automatic acceptance of this benchmark micro-step. | yes |
| audit metadata substituted for exposition | MS03 is substrate only and cannot authorize reader-facing prose. | yes |
| local BGS repair substituted for reusable AI-PostDoc capability | BGS remains project variation, not the foundation or product capability evidence. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review
```

Pass criteria:

- exactly one `benchmark_primary_foundation_id`;
- primary is a named source/model, not a family label;
- primary maps to accepted MS01 source rows and MS02 code rows;
- extension foundations are not treated as composite primary;
- BGS is project variation/benchmark fixture, not baseline;
- no local executable baseline, Snapshot 08 authorization, or product capability is claimed;
- next safe frontier is MS04 equation inventory.

Fail criteria:

- more than one primary foundation is selected;
- primary foundation is a vague family label;
- BGS/QE/banking material is promoted to baseline;
- source/code caveats from MS01/MS02 are hidden;
- the artifact authorizes prose or Snapshot 08.

Regression fixtures required: not required for MS03.

MCP/tool usage expected: local file inspection only; no pydsge, Dynare, clone/install, or long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS03 review; patch if valid rejection identifies ambiguity in primary choice or
extension boundaries.

Proceed to next step?

```text
no
```
