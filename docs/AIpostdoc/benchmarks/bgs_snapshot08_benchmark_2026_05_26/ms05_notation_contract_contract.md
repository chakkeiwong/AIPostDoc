# MS05 Notation Contract Micro-Step Contract

Micro-step ID: MS05

Product-level objective served: establish source-grounded benchmark notation after the accepted
source-equation inventory and before derivation, model reconstruction, reader-facing exposition, or
Snapshot 08 work proceeds.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_notation_contract.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `bgs_source_registry.md` | MS01 accepted | benchmark source IDs |
| `bgs_code_registry.md` | MS02 accepted | benchmark code IDs and no-run caveats |
| `bgs_primary_foundation_choice.md` | MS03 accepted | single benchmark primary foundation `BGS-PF-001` |
| `bgs_source_equation_inventory.md` | MS04 accepted after retry | benchmark equation IDs and referenced notation IDs |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_grounded_notation_contract.md` | accepted substrate with prose blocker | inherited notation rows |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/notation_provenance_review.md` | `ACCEPT_AS_SUBSTRATE_WITH_PROSE_BLOCKER` | prior notation review |

## Output Contract

Output artifact: `bgs_notation_contract.md`

Intended reader/user: future AI-PostDoc agents and reviewers executing derivation, model
reconstruction, audit-grounding, and reader-facing exposition micro-steps for the BGS benchmark
lane.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A benchmark-local notation contract that preserves inherited NOT IDs, maps every notation row to
benchmark source IDs and benchmark source-equation IDs, names source-specific symbol differences,
flags gross/log/net/timing/project-specific ambiguities, and keeps prose blocked until derivation
and reader-facing gates pass.
```

What this step does not certify:

- derivation completion;
- model reconstruction;
- foundation prose readiness;
- equation correctness;
- code execution or executable alignment;
- BGS correctness;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Default And Assumption Audit

| material choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Preserve `NOT-001` through `NOT-042` IDs | inherited v2 notation contract and accepted MS04 inventory | MS04 already references these IDs; renumbering would break traceability | silent mismatch between equation inventory and notation contract | check all MS04 notation IDs resolve in MS05 | reviewed substrate choice |
| Map `SRC-*` to `BGS-SRC-*` and `SEQ-*` to `BGS-SEQ-*` | accepted MS01/MS04 benchmark ID bridges | keeps benchmark lane local while preserving inherited provenance | treating inherited v2 acceptance as current acceptance | live MS05 review checks benchmark-local rows | baseline mapping |
| Keep first allowed TeX location blocked | inherited notation review and Snapshot authorization rule | notation substrate is not reader-facing prose | metadata/audit substrate used as prose permission | prose blocker and next frontier check | reviewed default |
| Use source-specific gross/log/net notation rather than one unified convention | inherited notation rows and MS04 equation caveats | GI paper, OccBin code, Sims-Wu, SW, and BGS use different units/timing | false equation equivalence or wrong lower-bound conversion | review checks NOT-005, NOT-007, NOT-014, NOT-031 | reviewed default |
| Treat BGS notation as project mapping, not baseline | accepted MS03 primary-foundation choice | BGS is benchmark target and cannot be its own canonical foundation | local BGS repair displaces reusable controller benchmark | review checks row roles and non-claims | reviewed default |

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| notation file exists but IDs do not resolve to MS04 rows | later derivation and audit work cannot trace symbols to sources | yes |
| inherited notation review treated as current benchmark acceptance | skips benchmark-local review loop | yes |
| symbols normalized across gross/log/net systems without derivation | would create false equation equivalence | yes |
| notation acceptance treated as derivation completion | notation is not proof | yes |
| notation acceptance used to authorize prose or Snapshot 08 | Snapshot 08 requires later gates | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review or audit_grounding_review
```

Pass criteria:

- all notation rows have stable inherited `notation_id` values referenced by MS04;
- all notation rows map to benchmark source IDs;
- all notation rows map to benchmark source-equation IDs or exact benchmark source locations;
- source-specific symbol differences and renamings are preserved;
- gross/log/net/timing ambiguities are explicitly flagged;
- primary, extension, and project-specific notation roles remain separated;
- all MS04 notation IDs resolve in this contract;
- inherited notation review remains substrate-only evidence;
- next safe frontier is MS06 derivation ledger, not prose or Snapshot 08.

Fail criteria:

- any MS04 `NOT-*` ID is missing from `bgs_notation_contract.md`;
- inherited `SRC-*`/`SEQ-*` IDs are used without benchmark-local bridges;
- source-specific notational conflicts are flattened without derivation;
- BGS banking/QE/H2M notation is promoted to primary baseline;
- notation acceptance is treated as derivation completion, equation correctness, executable
  alignment, foundation prose readiness, Snapshot 08 authorization, or product capability.

Regression fixtures required: not required for MS05.

MCP/tool usage expected: local file inspection only; no pydsge, Dynare, clone/install, or long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS05 review; patch if valid rejection identifies missing IDs, unresolved MS04
notation references, collapsed notation roles, or missing ambiguity/caveat fields.

Proceed to next step?

```text
no
```
