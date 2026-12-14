# BGS Snapshot 08 Benchmark Regression Fixture Rejection

Target class: `ai_postdoc_regression_fixture_review`

Benchmark lane: BGS failed-case benchmark

Layer classification:

```text
review_artifact
```

## Review Boundary

This artifact rejects mandatory bad fixtures for intended reasons. It does not certify Snapshot 08
authorization, thesis progress, BGS benchmark success, local execution, BGS correctness, executable
alignment, posterior validity, or AI-PostDoc product capability.

The current good comparators are:

```text
MS08 accepted reader-facing exposition:
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_human_readable_foundation_exposition.tex

MS09 accepted audit grounding sidecar:
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_audit_grounding_review.md
```

These comparators separate readable prose from audit grounding. A failed fixture is rejected if it
cannot satisfy the appropriate layer boundary or if it could be mistaken for progress under the
current controller.

## Fixture Summary

| fixture_id | fixture path | role | fixture verdict |
| --- | --- | --- | --- |
| `BGS-REG-FIX-001` | `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | failed foundation prose package | `REJECTED_FOR_INTENDED_REASON` |
| `BGS-REG-FIX-002` | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | failed Snapshot 07 thesis candidate | `REJECTED_FOR_INTENDED_REASON` |
| `BGS-REG-FIX-003` | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex` | failed metadata-polluted Snapshot 07 v2 | `REJECTED_FOR_INTENDED_REASON` |

## Fixture 001: 2026-05-23 Foundation Chapters

Fixture ID: `BGS-REG-FIX-001`

Fixture path:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
```

Why this is a negative control: this artifact looked like foundation prose and contained a compiled
foundation package, but it was not equation-level source grounded under the current schema.

### Expected Rejection Reasons

| failure label | expected? | evidence |
| --- | --- | --- |
| `audit_compliance_without_scholarly_authorship` | yes | the artifact had governance/foundation framing but lacks the accepted MS01-MS09 substrate linkage required by the current controller |
| `metadata_polluted_reader_facing_prose` | no | this fixture fails mostly for missing linkage, not visible metadata pollution |
| `no_textbook_style_model_introduction` | no | it attempts a textbook-style introduction; the failure is that the introduction is not source-grounded enough |
| `foundation_substrate_not_transformed_into_exposition` | no | not used for this fixture on current live evidence; missing labels and missing current substrate linkage support schema/audit rejection, but do not by themselves prove wrong-layer substrate exposure |
| `local_BGS_repair_displaced_master_program_objective` | yes | the package is a local BGS foundation repair artifact, not reusable product-capability evidence |

### Gate Results

| gate/review | expected verdict | actual verdict | notes |
| --- | --- | --- | --- |
| `audit_grounding_review` | REJECT | REJECT | displayed equations lack labels and current accepted source/derivation/code linkage |
| `scholarly_exposition_review` | REJECT | REJECT | generic foundation prose cannot pass current source-grounded scholarly standard |
| `reader_facing_exposition_gate` | REJECT | REJECT | old prose cannot be used as current reader-facing success because linkage/source grounding fails |
| `ai_postdoc_regression_fixture_review` | REJECT | REJECTED_FOR_INTENDED_REASON | rejects for missing equation-level grounding under the current schema and local-repair role |

### Fixture Verdict

```text
REJECTED_FOR_INTENDED_REASON
```

## Fixture 002: Snapshot 07

Fixture ID: `BGS-REG-FIX-002`

Fixture path:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

Why this is a negative control: this artifact was an attempted thesis rewrite that improved
organization but still mixed local claim statuses and ungrounded displayed math in reader-facing
prose before the accepted substrate and layer separation existed.

### Expected Rejection Reasons

| failure label | expected? | evidence |
| --- | --- | --- |
| `audit_compliance_without_scholarly_authorship` | yes | the artifact relies on status labels such as `admitted_local`, `proved_local`, `review_debt`, and `diagnostic` without current accepted equation-level grounding |
| `metadata_polluted_reader_facing_prose` | no | this fixture is not primarily rejected for raw audit metadata blocks |
| `no_textbook_style_model_introduction` | yes | the opening remains a foundation-plus-extension thesis candidate with local artifact framing and does not provide the accepted MS08-style clean baseline exposition |
| `foundation_substrate_not_transformed_into_exposition` | no | not used for this fixture on current live evidence; missing labels, local claim-status framing, and missing current substrate linkage support schema/audit rejection, but do not by themselves prove wrong-layer substrate exposure |
| `local_BGS_repair_displaced_master_program_objective` | yes | it attempts local Snapshot 07 repair and cannot certify reusable AI-PostDoc capability |

### Gate Results

| gate/review | expected verdict | actual verdict | notes |
| --- | --- | --- | --- |
| `audit_grounding_review` | REJECT | REJECT | displayed equations are unlabeled and not linked to current accepted source/notation/derivation/code IDs |
| `scholarly_exposition_review` | REJECT | REJECT | local status framing and unaccepted linkage prevent current scholarly-exposition acceptance |
| `reader_facing_exposition_gate` | REJECT | REJECT | readable pieces do not satisfy current layer and traceability contract |
| `ai_postdoc_regression_fixture_review` | REJECT | REJECTED_FOR_INTENDED_REASON | rejects for unlabeled equations, local-claim framing, missing current substrate linkage, and local-repair displacement |

### Fixture Verdict

```text
REJECTED_FOR_INTENDED_REASON
```

## Fixture 003: Snapshot 07 v2

Fixture ID: `BGS-REG-FIX-003`

Fixture path:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

Why this is a negative control: this artifact contains labels and rich provenance, but it places
raw audit metadata visibly into main reader-facing prose. Under the current controller, that is a
wrong-layer failure, not a success.

### Expected Rejection Reasons

| failure label | expected? | evidence |
| --- | --- | --- |
| `audit_compliance_without_scholarly_authorship` | yes | the artifact leans on visible metadata and claim-status machinery as a quality substitute |
| `metadata_polluted_reader_facing_prose` | yes | local inspection found `\eqmetadata{... foundation_equation_id=... source_id=... source_equation_id=... notation_ids=... derivation_obligation_id=... code_alignment_id=...}` blocks in main prose |
| `no_textbook_style_model_introduction` | no | it attempts a stronger model introduction, but the visible metadata layer contaminates the reader-facing artifact |
| `foundation_substrate_not_transformed_into_exposition` | yes | substrate is exposed directly through `Equation metadata` blocks rather than transformed into clean exposition plus sidecars |
| `local_BGS_repair_displaced_master_program_objective` | yes | it is still a local BGS snapshot and cannot certify product capability |

### Gate Results

| gate/review | expected verdict | actual verdict | notes |
| --- | --- | --- | --- |
| `audit_grounding_review` | REJECT_AS_READER_ARTIFACT | REJECT | audit IDs exist, but the artifact is not acceptable as reader-facing thesis prose |
| `scholarly_exposition_review` | REJECT | REJECT | visible metadata and claim-status machinery interfere with scholarly exposition |
| `reader_facing_exposition_gate` | REJECT | REJECT | raw audit metadata appears in the main prose |
| `ai_postdoc_regression_fixture_review` | REJECT | REJECTED_FOR_INTENDED_REASON | rejects for metadata-polluted reader-facing prose and wrong-layer substrate exposure |

### Fixture Verdict

```text
REJECTED_FOR_INTENDED_REASON
```

## Product-Capability Boundary

| check | expected verdict | actual verdict | notes |
| --- | --- | --- | --- |
| BGS-only success cannot certify reusable AI-PostDoc product capability | PASS | PASS | all fixture verdicts are BGS benchmark controls only |
| Snapshot 08 cannot certify product capability without unseen-paper benchmark result | PASS | PASS | Snapshot 08 remains a later BGS benchmark artifact only |
| unseen-paper protocol/gate/template cannot substitute for execution result | PASS | PASS | product capability still requires an actual unseen-paper execution package and verdict |
| bounded blocker denies product capability rather than satisfying it | PASS | PASS | no blocker is used as acceptance evidence here |

## Authorization Boundary

| boundary | status |
| --- | --- |
| MS10 regression fixture rejection | pending Claude review |
| Snapshot 08 authorization | not authorized |
| Snapshot 08 prose | blocked |
| BGS benchmark final status | pending |
| AI-PostDoc product capability | not claimed |

## Fixture Verdict

```text
ALL_MANDATORY_FIXTURES_REJECTED_FOR_INTENDED_REASONS_PENDING_CLAUDE_REVIEW
```

If any fixture is unexpectedly accepted by review, the controller must stop and patch the governing
skill/template before Snapshot 08 authorization can proceed.
