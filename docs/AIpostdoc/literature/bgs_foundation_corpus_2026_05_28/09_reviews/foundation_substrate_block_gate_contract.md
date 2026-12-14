# Foundation Substrate Block Gate Contract

Date: 2026-05-30
Gate ID: `foundation_substrate_block_gate`

Product-level objective served: aggregate MS01-MS06 after Step 0 and decide whether the foundation
substrate can support model reconstruction or reader-facing foundation/literature prose.

Benchmark lane: BGS foundation corpus rerun, current corpus
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`.

Artifact under construction: `foundation_substrate_block_gate.md`

Layer classification:

```text
review_artifact
```

Foundation substrate block role:

```text
foundation_substrate_block_gate
```

Progress-bearing status:

```text
non_progress_blocked_substrate_gate
```

Certification scope:

```text
blocked_substrate_gate
```

Blocked downstream targets until `FULL_FOUNDATION_SUBSTRATE_ACCEPTED`:

```text
literature_review_prose
foundation_prose
model_reconstruction
thesis_synthesis
Snapshot_authorization
executable_validation
benchmark_completion_claim
product_capability_claim
```

Required next frontier:

```text
MS04_MS06_DELTA_EXPANSION_TO_100_200_SOURCE_GROUNDED_NON_PADDING_UNITS
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `canonical_source_registry.md` | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | source substrate |
| `executable_code_registry.md` | `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | code/no-run substrate |
| `selected_primary_foundation.md` | `MS03_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | primary foundation choice |
| `source_equation_inventory.md` | `MS04_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | equation inventory |
| `source_grounded_notation_contract.md` | `MS05_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | notation provenance |
| `derivation_obligation_ledger.md` | `MS06_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | derivation obligations |

## Output Contract

Output artifact:

```text
foundation_substrate_block_gate.md
```

Intended reader/user: future AI-PostDoc agents, reviewers, and the PI deciding the next safe
frontier.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
An aggregate PASS/BLOCK decision for MS01-MS06 that either returns FULL_FOUNDATION_SUBSTRATE_ACCEPTED
or records a precise bounded insufficiency certificate denying downstream prose/model/executable
progress.
```

What this step does not certify when blocked:

- literature review;
- foundation prose;
- model reconstruction;
- executable validation;
- thesis synthesis;
- Snapshot authorization;
- benchmark completion;
- product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| local MS01-MS06 acceptances aggregated into progress | Gate can block despite all local prerequisites passing. | yes |
| 68-unit substrate treated as full 100-200 package | Gate records bounded insufficiency. | yes |
| summarized/extension/method rows used as primary prose | Gate uses 28/68 derivation-ready count and blocks prose. | yes |
| static/no-run alignment treated as executable validation | Gate denies executable validation. | yes |
| narrow Claude acceptance used as thesis/product certification | Gate explicitly denies thesis/product/benchmark certification. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_step0_foundation_substrate_block_gate_review
```

Pass criteria for this blocked gate:

- first-line Claude verdict is `ACCEPT`;
- gate inspects all MS01-MS06 accepted local prerequisite artifacts;
- gate explicitly does not return `FULL_FOUNDATION_SUBSTRATE_ACCEPTED`;
- gate records a precise insufficiency certificate;
- gate blocks downstream literature review, foundation prose, model reconstruction, Snapshot,
  executable validation, benchmark completion, and product capability;
- gate names the next safe frontier as source-grounded non-padding MS04-MS06 delta expansion.

Fail criteria:

- gate overclaims full substrate acceptance;
- gate silently lowers the 100-200 target;
- gate treats 68 rows or local reviews as full foundation readiness;
- gate permits prose/model reconstruction/Snapshot/executable validation;
- gate lacks a precise repair frontier.

Regression fixtures required: not required for this block gate because no prose is under review.

MCP/tool usage expected: local file inspection and Claude review only.

## Result

Verdict:

```text
PASS_ACCEPTED_BLOCKED_GATE
```

Repeated behavioral failure count: 0

Repair action: patch this contract or `foundation_substrate_block_gate.md` if Claude returns a
valid rejection; rerun within the five-round budget.

Proceed to next step?

```text
no_downstream_progress_yes_to_delta_expansion_only
```

If accepted, `no` still means stop downstream prose/model work and proceed only to the named delta
expansion frontier.
