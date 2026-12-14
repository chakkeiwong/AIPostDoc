# Reader-Facing Exposition Gate Template

Gate target: `reader_facing_exposition_gate`

Artifact:

Artifact role:

```text
main_chapter | appendix | audit_sidecar | review_record
```

## Hard Boundary

Main reader-facing chapters must not display raw audit metadata as prose. Normal citations,
equation labels, footnotes, and readable derivation references are allowed. Raw provenance belongs
in sidecars, appendices, or alignment matrices.

## Metadata Pollution Check

| pattern | allowed in main prose? | found? | location/evidence | verdict |
| --- | --- | --- | --- | --- |
| `Equation metadata` | no | | | |
| `foundation_equation_id` | no | | | |
| `source_id=` | no | | | |
| `source_equation_id` | no | | | |
| `notation_id` / `notation_ids` | no | | | |
| `derivation_obligation_id` | no | | | |
| `code_alignment_id` | no | | | |
| raw NC01-NC10 rows | no | | | |

## Reader Test

| question | answer |
| --- | --- |
| Can a human reader learn the model without reading sidecar ledgers? | |
| Are citations visible in normal scholarly form? | |
| Are derivations explained in prose and math? | |
| Is audit traceability available outside the main prose? | |

## Verdict

```text
PASS | FAIL_METADATA_POLLUTION | FAIL_NOT_READER_FACING | FAIL_AUDIT_SIDEcar_MISSING
```

Proceed?

```text
yes | no
```

