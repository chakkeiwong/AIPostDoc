# MS04 Source Equation Inventory Micro-Step Contract

Micro-step ID: MS04

Product-level objective served: inventory source equations and technical claims against the
accepted BGS benchmark primary foundation before notation, derivation, model reconstruction,
reader-facing exposition, or Snapshot 08 work proceeds.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_source_equation_inventory.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `bgs_source_registry.md` | MS01 accepted | benchmark source IDs and exact technical locations |
| `bgs_code_registry.md` | MS02 accepted | benchmark code source/block IDs and no-run caveats |
| `bgs_primary_foundation_choice.md` | MS03 accepted | benchmark primary foundation and extension roles |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory.md` | accepted substrate with prose blocker | inherited equation inventory |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_equation_inventory_review.md` | `ACCEPT_AS_SUBSTRATE_WITH_PROSE_BLOCKER` | prior equation inventory review |

## Output Contract

Output artifact: `bgs_source_equation_inventory.md`

Intended reader/user: future AI-PostDoc agents and reviewers executing notation, derivation,
model-reconstruction, and audit-grounding micro-steps for the BGS benchmark lane.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A benchmark-local equation inventory with stable benchmark equation IDs, inherited source equation
IDs, exact source locations, benchmark source IDs, benchmark primary foundation ID, notation IDs,
derivation obligation IDs, code alignment IDs or certificates, and extension-gap IDs where
applicable.
```

What this step does not certify:

- notation contract acceptance;
- derivation completion;
- model reconstruction;
- foundation prose readiness;
- BGS equation correctness;
- local code execution;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | An inventory without exact source locations and IDs cannot support later derivation/audit work. | yes |
| review acceptance under wrong target | A prior v2 review is substrate evidence, not automatic acceptance of this benchmark micro-step. | yes |
| audit metadata substituted for exposition | MS04 is audit substrate only and cannot authorize reader-facing prose. | yes |
| local BGS repair substituted for reusable AI-PostDoc capability | BGS rows remain project mappings/gaps and cannot certify product capability. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review or audit_grounding_review
```

Pass criteria:

- all rows have stable `benchmark_source_equation_id` and inherited `source_equation_id`;
- all rows map to benchmark source IDs and `BGS-PF-001`;
- all rows include exact source locations;
- all rows include notation IDs and derivation obligation IDs;
- code-relevant rows have benchmark code-block IDs or explicit no-code/caveat text;
- primary, extension, and BGS project rows remain separated;
- prose blockers and derivation debt are preserved;
- next safe frontier is MS05 notation contract, not Snapshot 08.

Fail criteria:

- broad claims replace exact source locations;
- inherited IDs are dropped;
- BGS rows are treated as proof of corrected BGS model;
- code/citation caveats from MS01/MS02 are hidden;
- derivation obligations are treated as completed;
- the artifact authorizes prose or Snapshot 08.

Regression fixtures required: not required for MS04.

MCP/tool usage expected: local file inspection only; no pydsge, Dynare, clone/install, or long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS04 review; patch if valid rejection identifies missing IDs, locations,
caveats, or row-role separation.

Proceed to next step?

```text
no
```
