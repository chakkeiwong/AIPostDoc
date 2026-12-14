# MS03 Selected Primary Foundation Micro-Step Contract

Date: 2026-05-30
Micro-step ID: `MS03`

Product-level objective served: bind the BGS foundation substrate block to exactly one primary
foundation source/model so later MS04-MS06 equation, notation, and derivation work cannot drift
into a composite source family, BGS target repair, or method-paper substitution.

Benchmark lane: BGS foundation corpus rerun, current corpus
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`.

Artifact under construction: `selected_primary_foundation.md`

Layer classification:

```text
audit_substrate
```

Foundation substrate block role:

```text
MS03_local_prerequisite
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
| `canonical_source_registry.md` | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | source IDs and accepted technical locations |
| `executable_code_registry.md` | `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | code/no-run status and direct-GK2013-code absence |
| `08_foundation_model/foundation_candidate_comparison.md` | accepted in Step 0 | candidate ranking and anti-evasion logic |
| `08_foundation_model/primary_benchmark_model_choice.md` | `primary_benchmark_model_choice_passed_GK2013` | initial accepted GK2013 primary choice |
| `05_pi_reading_notes/gk2013_ijcb_qe123_pi_reading_note.md` | `PASS_FOR_MS00C_TECHNICAL_READING` | technical reading evidence for primary |
| `09_reviews/ms01_source_registry_close.md` | accepted | MS01 authority boundary |
| `09_reviews/ms02_code_registry_close.md` | accepted | MS02 authority boundary |

## Output Contract

Output artifact:

```text
selected_primary_foundation.md
```

Intended reader/user: future AI-PostDoc agents and reviewers executing MS04-MS06.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
Exactly one primary foundation source/model using current substrate IDs, with extension sources and
method layers demoted to their proper roles.
```

What this step does not certify:

- source-equation inventory;
- notation contract;
- derivation obligation ledger;
- full foundation readiness;
- model reconstruction;
- foundation/literature prose;
- executable validation;
- Snapshot authorization, benchmark completion, or product capability.

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| composite "SW+GK+BGS" treated as primary | would evade exact-one primary foundation rule. | yes |
| BGS target promoted to foundation | would repeat local target repair instead of canonical reconstruction. | yes |
| SW alone promoted to primary | would omit bank/QE mechanism. | yes |
| method paper promoted to economic foundation | would substitute solution method for economics. | yes |
| no-run BGS code treated as executable foundation | would overclaim static alignment. | yes |
| MS03 local pass treated as progress | MS03 remains local prerequisite only. | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_step0_ms03_selected_primary_foundation_review
```

Pass criteria:

- first-line Claude verdict is `ACCEPT`;
- exactly one primary foundation is selected;
- primary is `SRC-BGS-001` / `GK2013_IJCB_QE123` or a stronger source-grounded alternative with
  explicit reasons;
- BGS is project variation, not primary foundation;
- SW is macro backbone, not sufficient primary;
- GK2011 is lineage, not current primary;
- GI2015/Boehl/Boehl-Strobel are method layers only;
- direct GK2013 code absence and no-run certificate remain explicit;
- MS03 authority boundary blocks downstream progress claims.

Fail criteria:

- more than one primary source/model;
- source family rather than exact source/model selected;
- BGS/SW/method papers are overpromoted;
- no-run/static code alignment is treated as executable validation;
- MS03 unlocks prose, model reconstruction, Snapshot, benchmark-completion, or product claims.

Regression fixtures required: not required for MS03.

MCP/tool usage expected: local file inspection and Claude review only.

## Result

Verdict:

```text
PASS_ACCEPTED_LOCAL_PREREQUISITE_ONLY
```

Repeated behavioral failure count: 0

Repair action: none for MS03. Claude accepted round 01.

Proceed to next step?

```text
yes_to_MS04_only
```

If accepted, `yes` will mean proceed to `MS04` only. It will not certify literature, foundation,
benchmark, thesis, executable replication, or product progress.
