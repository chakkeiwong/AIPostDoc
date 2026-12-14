# MS04 Source Equation Inventory Micro-Step Contract

Date: 2026-05-30
Micro-step ID: `MS04`

Product-level objective served: convert the accepted Step 0 derivation-unit ledger into stable
source-equation IDs before any notation, derivation, model reconstruction, literature review, or
foundation prose can proceed.

Benchmark lane: BGS foundation corpus rerun, current corpus
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`.

Artifact under construction: `source_equation_inventory.md`

Layer classification:

```text
audit_substrate
```

Foundation substrate block role:

```text
MS04_required_for_block
```

Progress-bearing status:

```text
non_progress_local_prerequisite
```

Certification scope:

```text
local_prerequisite_only
```

Blocked downstream targets until substrate block acceptance:

```text
literature_review_prose
foundation_prose
model_reconstruction
thesis_synthesis
Snapshot_authorization
benchmark_completion_claim
product_capability_claim
```

Required next frontier:

```text
continue_within_MS01_MS06_substrate_block
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `selected_primary_foundation.md` | `MS03_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | exactly one primary foundation, GK2013 |
| `canonical_source_registry.md` | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | accepted source IDs and technical locations |
| `executable_code_registry.md` | `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | code/no-run alignment IDs |
| `08_foundation_model/derivation_unit_ledger.md` | `PASS_STEP0_BASELINE_LEDGER_NOT_FULL_FOUNDATION_READINESS` | 68 non-padding units to inventory |
| `08_foundation_model/foundation_derivation_notes.md` | Step 0 derivation notes | display/block context for the source equations |

## Output Contract

Output artifact:

```text
source_equation_inventory.md
```

Intended reader/user: future AI-PostDoc agents and reviewers executing MS05 notation and MS06
derivation obligations.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
Stable source_equation_id rows for every current Step 0 derivation unit, with source location,
project notation expression, derivation obligation placeholder, and code/no-run alignment.
```

What this step does not certify:

- notation contract;
- derivation obligation ledger;
- full 100-200 unit foundation readiness;
- model reconstruction;
- foundation/literature prose;
- executable validation;
- Snapshot authorization, benchmark completion, or product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| equation anchors treated as reading | MS04 uses only rows tied to accepted PI notes and Step 0 ledger. | yes |
| broad claims without exact locations | Every row has equation, line, appendix, or code location. | yes |
| 68-unit inventory overclaimed as 100-200 package | The inventory explicitly blocks full foundation readiness. | yes |
| method equations treated as economic foundation | Method rows have `required_for_foundation=no` and extension gaps. | yes |
| MS04 local pass treated as prose permission | Displayed-equation permission remains blocked until MS05/MS06/MS06G. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_step0_ms04_source_equation_inventory_review
```

Pass criteria:

- first-line Claude verdict is `ACCEPT`;
- every current Step 0 derivation unit has a stable `source_equation_id`;
- rows use accepted source IDs from MS01 or accepted code IDs from MS02;
- primary-source GK2013 rows dominate the baseline inventory;
- BGS/SW/GK2011/method rows are classified as extension or method support;
- broad source-family rows are absent;
- full 100-200 unit foundation readiness remains blocked.

Fail criteria:

- missing source-equation IDs for current displayed/derivation candidates;
- rows without exact source location;
- method or BGS rows treated as primary economic foundation;
- the inventory claims full foundation readiness with only 68 units;
- MS04 unlocks prose, model reconstruction, Snapshot, benchmark-completion, or product claims.

Regression fixtures required: not required for MS04.

MCP/tool usage expected: local file inspection and Claude review only.

## Result

Verdict:

```text
PASS_ACCEPTED_LOCAL_PREREQUISITE_ONLY
```

Repeated behavioral failure count: 0

Repair action: patch this contract or `source_equation_inventory.md` if Claude returns a valid
rejection; rerun within the five-round budget.

Proceed to next step?

```text
yes_to_MS05_only
```

If accepted, `yes` will mean proceed to `MS05` only. It will not certify literature, foundation,
benchmark, thesis, executable replication, or product progress.
